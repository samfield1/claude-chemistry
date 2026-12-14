"""MestReNova as a core dependency: NMR prediction through the installed Mnova.

Pattern from ~/sidekick/src/sidekick/mnova/driver.py (verified on MestReNova 16): launch
`MestReNova.exe <script.qs> -sf "func,arg,..."`. If Mnova is already open the call is forwarded
to that instance and runs there hidden (a locked document, destroyed afterwards); the script
signals completion with an {"end": true} line in its own log, which we poll for.

Job files live in our data dir. Under WSL that is the Linux filesystem, handed to Mnova as
\\\\wsl.localhost paths, so nothing is written to the Windows drive. Local only; Mnova's
predictor runs on this machine.
"""

from __future__ import annotations

import asyncio
import json
import os
import shutil
import subprocess
import sys
import threading
import time
import uuid
from pathlib import Path
from typing import Any

from claude_agent_sdk import tool
from rdkit import Chem

from claude_chemistry import filelock

SCRIPT = Path(__file__).parent.parent / "mnova" / "claude_chem_predict.qs"
_lock = threading.Lock()
WSL = sys.platform.startswith("linux") and "microsoft" in os.uname().release.lower()


def mnova_exe() -> Path | None:
    env = os.environ.get("MNOVA_EXE")
    cands = [Path(env)] if env else []
    if sys.platform == "win32":
        cands.append(Path(r"C:\Program Files\Mestrelab Research S.L\MestReNova\MestReNova.exe"))
    elif WSL:
        cands.append(Path("/mnt/c/Program Files/Mestrelab Research S.L/MestReNova/MestReNova.exe"))
    return next((p for p in cands if p.is_file()), None)


def _win(p: Path) -> str:
    if not WSL:
        return str(p)
    return subprocess.run(["wslpath", "-w", str(p)], capture_output=True, text=True,
                          check=True).stdout.strip()


def _jobs_dir() -> Path:
    base = os.environ.get("LOCALAPPDATA") or os.path.expanduser("~/.local/share")
    d = Path(base) / "claude-chemistry" / "mnova-jobs"
    d.mkdir(parents=True, exist_ok=True)
    return d


def _running() -> bool:
    try:
        cmd = ["tasklist.exe", "/FI", "IMAGENAME eq MestReNova.exe"]
        out = subprocess.run(cmd, capture_output=True, text=True, timeout=15).stdout
        return "MestReNova.exe" in out
    except (OSError, subprocess.TimeoutExpired):
        return False


def run_job(func: str, inputs: dict[str, str], extra_args: list[str], timeout: float,
            script: Path = SCRIPT, keep: Path | None = None) -> list[dict]:
    """Run `func` from `script` in Mnova. `keep`: copy the job folder there before cleanup."""
    exe = mnova_exe()
    if exe is None:
        raise RuntimeError("MestReNova is not installed (set MNOVA_EXE if it is elsewhere). "
                           "Claude Chemistry uses Mnova for NMR prediction and processing.")
    # One Mnova instance runs one job at a time. _lock queues threads in this process; the file
    # lock queues other processes (eval runs, the app), so a waiting job never eats its timeout.
    with _lock, filelock.locked(_jobs_dir() / ".mnova.lock"):
        job = _jobs_dir() / uuid.uuid4().hex[:12]
        job.mkdir(parents=True)
        args = []
        for name, content in inputs.items():
            (job / name).write_text(content, encoding="utf-8")
            args.append(_win(job / name))
        shutil.copyfile(script, job / script.name)
        log = job / "job.jsonl"
        cold = not _running()
        cmd = [str(exe), _win(job / script.name), "-sf",
               ",".join([func, *args, *(_win(job) if a == "{job}" else a for a in extra_args),
                         _win(log)])]
        subprocess.Popen(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                         stdin=subprocess.DEVNULL, start_new_session=True)
        t0, limit = time.monotonic(), timeout + (90 if cold else 0)
        lines: list[dict] = []
        while True:
            if log.is_file():
                lines = [json.loads(x) for x in log.read_text(encoding="utf-8").splitlines()
                         if x.strip()]
                if lines and lines[-1].get("end"):
                    break
            if time.monotonic() - t0 > limit:
                raise RuntimeError(f"Mnova did not answer within {limit:.0f} s"
                                   + (" (it was not running; open MestReNova and retry)"
                                      if cold else ""))
            time.sleep(0.25)
        if keep is not None:
            shutil.copytree(job, keep, dirs_exist_ok=True)
        shutil.rmtree(job, ignore_errors=True)
    errs = [x["error"] for x in lines if "error" in x]
    if errs:
        raise RuntimeError(f"Mnova script error: {errs[0]}")
    return lines


PROCESS_SCRIPT = Path(__file__).parent.parent / "mnova" / "claude_chem_process.qs"


