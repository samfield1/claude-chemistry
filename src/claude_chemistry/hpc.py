"""HPC hookup: submit, poll and collect Slurm jobs on a cluster over ssh.

Heavy work (DFT, conformer searches, anything that would swamp a laptop) runs on a cluster the user
already has an account on. The model never needs to wait on a job: a tool submits and returns a job
id at once, and ``hpc_jobs`` reports state and pulls results back when the job is done.

Configuration is a JSON file, ``~/.config/claude-chemistry/hpc.json`` (or ``$CHEM_HPC_CONFIG``)::

    {
      "name": "garibaldi",
      "host": "garibaldi",                      # an ssh alias with keys set up
      "account": "grads", "partition": "shared",
      "workdir": "/gpfs/home/me/claude-jobs/chem",
      "apps": {
        "dp5": {"python": ".../envs/dp5/bin/python", "src": ".../envs/DP5-src",
                "modules": ["gaussian/16", "schrodinger/2025-3"]}
      }
    }

Data handling: a job ships its inputs to the user's own cluster account, nothing goes to a third
party. Structures sent this way stay on infrastructure the user controls.
"""

from __future__ import annotations

import asyncio
import json
import os
import shlex
import time
import uuid
from contextlib import contextmanager
from dataclasses import asdict, dataclass, field
from pathlib import Path

from claude_chemistry import filelock

TERMINAL = {"COMPLETED", "FAILED", "CANCELLED", "TIMEOUT", "OUT_OF_MEMORY", "NODE_FAIL",
            "PREEMPTED", "BOOT_FAIL", "DEADLINE"}


def config_path() -> Path:
    return Path(os.environ.get("CHEM_HPC_CONFIG")
                or os.path.expanduser("~/.config/claude-chemistry/hpc.json"))


def load_config() -> dict | None:
    p = config_path()
    if not p.is_file():
        return None
    return json.loads(p.read_text())


def require_config() -> dict:
    cfg = load_config()
    if cfg is None:
        raise RuntimeError(f"no HPC cluster configured (write {config_path()}; see claude_chemistry"
                           ".hpc for the format)")
    return cfg


def _data_dir() -> Path:
    from claude_chemistry.sidecar import data_dir
    d = data_dir() / "hpc"
    d.mkdir(parents=True, exist_ok=True)
    return d


@dataclass
class Job:
    id: str                      # our id, short and stable
    app: str
    jobid: str                   # scheduler id
    remote_dir: str
    title: str = ""
    created: float = field(default_factory=time.time)
    state: str = "PENDING"
    elapsed: str = ""
    fetched: bool = False
    meta: dict = field(default_factory=dict)

    @property
    def local_dir(self) -> Path:
        return _data_dir() / "jobs" / self.id


@contextmanager
def _registry():
    path = _data_dir() / "jobs.json"
    with filelock.locked(_data_dir() / ".jobs.lock"):
        jobs = {}
        if path.is_file():
            jobs = {k: Job(**v) for k, v in json.loads(path.read_text()).items()}
        yield jobs
        tmp = path.with_suffix(".tmp")
        tmp.write_text(json.dumps({k: asdict(v) for k, v in jobs.items()}, indent=1))
        tmp.replace(path)


def get_job(job_id: str) -> Job:
    with _registry() as jobs:
        if job_id not in jobs:
            raise KeyError(f"no job {job_id!r}")
        return jobs[job_id]


def list_jobs() -> list[Job]:
    with _registry() as jobs:
        return sorted(jobs.values(), key=lambda j: j.created, reverse=True)


def _ssh_base(host: str) -> list[str]:
    ctl = os.path.expanduser("~/.ssh/cm-chemhpc-%r@%h:%p")
    return ["ssh", "-o", "BatchMode=yes", "-o", "ControlMaster=auto", "-o",
            f"ControlPath={ctl}", "-o", "ControlPersist=15m", "-o", "ConnectTimeout=20", host]


async def _run(argv: list[str], stdin: bytes | None = None, timeout: float = 120) -> str:
    proc = await asyncio.create_subprocess_exec(
        *argv, stdin=asyncio.subprocess.PIPE if stdin is not None else None,
        stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.PIPE)
    try:
        out, err = await asyncio.wait_for(proc.communicate(stdin), timeout)
    except TimeoutError:
        proc.kill()
        raise RuntimeError(f"timed out: {' '.join(argv[:3])}...") from None
    if proc.returncode != 0:
        raise RuntimeError(f"{argv[0]} exit {proc.returncode}: {err.decode()[-800:]}")
    return out.decode()


async def ssh(cmd: str, stdin: bytes | None = None, timeout: float = 120) -> str:
    cfg = require_config()
    return await _run(_ssh_base(cfg["host"]) + [cmd], stdin, timeout)


