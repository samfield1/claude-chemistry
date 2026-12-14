"""RXNMapper atom-to-atom mapping (Schwaller et al., Sci. Adv. 2021; MIT). Weights ship in the wheel.

Request: {"reactions": ["CC(=O)O.OCC>>CC(=O)OCC", ...]}
Reply:   {"results": [{"mapped_rxn": str, "confidence": float}, ...]}
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from _common import serve


def setup() -> None:
    handle({"reactions": ["CC(=O)O.OCC>>CC(=O)OCC"]})


def handle(req: dict) -> dict:
    from rxnmapper import RXNMapper

    rxns = [r for r in req.get("reactions", []) if r]
    mapper = RXNMapper()
    out = []
    for r in rxns:  # one at a time so a bad reaction does not sink the batch
        try:
            res = mapper.get_attention_guided_atom_maps([r])[0]
            out.append({"mapped_rxn": res["mapped_rxn"], "confidence": float(res["confidence"])})
        except Exception as exc:  # noqa: BLE001
            out.append({"error": f"{type(exc).__name__}: {exc}"})
    return {"results": out}


if __name__ == "__main__":
    serve(handle, setup)
