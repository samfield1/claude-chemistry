"""Re-aggregate finished forward-NMR runs over a chosen subset of compounds, from the cached
per-compound JSON. No model calls, no re-running.

Why this exists: Simply2D's 13C figure and the model arms' figures were computed over different
compound sets once F04 was found in Simply2D's own training corpus
(`Clc1cc2c(nn1)NCCC2`, via 10.1002/chem.202301417). A comparison is only a comparison if every
arm is scored on the same compounds, so this drops the same ids from every run and reports the
means again.

    uv run python evals/nmr/rescore.py --exclude F04
    uv run python evals/nmr/rescore.py --exclude F04 --runs 'harness-*opus-5-5*'
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
from score import aggregate


def rescore(run: Path, drop: set[str]) -> dict | None:
    by_rep: dict[int, list[dict]] = {}
    ids: set[str] = set()
    for f in sorted(run.glob("*_r*.json")):
        rec = json.loads(f.read_text())
        if rec["id"] in drop or not rec.get("pred"):
            continue
        ids.add(rec["id"])
        by_rep.setdefault(rec["rep"], []).append(rec["score"])
    if not by_rep:
        return None
    n = max(len(v) for v in by_rep.values())
    per = {k: aggregate(v) for k, v in sorted(by_rep.items()) if len(v) == n}
    if not per:
        return None
    mean = lambda sec, key: sum(p[sec][key] for p in per.values()) / len(per)
    return {"run": run.name, "n": n, "reps": len(per),
            "h1_MAE": mean("h1", "MAE"), "c13_MAE": mean("c13", "MAE"),
            "h1_within": mean("h1", "within_pct"), "c13_within": mean("c13", "within_pct"),
            "mult": mean("mult", "exact"), "ids": sorted(ids)}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--exclude", default="", help="comma-separated compound ids to drop")
    ap.add_argument("--runs", default="*", help="glob over evals/nmr/runs/")
    ap.add_argument("--out", default="RESULTS-matched.md")
    a = ap.parse_args()
    drop = {x for x in a.exclude.split(",") if x}

    rows = [r for d in sorted((HERE / "runs").glob(a.runs)) if d.is_dir()
            for r in [rescore(d, drop)] if r]
    if not rows:
        print("no runs matched")
        return
    sets = {tuple(r["ids"]) for r in rows}
    same = ("All runs cover the same compounds." if len(sets) == 1 else
            "**Runs do NOT all cover the same compounds** — compare only rows with the same n.")
    head = (f"# Forward NMR — re-aggregated with {sorted(drop) or 'nothing'} excluded\n\n"
            f"Computed from the cached per-compound scores in `runs/`, not re-run. {same}\n\n")
    lines = ["| run | n x reps | 1H MAE | 13C MAE | 1H ±0.2 % | 13C ±1.0 % | mult exact % |",
             "|---|---|---|---|---|---|---|"]
    for r in rows:
        lines.append(f"| {r['run']} | {r['n']}x{r['reps']} | {r['h1_MAE']:.3f} | "
                     f"{r['c13_MAE']:.2f} | {r['h1_within']:.1f} | {r['c13_within']:.1f} | "
                     f"{r['mult']:.1f} |")
    table = "\n".join(lines)
    (HERE / a.out).write_text(head + table + "\n")
    print(head + table)


if __name__ == "__main__":
    main()
