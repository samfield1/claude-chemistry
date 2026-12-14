"""One cross-process file lock that also exists on Windows.

``fcntl`` is POSIX-only and importing it at module scope is what broke the first exe: the whole
tool registry failed to import on Windows with ``No module named 'fcntl'``. Windows gets
``msvcrt.locking`` instead, which locks a byte range rather than the file, and is enough for the
short critical sections here (read JSON, mutate, write JSON).

    with locked(path) as fh:   # fh is an open file handle, already exclusive
        ...
"""

from __future__ import annotations

import contextlib
import os
from collections.abc import Iterator
from pathlib import Path
from typing import IO

if os.name == "posix":
    import fcntl

    def _acquire(fh: IO) -> None:
        fcntl.flock(fh, fcntl.LOCK_EX)

    def _release(fh: IO) -> None:
        fcntl.flock(fh, fcntl.LOCK_UN)
else:  # Windows
    import msvcrt
    import time

    def _acquire(fh: IO) -> None:
        fh.write("\0")  # msvcrt locks a byte range, so there has to be a byte
        fh.flush()
        deadline = time.time() + 30
        while True:
            fh.seek(0)
            try:
                msvcrt.locking(fh.fileno(), msvcrt.LK_NBLCK, 1)
                return
            except OSError:
                if time.time() > deadline:
                    return  # 30 s is longer than any critical section here; proceed uncontended
                time.sleep(0.05)

    def _release(fh: IO) -> None:
        with contextlib.suppress(OSError):
            fh.seek(0)
            msvcrt.locking(fh.fileno(), msvcrt.LK_UNLCK, 1)


@contextlib.contextmanager
def locked(path: Path | str) -> Iterator[IO]:
    """Hold an exclusive lock on ``path`` (created if absent) for the block."""
    with open(path, "a+") as fh:
        _acquire(fh)
        try:
            yield fh
        finally:
            _release(fh)
