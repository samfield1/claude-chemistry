"""Stage 1: harvest public nmrXiv metadata into cache/ (read-only GETs, sequential, backoff).

    uv run python evals/processing/final400/harvest.py samples   # 23 list pages
    uv run python evals/processing/final400/harvest.py projects  # project details (citations)
    uv run python evals/processing/final400/harvest.py nmrium    # NMRium state per 1H sample
"""

from __future__ import annotations

import glob
import json
import sys
import time
import urllib.request
from pathlib import Path

HERE = Path(__file__).parent
CACHE = HERE / "cache"
API = "https://nmrxiv.org/api/v1/"
UA = {"User-Agent": "nmr-benchmark-builder/0.1 (read-only)"}


def get(url: str, tries: int = 4, timeout: int = 120) -> bytes:
    for k in range(tries):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read()
        except Exception as e:  # noqa: BLE001
            if k == tries - 1:
                raise
            print("retry", url, e, flush=True)
            time.sleep(2 ** (k + 1))
    raise RuntimeError


def samples() -> list[dict]:
    out = []
    for f in sorted(glob.glob(str(CACHE / "samples_*.json"))):
        out += json.loads(Path(f).read_text())["data"]
    return out


def is_1h(s: dict) -> bool:
    return any("1d - 1H" in (e or "") for e in (s.get("experiment_types") or []))


def main(stage: str) -> None:
    CACHE.mkdir(exist_ok=True)
    if stage == "samples":
        p, last = 1, 1
        while p <= last:
            f = CACHE / f"samples_{p}.json"
            if not f.exists():
                f.write_bytes(get(API + f"list/samples?page={p}"))
                time.sleep(0.5)
            last = json.loads(f.read_text())["meta"]["last_page"]
            p += 1
    elif stage == "projects":
        (CACHE / "projects").mkdir(exist_ok=True)
        ids = sorted({s["doi"].split(".")[2].upper() for s in samples()
                      if s.get("doi") and s["doi"].count(".") >= 3})
        for pid in ids:
            f = CACHE / "projects" / f"{pid}.json"
            if not f.exists():
                try:
                    f.write_bytes(get(API + pid))
                except Exception as e:  # noqa: BLE001
                    print("FAIL", pid, e)
                time.sleep(0.3)
        print(len(ids), "projects")
    elif stage == "nmrium":
        (CACHE / "nmrium").mkdir(exist_ok=True)
        todo = [s for s in samples() if is_1h(s) and s.get("molecules")]
        for i, s in enumerate(todo):
            f = CACHE / "nmrium" / f"{s['id']}.json"
            if f.exists():
                continue
            try:
                f.write_bytes(get(API + f"samples/{s['id']}/nmriumInfo"))
            except Exception as e:  # noqa: BLE001
                print("FAIL", s["id"], e, flush=True)
            if i % 100 == 0:
                print(i, len(todo), flush=True)
            time.sleep(0.2)


if __name__ == "__main__":
    main(sys.argv[1])
