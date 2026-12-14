"""Sidecar environments: heavy third-party chemistry models, each in its own conda env.

Torch, TensorFlow, Java and pinned RDKit versions do not belong in the main environment (they would
fight each other and bloat the exe). Each tool gets a micromamba env under the data dir and a small
runner script in ``runners/`` that reads one JSON request on stdin and writes one JSON reply on
stdout.

Nothing is sent to a third party. A sidecar runs either here or, when ``CHEM_REMOTE_SIDECAR``
points at one of Samuel's own Slurm allocations, on the cluster: this laptop is a thin client
with 15 GB of RAM, and a 4.2 GB RetroChimera checkpoint has no business loading in it. Local
runs are booked against the machine-wide memory ledger (``memguard``); remote ones cost nothing
here but the ssh pipe.

    python -m claude_chemistry.sidecar setup names     # build one env (see envs/*.yml)
    python -m claude_chemistry.sidecar status          # which envs exist
"""

from __future__ import annotations

import asyncio
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

from claude_chemistry import memguard

HERE = Path(__file__).parent
ENV_SPECS = HERE / "envs"
RUNNERS = HERE / "runners"
TOOLS = sorted(p.stem for p in ENV_SPECS.glob("*.yml"))


def data_dir() -> Path:
    if os.environ.get("CHEM_DATA_DIR"):
        return Path(os.environ["CHEM_DATA_DIR"])
    base = os.environ.get("LOCALAPPDATA") or os.path.expanduser("~/.local/share")
    return Path(base) / "claude-chemistry"


def env_dir(tool: str) -> Path:
    return data_dir() / "envs" / tool


def env_python(tool: str) -> Path | None:
    d = env_dir(tool)
    for p in (d / "bin" / "python", d / "python.exe"):
        if p.is_file():
            return p
    return None


def models_dir(tool: str) -> Path:
    d = data_dir() / "models" / tool
    d.mkdir(parents=True, exist_ok=True)
    return d


class SidecarMissing(RuntimeError):
    pass


#: What each sidecar actually costs here, measured by RSS. RetroChimera loads a 4.2 GB
#: checkpoint; ``cpus``/``mem`` are what it asks Slurm for when it runs on the cluster instead.
MEM_GB = {"syntheseus": 6.0, "decimer": 3.0, "simply2d": 2.5, "rxnmapper": 2.0, "aizynth": 2.5,
          "names": 1.0}
SLURM_MEM_GB = {"syntheseus": 24, "aizynth": 16, "decimer": 12, "simply2d": 8}


def remote() -> dict[str, str] | None:
    """CHEM_REMOTE_SIDECAR="host=garibaldi;jobid=123;base=/gpfs/home/you/claude-jobs/sidecars"

    Run sidecars as steps inside an existing allocation of the user's own (``srun --overlap``)
    rather than in the WSL VM. The envs live at ``base/envs/<tool>`` on the cluster and the
    runners are mirrored to ``base/runners`` on first use. Inputs go to the user's cluster
    account only -- the same rule as the python sandbox and ``hpc.py``.
    """
    v = os.environ.get("CHEM_REMOTE_SIDECAR")
    if not v:
        return None
    cfg = dict(kv.split("=", 1) for kv in v.split(";") if "=" in kv)
    return cfg if {"host", "jobid", "base"} <= cfg.keys() else None


async def run(tool: str, request: dict, timeout: float = 600) -> dict:
    """Run ``runners/run_<tool>.py`` in the tool's env with ``request`` as JSON; return its JSON.

    On the cluster when ``CHEM_REMOTE_SIDECAR`` is set and the env is built there. Otherwise
    here, booked against the machine-wide memory ledger first (see ``memguard``) and waiting its
    turn, because several of these at once is what took the VM down on 2026-12-12.
    """
    if (rs := remote()) is not None and await _remote_has_env(rs, tool):
        return await _run_remote(rs, tool, request, timeout)
    py = env_python(tool)
    if py is None:
        raise SidecarMissing(
            f"the '{tool}' environment is not installed. Build it with: "
            f"python -m claude_chemistry.sidecar setup {tool}"
            + (" (or on the cluster, and point CHEM_REMOTE_SIDECAR at it)" if remote() else ""))
    async with memguard.reserve(MEM_GB.get(tool, 2.5), f"sidecar {tool}", timeout=timeout):
        return await _run_locked(tool, request, timeout, py)


def _ssh_opts() -> list[str]:
    return ["-o", "BatchMode=yes", "-o", "ControlMaster=auto",
            "-o", "ControlPath=~/.ssh/cm-sidecar-%r@%h:%p", "-o", "ControlPersist=15m"]


_REMOTE_READY: set[str] = set()


