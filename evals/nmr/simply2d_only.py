"""Score Simply2D's own 1H/13C prediction against the eval sets, no model involved.

The question this answers: is Simply2D more accurate than the bare model on these compounds? If
it is not, feeding it to the model cannot help, which is what we already found for Mnova (13C MAE
1.59 against Opus 5.5's 0.79).

Equivalent atoms are merged into one line, the way an experimental list reports them. Runs
locally through the simply2d sidecar.

    uv run python evals/nmr/simply2d_only.py evals/nmr/data/dev.jsonl evals/nmr/data/forward.jsonl
    uv run python evals/nmr/simply2d_only.py --exclude F04 evals/nmr/data/forward.jsonl

``--exclude`` drops compounds by id. F04 is in Simply2D's own 13C training corpus (same skeleton,
a different paper: 10.1002/chem.202301417), so its shifts may be recalled rather than predicted;
the honest number for a held-out comparison is the one without it.
"""

from __future__ import annotations

import asyncio
import json
import sys
from pathlib import Path

from rdkit import Chem

sys.path.insert(0, str(Path(__file__).parent))
from score import score_nucleus  # noqa: E402

from claude_chemistry import sidecar  # noqa: E402


def signals(smiles: str, per: dict, nucleus: str) -> list[dict]:
    """Merge symmetry-equivalent atoms, as an experimental list does."""
    mol = Chem.MolFromSmiles(smiles)
    key = "13C" if nucleus == "c13" else "1H"
    shifts = {int(k): float(v) for k, v in (per.get(key) or {}).items()}
    ranks = list(Chem.CanonicalRankAtoms(mol, breakTies=False, includeChirality=False))
    groups: dict[int, list[tuple[int, float]]] = {}
    for i, s in shifts.items():
        a = mol.GetAtomWithIdx(i)
        if nucleus == "c13" and a.GetSymbol() != "C":
            continue
        if nucleus == "h1" and a.GetTotalNumHs() == 0:
            continue
        groups.setdefault(ranks[i], []).append((i, s))
    out = []
    for members in groups.values():
        mean = sum(s for _, s in members) / len(members)
        if nucleus == "c13":
            out.append({"shift": round(mean, 2), "nC": len(members)})
        else:
            nh = sum(mol.GetAtomWithIdx(i).GetTotalNumHs() for i, _ in members)
            out.append({"shift": round(mean, 3), "nH": nh, "mult": "", "J": []})
    return out


async def main() -> None:
    args = sys.argv[1:]
    drop = set()
    if "--exclude" in args:
        i = args.index("--exclude")
        drop = {x for x in args[i + 1].replace(",", " ").split() if x}
        del args[i:i + 2]
    paths = [p for p in args if not p.startswith("-")]
    for path in paths:
        recs = [json.loads(x) for x in open(path) if x.strip()]
        if drop:
            kept = [r for r in recs if r["id"] not in drop]
            print(f"{Path(path).stem}: excluding {sorted(drop & {r['id'] for r in recs})} "
                  f"({len(recs)} -> {len(kept)} compounds)")
            recs = kept
        res = await sidecar.run("simply2d", {"smiles": [r["smiles"] for r in recs],
                                             "solvent": "", "nuclei": ["13C", "1H"]},
                                timeout=1800)
        totals = {n: {"n": 0, "within": 0, "errs": []} for n in ("c13", "h1")}
        for r in recs:
            per = res["results"].get(r["smiles"], {})
            if not per:
                print(f"  {r['id']}: no prediction")
                continue
            for nucleus, field in (("c13", "c13"), ("h1", "h1")):
                if not r.get(field):
                    continue
                try:
                    s = score_nucleus(r[field], signals(r["smiles"], per, nucleus), nucleus)
                except Exception as e:  # noqa: BLE001
                    print(f"  {r['id']} {nucleus}: {e}")
                    continue
                t = totals[nucleus]
                t["n"] += s["n_exp"]
                t["within"] += s["within"]
                t["errs"] += s["abs_err"]
            print(f"  {r['id']:4} done", flush=True)
        for nucleus, label in (("h1", "1H ±0.2"), ("c13", "13C ±1.0")):
            t = totals[nucleus]
            if not t["n"]:
                continue
            mae = sum(t["errs"]) / len(t["errs"]) if t["errs"] else float("nan")
            print(f"{Path(path).stem}: Simply2D {nucleus} MAE {mae:.3f} | {label} "
                  f"{100 * t['within'] / t['n']:.1f}% ({t['within']}/{t['n']})")


if __name__ == "__main__":
    asyncio.run(main())