def _header(cfg: dict, name: str, cpus: int, mem_gb: int, hours: float,
            partition: str | None) -> str:
    h, m = int(hours), int(round((hours - int(hours)) * 60))
    lines = ["#!/bin/bash", f"#SBATCH --job-name={name[:24]}",
             f"#SBATCH --partition={partition or cfg.get('partition', 'shared')}",
             f"#SBATCH --cpus-per-task={cpus}", f"#SBATCH --mem={mem_gb}G",
             f"#SBATCH --time={h:02d}:{m:02d}:00", "#SBATCH --output=slurm-%j.out"]
    if cfg.get("account"):
        lines.insert(1, f"#SBATCH --account={cfg['account']}")
    return "\n".join(lines) + "\nset -eo pipefail\nunset PYTHONPATH PYTHONHOME\n"


async def submit(app: str, title: str, files: dict[str, str | bytes], body: str, *, cpus: int = 8,
                 mem_gb: int = 32, hours: float = 12, partition: str | None = None,
                 meta: dict | None = None) -> Job:
    """Stage ``files`` (name -> content) in a fresh remote dir and sbatch ``body`` there."""
    cfg = require_config()
    jid = f"{app}-{time.strftime('%m%d')}-{uuid.uuid4().hex[:5]}"
    remote = f"{cfg['workdir'].rstrip('/')}/{jid}"
    script = _header(cfg, jid, cpus, mem_gb, hours, partition) + f"cd {shlex.quote(remote)}\n" + body
    files = {**files, "run.sh": script}
    # one tar stream over ssh: no rsync dependency, works from Windows OpenSSH too
    import io
    import tarfile
    buf = io.BytesIO()
    with tarfile.open(fileobj=buf, mode="w:gz") as tar:
        for name, content in files.items():
            data = content.encode() if isinstance(content, str) else content
            info = tarfile.TarInfo(name)
            info.size, info.mtime, info.mode = len(data), int(time.time()), 0o644
            tar.addfile(info, io.BytesIO(data))
    q = shlex.quote(remote)
    out = await ssh(f"mkdir -p {q} && tar -xzf - -C {q} && cd {q} && sbatch --parsable run.sh",
                    stdin=buf.getvalue())
    job = Job(id=jid, app=app, jobid=out.strip().split(";")[0], remote_dir=remote, title=title,
              meta=meta or {})
    with _registry() as jobs:
        jobs[job.id] = job
    return job


async def refresh(job: Job) -> Job:
    out = await ssh(f"sacct -nXP -j {job.jobid} -o State,Elapsed 2>/dev/null | head -1; "
                    f"squeue -h -j {job.jobid} -o '%T %M' 2>/dev/null")
    lines = [ln for ln in out.splitlines() if ln.strip()]
    if lines and "|" in lines[0]:
        state, elapsed = lines[0].split("|")[:2]
        job.state, job.elapsed = state.split()[0], elapsed
    elif lines:
        parts = lines[0].split()
        job.state, job.elapsed = parts[0], parts[1] if len(parts) > 1 else ""
    with _registry() as jobs:
        jobs[job.id] = job
    return job


async def fetch(job: Job, patterns: list[str]) -> Path:
    """Copy result files matching ``patterns`` (shell globs, relative to the job dir) back."""
    import re
    q = shlex.quote(job.remote_dir)
    bad = [p for p in patterns if not re.fullmatch(r"[A-Za-z0-9_.*?/\-]+", p) or ".." in p]
    if bad:
        raise ValueError(f"unsafe fetch pattern(s): {bad}")
    globs = " ".join(patterns)  # validated above; left unquoted so the remote shell expands them
    data = await ssh(f"cd {q} && tar -czf - --ignore-failed-read $(ls -d {globs} 2>/dev/null)"
                     " | base64 -w0", timeout=600)
    import base64
    import io
    import tarfile
    job.local_dir.mkdir(parents=True, exist_ok=True)
    if data.strip():
        with tarfile.open(fileobj=io.BytesIO(base64.b64decode(data)), mode="r:gz") as tar:
            tar.extractall(job.local_dir, filter="data")
    job.fetched = True
    with _registry() as jobs:
        jobs[job.id] = job
    return job.local_dir


async def cancel(job: Job) -> None:
    await ssh(f"scancel {job.jobid}")
    await refresh(job)


def describe(cfg: dict | None = None) -> str:
    cfg = cfg if cfg is not None else load_config()
    if cfg is None:
        return f"no cluster configured ({config_path()})"
    apps = ", ".join(cfg.get("apps", {})) or "none"
    return (f"cluster {cfg.get('name', cfg['host'])} via ssh {cfg['host']}; account "
            f"{cfg.get('account', '-')}, partition {cfg.get('partition', '-')}; apps: {apps}")