async def _remote_has_env(rs: dict[str, str], tool: str) -> bool:
    key = f"{rs['host']}:{rs['base']}:{tool}"
    if key in _REMOTE_READY:
        return True
    proc = await asyncio.create_subprocess_exec(
        "ssh", *_ssh_opts(), rs["host"], f"test -x {rs['base']}/envs/{tool}/bin/python",
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    if await proc.wait() != 0:
        return False
    sync = await asyncio.create_subprocess_exec(
        "rsync", "-az", "--delete", "-e", "ssh " + " ".join(_ssh_opts()),
        f"{RUNNERS}/", f"{rs['host']}:{rs['base']}/runners/",
        stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
    _, err = await sync.communicate()
    if sync.returncode != 0:
        raise RuntimeError(f"sidecar: cannot mirror runners to {rs['host']}: "
                           f"{err.decode(errors='replace').strip()[-300:]}")
    _REMOTE_READY.add(key)
    return True


async def _run_remote(rs: dict[str, str], tool: str, request: dict, timeout: float) -> dict:
    base, mem = rs["base"], SLURM_MEM_GB.get(tool, 8)
    cmd = (f"srun --jobid={rs['jobid']} --overlap --ntasks=1 --cpus-per-task=4 "
           f"--mem={mem}G --quiet env CHEM_MODELS={base}/models/{tool} OMP_NUM_THREADS=4 "
           f"MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 TF_CPP_MIN_LOG_LEVEL=3 "
           f"{base}/envs/{tool}/bin/python -I {base}/runners/run_{tool}.py")
    proc = await asyncio.create_subprocess_exec(
        "ssh", *_ssh_opts(), rs["host"], cmd, stdin=subprocess.PIPE,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    try:
        out, err = await asyncio.wait_for(
            proc.communicate(json.dumps(request).encode()), timeout + 60)
    except TimeoutError:
        proc.kill()
        raise RuntimeError(f"{tool} timed out after {timeout:.0f} s on {rs['host']}") from None
    return _parse_reply(tool, out, err, proc.returncode)


async def _run_locked(tool: str, request: dict, timeout: float, py) -> dict:
    env = {**os.environ, "CHEM_MODELS": str(models_dir(tool)), "OMP_NUM_THREADS": "2",
           "MKL_NUM_THREADS": "2", "OPENBLAS_NUM_THREADS": "2", "TF_CPP_MIN_LOG_LEVEL": "3",
           "PYTHONNOUSERSITE": "1"}
    env.pop("PYTHONPATH", None)
    proc = await asyncio.create_subprocess_exec(
        str(py), "-I", str(RUNNERS / f"run_{tool}.py"), stdin=subprocess.PIPE,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env)
    try:
        out, err = await asyncio.wait_for(proc.communicate(json.dumps(request).encode()), timeout)
    except TimeoutError:
        proc.kill()
        raise RuntimeError(f"{tool} timed out after {timeout:.0f} s") from None
    return _parse_reply(tool, out, err, proc.returncode)


def _parse_reply(tool: str, out: bytes, err: bytes, rc: int | None) -> dict:
    reply = None
    for line in reversed(out.decode(errors="replace").strip().splitlines()):
        if line.startswith("{"):  # libraries print banners; the reply is the last JSON line
            try:
                reply = json.loads(line)
                break
            except json.JSONDecodeError:
                continue
    if reply is None:
        tail = err.decode(errors="replace").strip()[-1500:]
        raise RuntimeError(f"{tool} runner failed (exit {rc}): {tail}")
    if reply.get("error"):
        raise RuntimeError(reply["error"])
    return reply


def setup(tool: str) -> int:
    spec = ENV_SPECS / f"{tool}.yml"
    if not spec.is_file():
        print(f"unknown tool {tool!r}; choose from {', '.join(TOOLS)}")
        return 2
    mm = shutil.which("micromamba") or shutil.which("mamba") or shutil.which("conda")
    if mm is None:
        print("needs micromamba, mamba or conda on PATH")
        return 2
    env_dir(tool).parent.mkdir(parents=True, exist_ok=True)
    rc = subprocess.call([mm, "create", "-y", "-p", str(env_dir(tool)), "-f", str(spec)])
    if rc == 0:
        rc = subprocess.call([str(env_python(tool)), "-I", str(RUNNERS / f"run_{tool}.py"),
                              "--setup"], env={**os.environ, "CHEM_MODELS": str(models_dir(tool))})
    return rc


def status() -> str:
    rows = []
    for t in TOOLS:
        py = env_python(t)
        rows.append(f"{t:10s} {'installed' if py else 'missing  '}  {env_dir(t)}")
    return "\n".join(rows)


def main(argv: list[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    if argv[:1] == ["setup"] and len(argv) == 2:
        return setup(argv[1])
    if argv[:1] == ["status"]:
        print(status())
        return 0
    print(__doc__)
    return 2
