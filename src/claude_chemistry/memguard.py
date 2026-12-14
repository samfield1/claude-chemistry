"""Machine-wide admission control for memory-hungry child processes.

This laptop is a thin client: one 15.7 GB WSL VM shared by every session, eval run and sidecar.
The per-call "is there room right now?" check that used to live in ``engine`` is racy — a dozen
concurrent calls all see headroom, all launch, and the kernel picks a victim. On 2026-12-12 that
cost us the whole VM: ~15 sandbox pythons at 0.85 GB plus a 3.7 GB model load = 16.1 GB.

So reservations are *booked*, not guessed. A caller declares what it expects to use, and waits
until the ledger and the real MemAvailable both allow it. The ledger is one JSON file under an
an exclusive file lock, shared by every process on the machine, and entries for dead pids are pruned on each
pass, so a crash cannot leak a reservation.

    async with memguard.reserve(2.0, "python sandbox"):
        ...

Set ``CHEM_MEM_BUDGET_GB`` to override the pool, ``CHEM_MEM_GUARD=0`` to disable it entirely.
"""

from __future__ import annotations

import asyncio
import contextlib
import json
import os
import time
from collections.abc import Iterator
from pathlib import Path

from claude_chemistry import filelock

#: Keep this much clear for the OS, Claude Code itself, and Windows-side processes.
HEADROOM_GB = 4.0
#: Nothing may book more than this, whatever it asks for.
MAX_SINGLE_GB = 6.0


def _state_dir() -> Path:
    d = Path(os.environ.get("XDG_RUNTIME_DIR") or "/tmp") / "claude-chemistry"
    d.mkdir(parents=True, exist_ok=True)
    return d


def _meminfo(key: str) -> float:
    try:
        for line in Path("/proc/meminfo").read_text().splitlines():
            if line.startswith(key):
                return int(line.split()[1]) / 1048576  # kB -> GiB
    except OSError:
        pass
    return 0.0


def budget_gb() -> float:
    env = os.environ.get("CHEM_MEM_BUDGET_GB")
    if env:
        return float(env)
    total = _meminfo("MemTotal:")
    return max(2.0, total - HEADROOM_GB)


def enabled() -> bool:
    return os.environ.get("CHEM_MEM_GUARD", "1") != "0" and Path("/proc/meminfo").exists()


def _alive(pid: int) -> bool:
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
    return True


def _try_book(gb: float, label: str, token: str) -> tuple[bool, float]:
    """One atomic attempt. Returns (booked, currently_reserved_gb)."""
    path = _state_dir() / "mem-ledger.json"
    with filelock.locked(_state_dir() / "mem-ledger.lock"):
        try:
            book = json.loads(path.read_text()) if path.is_file() else {}
        except (OSError, json.JSONDecodeError):
            book = {}
        book = {k: v for k, v in book.items() if _alive(v["pid"])}
        used = sum(v["gb"] for v in book.values())
        avail = _meminfo("MemAvailable:")
        # the ledger stops us over-committing; MemAvailable catches anything outside it
        # (another session, a Windows process ballooning) that the ledger cannot see.
        if used + gb <= budget_gb() and avail - gb >= HEADROOM_GB / 2:
            book[token] = {"pid": os.getpid(), "gb": gb, "label": label, "t": time.time()}
            path.write_text(json.dumps(book))
            return True, used + gb
        return False, used


def _release(token: str) -> None:
    path = _state_dir() / "mem-ledger.json"
    with filelock.locked(_state_dir() / "mem-ledger.lock"):
        try:
            book = json.loads(path.read_text()) if path.is_file() else {}
        except (OSError, json.JSONDecodeError):
            return
        book.pop(token, None)
        path.write_text(json.dumps(book))


@contextlib.asynccontextmanager
async def reserve(gb: float, label: str = "", timeout: float = 1800):
    """Wait for ``gb`` of headroom to be bookable, hold it for the block, then give it back."""
    if not enabled():
        yield
        return
    gb = min(float(gb), MAX_SINGLE_GB)
    token = f"{os.getpid()}-{time.time():.6f}-{label[:24]}"
    deadline = time.time() + timeout
    delay = 0.5
    while True:
        ok, used = _try_book(gb, label, token)
        if ok:
            break
        if time.time() > deadline:
            raise RuntimeError(
                f"waited {timeout:.0f}s for {gb:.1f} GB ({label}); {used:.1f} GB of "
                f"{budget_gb():.1f} GB is reserved by other work on this machine")
        await asyncio.sleep(delay)
        delay = min(delay * 1.5, 15.0)
    try:
        yield
    finally:
        _release(token)


@contextlib.contextmanager
def reserve_sync(gb: float, label: str = "", timeout: float = 1800) -> Iterator[None]:
    """Blocking form, for scripts and runners that are not async."""
    if not enabled():
        yield
        return
    gb = min(float(gb), MAX_SINGLE_GB)
    token = f"{os.getpid()}-{time.time():.6f}-{label[:24]}"
    deadline = time.time() + timeout
    delay = 0.5
    while True:
        ok, used = _try_book(gb, label, token)
        if ok:
            break
        if time.time() > deadline:
            raise RuntimeError(f"waited {timeout:.0f}s for {gb:.1f} GB ({label}); "
                               f"{used:.1f} GB reserved elsewhere")
        time.sleep(delay)
        delay = min(delay * 1.5, 15.0)
    try:
        yield
    finally:
        _release(token)


def status() -> str:
    path = _state_dir() / "mem-ledger.json"
    try:
        book = json.loads(path.read_text()) if path.is_file() else {}
    except (OSError, json.JSONDecodeError):
        book = {}
    book = {k: v for k, v in book.items() if _alive(v["pid"])}
    rows = [f"  {v['gb']:4.1f} GB  pid {v['pid']:<8} {v['label']}" for v in book.values()]
    return (f"budget {budget_gb():.1f} GB, reserved {sum(v['gb'] for v in book.values()):.1f} GB, "
            f"MemAvailable {_meminfo('MemAvailable:'):.1f} GB\n" + "\n".join(rows))
