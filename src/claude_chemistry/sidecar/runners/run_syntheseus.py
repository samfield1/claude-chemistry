"""Multi-step retrosynthesis: Syntheseus search + RetroChimera (Microsoft, both MIT code).

RetroChimera (Maziarz et al., arXiv 2412.05269) is the recommended default single-step model in
Syntheseus and was preferred over the literature reactions it was trained on by industrial chemists
in blind tests. Search is Retro* (best-first). All local; the checkpoint is cached on disk.

Request: {"smiles": str, "time_limit": 120, "max_routes": 5, "num_results": 5,
          "inventory": "/path/to/stock.smi", "model": "RetroChimera"}
Reply:   {"solved": bool, "nodes": int, "routes": [{"steps", "reactions": [{"smiles",
          "probability"}], "leaves": [{"smiles", "in_stock"}]}]}
"""

from __future__ import annotations

import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from _common import MODELS, serve  # noqa: E402

os.environ.setdefault("SYNTHESEUS_CACHE_DIR", str(MODELS / "cache"))

MODEL_CLASSES = ("RetroChimera", "RetroChimeraEdit", "RetroChimeraDeNovo", "LocalRetro", "MEGAN",
                 "RootAligned", "Chemformer", "Graph2Edits", "MHNreact", "RetroKNN")


def _model(name: str, num_results: int):
    from syntheseus.reaction_prediction import inference
    cls = getattr(inference, f"{name}Model", None)
    if cls is None:
        raise RuntimeError(f"unknown model {name!r}; choose from {', '.join(MODEL_CLASSES)}")
    return cls(use_cache=True, default_num_results=num_results)


def setup() -> None:
    _model(os.environ.get("CHEM_RETRO_MODEL", "RetroChimera"), 3)
    print("checkpoint cached in", os.environ["SYNTHESEUS_CACHE_DIR"])


_INCHIKEY = re.compile(r"^[A-Z]{14}-[A-Z]{10}-[A-Z]$")


def _inchikey_inventory(keys: set[str]):
    """Purchasability by InChIKey. The ZINC in-stock set ships that way (AiZynthFinder's
    zinc_stock.hdf5 stores keys, not structures), so a SMILES inventory cannot be built from it."""
    from rdkit import Chem
    from syntheseus.search.mol_inventory import BaseMolInventory

    class InchiKeyInventory(BaseMolInventory):
        def is_purchasable(self, mol) -> bool:
            rd = mol.rdkit_mol if getattr(mol, "rdkit_mol", None) is not None \
                else Chem.MolFromSmiles(mol.smiles)
            return rd is not None and Chem.MolToInchiKey(rd) in keys

        def __len__(self) -> int:
            return len(keys)

    return InchiKeyInventory()


def _inventory(path: str | None):
    from syntheseus.search.mol_inventory import SmilesListInventory
    p = Path(path) if path else (MODELS / "inventory.smi")
    if not p.is_file():
        raise RuntimeError(f"no building-block inventory at {p}; run setup or pass 'inventory'")
    entries = [ln.split()[0] for ln in p.read_text().splitlines() if ln.strip()]
    if not entries:
        raise RuntimeError(f"inventory {p} is empty")
    if _INCHIKEY.match(entries[0]):
        return _inchikey_inventory(set(entries)), len(entries)
    return SmilesListInventory(smiles_list=entries), len(entries)


def handle(req: dict) -> dict:
    from syntheseus import Molecule
    from syntheseus.search.algorithms.best_first.retro_star import (
        MolIsPurchasableCost,
        RetroStarSearch,
    )
    from syntheseus.search.analysis.route_extraction import iter_routes_time_order
    from syntheseus.search.graph.and_or import AndNode
    from syntheseus.search.node_evaluation.common import (
        ConstantNodeEvaluator,
        ReactionModelLogProbCost,
    )

    inventory, n_stock = _inventory(req.get("inventory"))
    model = _model(req.get("model") or "RetroChimera", int(req.get("num_results", 5)))
    algorithm = RetroStarSearch(
        reaction_model=model, mol_inventory=inventory,
        and_node_cost_fn=ReactionModelLogProbCost(),
        or_node_cost_fn=MolIsPurchasableCost(),  # unpurchasable leaves cost inf
        value_function=ConstantNodeEvaluator(0.0),  # retro*-0: no learned value function
        time_limit_s=float(req.get("time_limit", 120)),
        limit_reaction_model_calls=int(req.get("max_calls", 100)))
    graph, _ = algorithm.run_from_mol(Molecule(req["smiles"]))
    routes = []
    for nodes in iter_routes_time_order(graph, max_routes=int(req.get("max_routes", 5))):
        rxns, leaves = [], []
        for node in nodes:
            if isinstance(node, AndNode):
                rxn = node.reaction
                md = getattr(rxn, "metadata", {}) or {}
                prob = md.get("probability")
                rxns.append({"smiles": str(rxn), "depth": node.depth,
                             "probability": round(float(prob), 4) if prob is not None else None})
            else:
                mol = getattr(node, "mol", None)
                if mol is not None and not any(
                        isinstance(c, AndNode) for c in graph.successors(node) if c in nodes):
                    leaves.append({"smiles": mol.smiles,
                                   "in_stock": bool(inventory.is_purchasable(mol))})
        rxns.sort(key=lambda r: -r["depth"])
        routes.append({"steps": len(rxns), "reactions": rxns, "leaves": leaves})
    return {"solved": bool(routes), "nodes": len(graph), "stock_size": n_stock,
            "model": req.get("model") or "RetroChimera", "routes": routes}


if __name__ == "__main__":
    serve(handle, setup)
