"""Cluster-backed tools: DP4/DP5 structure assignment, and the job list.

DP5 (Howarth, Ermanis & Goodman, Chem. Sci. 2020; DP4-AI, Chem. Sci. 2020) runs the Goodman lab's
PyDP4 workflow unchanged inside one Slurm job on the user's cluster: MacroModel conformer search,
Gaussian GIAO shielding, then DP4 and DP5 statistics. It is hours of DFT, so it never runs locally.
Inputs go to the user's own cluster account and nowhere else.
"""

from __future__ import annotations

import re
import shlex
from typing import Any

from claude_agent_sdk import tool
from rdkit import Chem

from claude_chemistry import hpc


def _text(body: str) -> dict[str, Any]:
    return {"content": [{"type": "text", "text": body}]}


def _error(exc: Exception) -> dict[str, Any]:
    return {"content": [{"type": "text", "text": f"ERROR: {exc}"}], "is_error": True}


SOLVENTS = {"cdcl3": "chloroform", "chloroform": "chloroform", "dmso": "dmso", "dmso-d6": "dmso",
            "cd3od": "methanol", "meod": "methanol", "methanol": "methanol", "d2o": "water",
            "water": "water", "c6d6": "benzene", "benzene": "benzene", "acetone": "acetone",
            "acetone-d6": "acetone", "cd3cn": "acetonitrile", "acetonitrile": "acetonitrile",
            "cd2cl2": "dichloromethane", "dichloromethane": "dichloromethane", "": ""}


def _shifts(s: str) -> list[float]:
    return [float(x) for x in re.findall(r"-?\d+(?:\.\d+)?", s or "")]


def nmr_description(carbon: list[float], proton: list[float]) -> str:
    """DP5's NMR description file, unassigned: '12.3(any),...' sections separated by a blank."""
    c = ",".join(f"{v:.2f}(any)" for v in carbon)
    h = ",".join(f"{v:.2f}(any)" for v in proton)
    return f"{c}\n\n{h}\n"


@tool(
    "dp5_submit",
    "Submit a DP4/DP5 structure-assignment job (Goodman lab PyDP4: MacroModel conformers, Gaussian "
    "GIAO NMR, DP4 and DP5 probabilities) to the configured HPC cluster. Use it to decide between "
    "candidate isomers (diastereomers, regioisomers) against experimental shifts; DP5 also scores "
    "a single candidate's absolute fit. Hours of DFT: returns a job id at once, check later with "
    "hpc_jobs. Args: candidates (SMILES, one per line, explicit stereo), carbon and proton "
    "(experimental shifts, comma-separated, unassigned), solvent (e.g. CDCl3), dft_opt (true to "
    "DFT-optimise geometries first: better, roughly 3x slower).",
    {"candidates": str, "carbon": str, "proton": str, "solvent": str, "dft_opt": bool},
)
async def dp5_submit(args: dict[str, Any]) -> dict[str, Any]:
    try:
        cfg = hpc.require_config()
        app = cfg.get("apps", {}).get("dp5")
        if not app:
            raise RuntimeError("the configured cluster has no 'dp5' app (see claude_chemistry.hpc)")
        cands = []
        for line in args["candidates"].strip().splitlines():
            line = line.strip()
            if not line:
                continue
            mol = Chem.MolFromSmiles(line)
            if mol is None:
                raise ValueError(f"RDKit could not parse SMILES: {line!r}")
            cands.append(Chem.MolToSmiles(mol))
        carbon, proton = _shifts(args.get("carbon", "")), _shifts(args.get("proton", ""))
        if not cands:
            raise ValueError("no candidate structures")
        if not carbon and not proton:
            raise ValueError("give experimental 13C and/or 1H shifts")
        solv_in = (args.get("solvent") or "").strip().lower()
        if solv_in not in SOLVENTS:
            raise ValueError(f"solvent {args.get('solvent')!r} not recognised; use one of "
                             "CDCl3, DMSO-d6, CD3OD, D2O, C6D6, acetone-d6, CD3CN, CD2Cl2")
        solvent = SOLVENTS[solv_in]
        wf = "mo" if args.get("dft_opt") else "m"
        wf += "ns" + ("w" if carbon else "")  # DP5 statistics are 13C-based
        cpus = int(app.get("cpus", 16))
        hours = float(app.get("hours", 24 if not args.get("dft_opt") else 48))
        mods = " ".join(app.get("modules", []))
        flags = f"-w {wf} -m m -d g --nProc {cpus}" + (f" -s {solvent}" if solvent else "")
        body = (f"module load {mods}\n" if mods else "") + (
            "export OMP_NUM_THREADS=1\nunset GAUS_EXEDIR GAUSS_EXEDIR  # PyDP4 mis-reads these\n"
            f"{shlex.quote(app['python'])} {shlex.quote(app['src'])}/PyDP4.py --Smiles cands.smi "
            f"{flags} nmr.txt > dp5.log 2>&1\n"
            "ls -la > files.txt\n")
        job = await hpc.submit(
            "dp5", f"{len(cands)} candidate(s), {len(carbon)} C / {len(proton)} H shifts",
            {"cands.smi": "\n".join(cands) + "\n", "nmr.txt": nmr_description(carbon, proton)},
            body, cpus=cpus, mem_gb=int(app.get("mem_gb", 48)), hours=hours,
            meta={"candidates": cands, "workflow": wf, "solvent": solvent})
        return _text(f"submitted {job.id} (Slurm {job.jobid}) on {cfg.get('name', cfg['host'])}\n"
                     f"workflow {wf}, {cpus} cores, up to {hours:g} h\n"
                     + "\n".join(f"  candidate {i + 1}: {s}" for i, s in enumerate(cands))
                     + f"\nCheck with hpc_jobs(job_id='{job.id}').")
    except Exception as exc:  # noqa: BLE001
        return _error(exc)


