"""Score MestReNova's own 13C prediction against the eval sets, no model involved.

Carbons that are topologically equivalent are merged into one line (mean shift, nC = count),
the way an experimental list reports them. Runs locally against the installed Mnova.

    uv run python evals/nmr/mnova_only.py evals/nmr/data/dev.jsonl evals/nmr/data/forward.jsonl
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

from rdkit import Chem

sys.path.insert(0, str(Path(__file__).parent))
from score import score_nucleus  # noqa: E402

from claude_chemistry.tools.mnova import predict  # noqa: E402


def c13_signals(smiles: str) -> list[dict]:
    mol = Chem.MolFromSmiles(smiles)
    text = predict(smiles, "13C")
    shifts: dict[int, float] = {}
    for line in text.splitlines():
        m = re.match(r"\s*(\d+)\s+C\s+\d+\s+([-\d.]+)", line)
        if m:
            shifts[int(m.group(1))] = float(m.group(2))
    ranks = list(Chem.CanonicalRankAtoms(mol, breakTies=False))
    groups: dict[int, list[float]] = {}
    for i, s in shifts.items():
        groups.setdefault(ranks[i], []).append(s)
    return [{"shift": round(sum(v) / len(v), 2), "nC": len(v)} for v in groups.values()]


def main() -> None:
    for path in sys.argv[1:]:
        recs = [json.loads(x) for x in open(path) if x.strip()]
        n_exp = within = 0
        errs: list[float] = []
        for r in recs:
            try:
                s = score_nucleus(r["c13"], c13_signals(r["smiles"]), "c13")
            except Exception as e:  # noqa: BLE001
                print(f"  {r['id']}: {e}")
                continue
            n_exp += s["n_exp"]
            within += s["within"]
            errs += s["abs_err"]
            print(f"  {r['id']:4} 13C {s['within']}/{s['n_exp']}", flush=True)
        mae = sum(errs) / len(errs) if errs else float("nan")
        print(f"{Path(path).stem}: Mnova 13C MAE {mae:.2f} | ±1.0 {100 * within / n_exp:.1f}% "
              f"({within}/{n_exp})")


if __name__ == "__main__":
    main()
