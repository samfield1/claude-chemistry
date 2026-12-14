"""Floor for the processing benchmark: nmr_process alone, no model.

Runs the same pipeline the harness arm calls (Mnova Advised Processing, autophase, Whittaker,
solvent reference, auto multiplets) with the header solvent and no structure, and writes its
compound multiplet table as the answer. What the model adds on top of this is the harness arm
minus this run; what it costs is the harness arm's whole bill.

    uv run python evals/processing/tool_only.py --split dev
"""

from __future__ import annotations

import argparse
import json
import re
import time
from pathlib import Path

from claude_chemistry.tools.nmrproc import process_mnova

HERE = Path(__file__).parent
ROW = re.compile(r"^\s+(-?\d+\.\d+)\s+(-?\d+\.\d+)-(-?\d+\.\d+)\s+(\S+)\s+(.*?)\s+(-?\d+\.\d+)(?:\s+\(.*\))?$")


def table(report: str) -> list[dict]:
    out, on = [], False
    for line in report.splitlines():
        if line.startswith("multiplets (Mnova"):
            on = True
            continue
        if on and (m := ROW.match(line)):
            js = [float(j) for j in re.findall(r"\d+\.\d+", m[5])]
            out.append({"shift": float(m[1]), "range": [float(m[3]), float(m[2])], "mult": m[4],
                        "J": js, "integral": float(m[6])})
        elif on and line and not line.startswith(" "):
            on = False
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--split", default="dev", choices=["dev", "test", "all"])
    ap.add_argument("--tag", default="")
    a = ap.parse_args()
    split = json.loads((HERE / "split.json").read_text())
    outdir = HERE / "runs" / ("toolonly" + (f"-{a.tag}" if a.tag else ""))
    for cid, v in sorted(split.items()):
        if a.split not in ("all", v["split"]) or (outdir / cid / "answer.md").exists():
            continue
        t0 = time.time()
        try:
            report, _ = process_mnova(str(HERE / "data" / cid / "1H"))
        except Exception as e:  # noqa: BLE001
            print(f"  {cid}: FAILED {type(e).__name__}: {e}", flush=True)
            continue
        out = outdir / cid
        out.mkdir(parents=True, exist_ok=True)
        (out / "report.txt").write_text(report)
        (out / "answer.md").write_text(json.dumps({"peaks": table(report)}))
        (out / "meta.json").write_text(json.dumps(
            {"id": cid, "minutes": round((time.time() - t0) / 60, 2), "tools": ["nmr_process"],
             "tool_calls": 1, "errors": [], "usage": {}}))
        print(f"  {cid} {v['solvent']}: {len(table(report))} multiplets, "
              f"{time.time() - t0:.0f} s", flush=True)


if __name__ == "__main__":
    main()