def summarize_dp5(job: hpc.Job) -> str:
    """Pull the probability table out of PyDP4's output (the .dp4/.dp5 files and the log)."""
    d = job.local_dir
    texts = []
    for p in sorted(d.rglob("*")):
        if p.is_file() and (p.suffix in (".dp4", ".dp5", ".log", ".out") or "Output" in p.name):
            try:
                texts.append((p, p.read_text(errors="replace")))
            except OSError:
                continue
    lines = []
    for p, t in texts:
        hits = [ln.rstrip() for ln in t.splitlines()
                if re.search(r"(DP4|DP5|probabilit|Isomer \d|Candidate \d)", ln, re.IGNORECASE)
                and len(ln) < 200]
        if hits:
            lines.append(f"-- {p.relative_to(d)}")
            lines.extend(hits[-40:])
    cands = job.meta.get("candidates", [])
    head = "\n".join(f"  isomer {i + 1} = {s}" for i, s in enumerate(cands))
    body = "\n".join(lines) or "no probability lines found; see the files listed."
    return f"candidates (input order):\n{head}\n{body}\nfiles: {d}"


@tool(
    "hpc_jobs",
    "List cluster jobs submitted from here (dp5_submit and others), refresh their state, and for "
    "finished jobs fetch the results and summarise them. Args: job_id (empty = list all), "
    "action ('status' or 'cancel').",
    {"job_id": str, "action": str},
)
async def hpc_jobs(args: dict[str, Any]) -> dict[str, Any]:
    try:
        jid = (args.get("job_id") or "").strip()
        action = (args.get("action") or "status").strip().lower()
        if not jid:
            jobs = hpc.list_jobs()
            if not jobs:
                return _text(f"no jobs. {hpc.describe()}")
            rows = []
            for j in jobs[:20]:
                if j.state not in hpc.TERMINAL:
                    j = await hpc.refresh(j)
                rows.append(f"{j.id:22s} {j.state:11s} {j.elapsed:>10s}  {j.title}")
            return _text(hpc.describe() + "\n" + "\n".join(rows))
        job = hpc.get_job(jid)
        if action == "cancel":
            await hpc.cancel(job)
            return _text(f"{job.id}: {job.state}")
        job = await hpc.refresh(job)
        out = f"{job.id} (Slurm {job.jobid}) {job.state}, elapsed {job.elapsed}\n{job.title}"
        if job.state in hpc.TERMINAL:
            if not job.fetched:
                pats = ["*.dp4", "*.dp5", "dp5.log", "slurm-*.out", "files.txt", "*Output*",
                        "dp5/*.txt"]
                await hpc.fetch(job, pats)
            out += "\n" + (summarize_dp5(job) if job.app == "dp5" else f"files: {job.local_dir}")
        return _text(out)
    except Exception as exc:  # noqa: BLE001
        return _error(exc)


HPC_TOOLS = [dp5_submit, hpc_jobs]
