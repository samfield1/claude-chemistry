"""AiZynthFinder retrosynthesis (Genheden et al., J. Cheminf. 2020; MIT).

Public USPTO expansion/filter policies and the ZINC in-stock set, fetched by
``download_public_data`` at setup. Monte Carlo tree search, all local.

Request: {"smiles": str, "time_limit": 60, "iterations": 100, "max_routes": 5}
Reply:   {"solved": bool, "stats": {...}, "routes": [{"score", "steps", "solved",
          "reactions": [{"smiles", "class", "prob"}], "leaves": [{"smiles", "in_stock"}]}]}
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from _common import MODELS, serve


def setup() -> None:
    if not (MODELS / "config.yml").is_file():
        exe = Path(sys.executable).parent / "download_public_data"
        subprocess.run([str(exe), str(MODELS)], check=True)
    write_inventory()


def write_inventory() -> Path:
    """ZINC in-stock set as a plain SMILES file, which is what Syntheseus' inventory wants.

    Written here because this env has pandas/pytables and holds the download; both engines then
    search against the same building blocks, so their routes are comparable.
    """
    out = MODELS.parent / "syntheseus" / "inventory.smi"
    if out.is_file() and out.stat().st_size > 0:
        return out
    import pandas as pd
    df = pd.read_hdf(MODELS / "zinc_stock.hdf5", "table")
    col = "smiles" if "smiles" in getattr(df, "columns", []) else df.columns[0]
    smiles = df[col].dropna().astype(str).unique()
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(smiles) + "\n")
    print(f"inventory: {len(smiles)} building blocks -> {out}")
    return out


def _num(x):
    try:
        return round(float(x), 4)
    except (TypeError, ValueError):
        return None


def handle(req: dict) -> dict:
    from aizynthfinder.aizynthfinder import AiZynthFinder

    cfg = MODELS / "config.yml"
    if not cfg.is_file():
        raise RuntimeError("AiZynthFinder data missing; run setup")
    finder = AiZynthFinder(configfile=str(cfg))
    finder.stock.select(finder.stock.items[0] if "zinc" not in finder.stock.items else "zinc")
    finder.expansion_policy.select("uspto")
    try:
        finder.filter_policy.select("uspto")
    except Exception:  # noqa: BLE001 - filter policy is optional
        pass
    finder.config.search.time_limit = int(req.get("time_limit", 60))
    finder.config.search.iteration_limit = int(req.get("iterations", 100))
    finder.target_smiles = req["smiles"]
    finder.tree_search()
    finder.build_routes()
    stats = finder.extract_statistics()
    routes = []
    scores = list(finder.routes.scores) if getattr(finder.routes, "scores", None) else []
    for i, rt in enumerate(finder.routes.reaction_trees[: int(req.get("max_routes", 5))]):
        rxns = []
        for rxn in rt.reactions():
            md = getattr(rxn, "metadata", {}) or {}
            smi = rxn.reaction_smiles() if hasattr(rxn, "reaction_smiles") else str(rxn)
            rxns.append({"smiles": smi, "class": md.get("classification", ""),
                         "prob": _num(md.get("policy_probability"))})
        leaves = [{"smiles": m.smiles, "in_stock": bool(rt.in_stock(m))} for m in rt.leafs()]
        sc = scores[i] if i < len(scores) else None
        if isinstance(sc, dict):
            sc = next(iter(sc.values()), None)
        routes.append({"score": _num(sc), "steps": len(rxns), "solved": bool(rt.is_solved),
                       "reactions": rxns, "leaves": leaves})
    keep = ("is_solved", "number_of_steps", "number_of_routes", "number_of_solved_routes",
            "search_time", "number_of_nodes", "top_score")
    return {"solved": bool(stats.get("is_solved")),
            "stats": {k: stats.get(k) for k in keep if k in stats}, "routes": routes}


if __name__ == "__main__":
    serve(handle, setup)
