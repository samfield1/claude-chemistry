"""Shared helpers for sidecar runners. Stdlib only: runners execute inside foreign envs."""

from __future__ import annotations

import hashlib
import io
import json
import os
import sys
import traceback
import urllib.request
import zipfile
from pathlib import Path

MODELS = Path(os.environ.get("CHEM_MODELS", "."))
MODELS.mkdir(parents=True, exist_ok=True)


def reply(obj: dict) -> None:
    sys.stdout.write("\n" + json.dumps(obj) + "\n")
    sys.stdout.flush()


def serve(handler, setup=None) -> None:
    """Entry point: ``--setup`` runs setup(); otherwise one JSON request on stdin -> reply."""
    try:
        if "--setup" in sys.argv:
            if setup:
                setup()
            print("setup done")
            return
        req = json.loads(sys.stdin.read() or "{}")
        reply(handler(req))
    except Exception as exc:  # noqa: BLE001 - reported to the caller as a tool error
        traceback.print_exc(file=sys.stderr)
        reply({"error": f"{type(exc).__name__}: {exc}"})


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def download(url: str, dest: Path, sha: str | None = None) -> Path:
    if dest.is_file() and (sha is None or sha256(dest) == sha):
        return dest
    dest.parent.mkdir(parents=True, exist_ok=True)
    tmp = dest.with_suffix(dest.suffix + ".part")
    req = urllib.request.Request(url, headers={"User-Agent": "claude-chemistry-setup"})
    with urllib.request.urlopen(req) as r, open(tmp, "wb") as f:
        while chunk := r.read(1 << 20):
            f.write(chunk)
    if sha and sha256(tmp) != sha:
        tmp.unlink()
        raise RuntimeError(f"checksum mismatch for {url}")
    tmp.rename(dest)
    return dest


class _HTTPRange(io.RawIOBase):
    """Seekable read-only file over HTTP range requests, so zipfile can pull one member."""

    def __init__(self, url: str):
        self.url, self.pos = url, 0
        req = urllib.request.Request(url, method="HEAD",
                                     headers={"User-Agent": "claude-chemistry-setup"})
        with urllib.request.urlopen(req) as r:
            self.size = int(r.headers["Content-Length"])

    def seekable(self):
        return True

    def readable(self):
        return True

    def tell(self):
        return self.pos

    def seek(self, off, whence=0):
        self.pos = {0: off, 1: self.pos + off, 2: self.size + off}[whence]
        return self.pos

    def read(self, n=-1):
        if n is None or n < 0:
            n = self.size - self.pos
        if n == 0 or self.pos >= self.size:
            return b""
        end = min(self.pos + n, self.size) - 1
        req = urllib.request.Request(self.url, headers={
            "Range": f"bytes={self.pos}-{end}", "User-Agent": "claude-chemistry-setup"})
        with urllib.request.urlopen(req) as r:
            data = r.read()
        self.pos += len(data)
        return data

    def readinto(self, b):
        data = self.read(len(b))
        b[:len(data)] = data
        return len(data)


def extract_member(zip_url: str, member_suffix: str, dest: Path, sha: str | None = None) -> Path:
    """Pull one member (matched by path suffix) out of a remote zip without the whole archive."""
    if dest.is_file() and (sha is None or sha256(dest) == sha):
        return dest
    raw = io.BufferedReader(_HTTPRange(zip_url), buffer_size=8 << 20)
    with zipfile.ZipFile(raw) as z:
        name = next((n for n in z.namelist() if n.endswith(member_suffix)), None)
        if name is None:
            raise RuntimeError(f"{member_suffix} not in {zip_url}")
        dest.parent.mkdir(parents=True, exist_ok=True)
        tmp = dest.with_suffix(dest.suffix + ".part")
        with z.open(name) as src, open(tmp, "wb") as f:
            while chunk := src.read(8 << 20):
                f.write(chunk)
    if sha and sha256(tmp) != sha:
        tmp.unlink()
        raise RuntimeError(f"checksum mismatch for {member_suffix}")
    tmp.rename(dest)
    return dest