def process_fid(path: str | Path, solvent: str | None = None, ref_from: float | None = None,
                ref_to: float | None = None, keep: Path | None = None,
                timeout: float = 120.0) -> tuple[dict, Any, Any]:
    """Process a raw 1D dataset in Mnova (Advised Processing, autophase, full-auto Whittaker
    baseline, reference by solvent; then GSD peaks, classification, auto multiplets).

    Returns (info, ppm, intensity). `keep` receives the job folder (spectrum.json and the
    processed .mnova document). The document also stays open in Mnova for touch-up.
    """
    import numpy as np

    p = Path(path).resolve()
    if p.is_dir():  # Bruker experiment folder
        p = p / "fid" if (p / "fid").exists() else p / "ser"
    if not p.exists():
        raise FileNotFoundError(f"{path}: no such file or Bruker folder")
    keep = keep or (_jobs_dir() / f"keep-{uuid.uuid4().hex[:8]}")
    args = [_win(p), solvent or "auto",
            "none" if ref_from is None else f"{float(ref_from):.4f}",
            "none" if ref_to is None else f"{float(ref_to):.4f}", "{job}"]
    # Mnova's GUI analysis actions (auto peak picking, multiplets) act on the active page item
    # and now and then come back empty after many documents; an empty analysis is retried.
    for attempt in range(3):
        lines = run_job("claude_chem_process", {}, args, timeout, script=PROCESS_SCRIPT, keep=keep)
        info = next((x for x in lines if "multiplets" in x), None)
        if not info:
            raise RuntimeError("Mnova returned no processed spectrum")
        if info.get("peaks") or info.get("multiplets"):
            break
        info.setdefault("steps", []).append(f"analysis came back empty (attempt {attempt + 1})")
    data = json.loads((keep / "spectrum.json").read_text(encoding="utf-8"))
    y = np.asarray(data["real"], dtype=float)
    ax = data.get("axis")
    if ax and ax.get("n") == len(y) and ax.get("freq"):
        # Mnova's own CSV exporter's axis; index 0 is the high-ppm end
        x = (ax["hz"] + ax["sw"] - np.arange(len(y)) * ax["sw"] / ax["n"]) / ax["freq"]
    else:  # older script: the view limits, which can be off by ~1 % of the width
        lim = data["limits"]
        x = np.linspace(lim["toX"], lim["fromX"], len(y))
    info["saved"] = str(keep / "processed.mnova") if (keep / "processed.mnova").exists() else None
    return info, x, y


def predict(smiles: str, nucleus: str, timeout: float = 60.0) -> str:
    mol = Chem.MolFromSmiles(smiles)
    if mol is None:
        raise ValueError(f"SMILES does not parse: {smiles!r}")
    nucleus = {"1h": "1H", "h": "1H", "13c": "13C", "c": "13C"}.get(nucleus.lower(), nucleus)
    lines = run_job("claude_chem_predict", {"in.mol": Chem.MolToMolBlock(mol)}, [nucleus],
                    timeout)
    res = next((x for x in lines if "groups" in x), None)
    if not res:
        raise RuntimeError("Mnova returned no prediction")
    rows: dict[int, list[tuple[str, float]]] = {}
    for g in res["groups"]:
        if g.get("shift") is None:
            continue
        rows.setdefault(int(g["index"]) - 1, []).append((g.get("h") or "", float(g["shift"])))
    out = [f"Mnova {nucleus} prediction ({', '.join(res.get('predictors') or []) or 'predictor'}"
           f"; {res.get('version')}). Atom indices are RDKit/molfile order, 0-based."]
    out.append(f"{'atom':>5} {'el':<3} {'H':>2}  shift(s)")
    for i in sorted(rows):
        a = mol.GetAtomWithIdx(i)
        vals = ", ".join(f"{s:.2f}{(' ' + h) if h else ''}" for h, s in rows[i])
        out.append(f"{i:>5} {a.GetSymbol():<3} {a.GetTotalNumHs():>2}  {vals}")
    out.append("Mnova's prediction is an increment/database estimate; in the NMR paper it scored "
               "1H MAE 0.150 and 13C MAE 1.48 ppm. Weigh it with nmr_environments and your own "
               "reasoning, especially for 1H.")
    return "\n".join(out)


@tool(
    "mnova_predict",
    "Predict 1H or 13C shifts with the MestReNova installed on this computer (its NMR "
    "predictor; runs locally, hidden, in the open Mnova). Returns per-atom predicted shifts, "
    "with diastereotopic H labelled. nucleus: '1H' or '13C'. Needs MestReNova; if it is not "
    "open, the first call starts it and can take a minute or two.",
    {"type": "object", "properties": {"smiles": {"type": "string"},
                                      "nucleus": {"type": "string"}},
     "required": ["smiles"]},
)
async def mnova_predict(args: dict[str, Any]) -> dict[str, Any]:
    try:
        text = await asyncio.to_thread(predict, args["smiles"], args.get("nucleus") or "13C")
        return {"content": [{"type": "text", "text": text}]}
    except Exception as e:  # noqa: BLE001
        return {"content": [{"type": "text", "text": f"ERROR: {e}"}], "is_error": True}
