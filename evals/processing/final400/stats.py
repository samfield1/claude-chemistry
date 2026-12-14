"""Print the count tables that go into README.md (from manifest.json, cache/pool.json,
cache/rejects.json, cache/download_log.json).

    uv run python evals/processing/final400/stats.py
"""

from __future__ import annotations

import collections
import json
from pathlib import Path

HERE = Path(__file__).parent


def table(title: str, rows: dict, total: int) -> None:
    print(f"\n**{title}**\n\n| | n | % |\n|---|---|---|")
    for k, v in sorted(rows.items(), key=lambda kv: -kv[1]):
        print(f"| {k} | {v} | {100 * v / total:.0f} |")


def main() -> None:
    man = json.loads((HERE / "manifest.json").read_text())
    pool = json.loads((HERE / "cache/pool.json").read_text())
    rej = json.loads((HERE / "cache/rejects.json").read_text())
    dl = json.loads((HERE / "cache/download_log.json").read_text())
    n = len(man)
    C = collections.Counter
    print(f"picked {n}")
    for key, title in (("source", "Source"), ("solvent", "Solvent"), ("truth_type", "Truth type"),
                       ("complexity_bin", "Complexity bin"), ("project", "Project / origin")):
        table(title, C(r[key] for r in man), n)
    table("Truth complete (>= 90 % of non-exchangeable H)", C(str(r["truth_complete"]) for r in man), n)
    print("\n**Solvent x truth type**\n")
    sols = sorted({r["solvent"] for r in man})
    tts = sorted({r["truth_type"] for r in man})
    print("| solvent | " + " | ".join(tts) + " |\n" + "|---" * (len(tts) + 1) + "|")
    for s in sols:
        print(f"| {s} | " + " | ".join(str(sum(1 for r in man if r["solvent"] == s
                                               and r["truth_type"] == t)) for t in tts) + " |")
    hv = [r["complexity"]["heavy"] for r in man]
    st = [r["complexity"]["stereo"] for r in man]
    print(f"\nheavy atoms: min {min(hv)} median {sorted(hv)[n // 2]} max {max(hv)}; "
          f"stereocentres: median {sorted(st)[n // 2]}, >=1 in {sum(x > 0 for x in st)}; "
          f"field MHz: {dict(C(int(round(r['field_MHz'], -2)) for r in man))}")
    print(f"clusters {len({r['cluster'] for r in man})}, generic scaffolds "
          f"{len({r['scaffold'] for r in man})}")
    elig = json.loads((HERE / "cache/eligible.json").read_text())
    picked = {r["id"] for r in man}
    print(f"\neligible {len(elig)}; eligible but not picked (caps/diversity): "
          f"{dict(C(e['project'] if e['project'] in ('BMRB', 'P171', 'P42') else 'other nmrXiv' for e in elig if e['id'] not in picked))}")
    print(f"\npool: {len(pool)} ({dict(C(c['source'] for c in pool))})")
    table("Rejected from the pool (reason)", C(rej.values()), len(pool))
    table("Download outcomes", C(v.split(" ")[0] if not v.startswith("no ") else v
                                 for v in dl.values()), len(dl))


if __name__ == "__main__":
    main()
