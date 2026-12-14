"""route_check: bookkeeping for a multistep synthesis, the checks the synthesis paper asks the
model to do by hand (does each product follow from its reactants, is every stereocenter set and
kept, is the last product the target), done by RDKit.

Not a reaction predictor: it cannot say a step will work. It says when a step cannot be right
as written: an element from nowhere, a stereocenter that appears unexplained or vanishes, a
final product that is the target's diastereomer. Offline.
"""

from __future__ import annotations

import re
from collections import Counter
from typing import Any

from claude_agent_sdk import tool
from rdkit import Chem
from rdkit.Chem import Descriptors, rdMolDescriptors

from claude_chemistry.tools.ms import hill, parse_formula

# Formula changes that name themselves (product minus main reactant).
NAMED_DELTAS = {  # Hill formula of (product - main reactant) -> name
    "C5H8O2": "+Boc", "C6H14Si": "+TBS", "C3H8Si": "+TMS", "C16H18Si": "+TBDPS",
    "C9H20Si": "+TIPS", "C7H6": "+Bn", "C2H2O": "+Ac", "C7H4O": "+Bz", "C8H6O2": "+Cbz",
    "C15H10O2": "+Fmoc", "C5H8O": "+THP", "C3H4": "+acetonide", "C8H8O": "+PMB",
    "C2H4O": "+MOM", "CH2": "+CH2 (methylation or homologation)", "O": "+O (oxidation)",
    "H2": "+H2 (reduction)", "H2O": "+H2O (hydration/hydrolysis)",
}


def _mol(smi: str, what: str) -> Chem.Mol:
    m = Chem.MolFromSmiles(smi)
    if m is None:
        raise ValueError(f"{what}: SMILES does not parse: {smi!r}")
    return m


def _formula(m: Chem.Mol) -> Counter[str]:
    return parse_formula(re.sub(r"[+-]\d*$", "", rdMolDescriptors.CalcMolFormula(m)))


def _stereo(m: Chem.Mol) -> tuple[int, int]:
    info = Chem.FindMolChiralCenters(m, includeUnassigned=True, useLegacyImplementation=False)
    return sum(1 for _, c in info if c != "?"), sum(1 for _, c in info if c == "?")


def _delta_name(d: Counter[str]) -> str:
    pos = +d
    neg = +Counter({k: -v for k, v in d.items()})
    key = hill(pos) if pos and not neg else ""
    if key in NAMED_DELTAS:
        return NAMED_DELTAS[key]
    if neg and not pos and hill(neg) in NAMED_DELTAS:
        nm = NAMED_DELTAS[hill(neg)]
        return ("-" + nm[1:]) if nm.startswith("+") else f"-({nm})"
    parts = []
    if pos:
        parts.append("+" + hill(pos))
    if neg:
        parts.append("-" + hill(neg))
    return " ".join(parts) or "no formula change (isomerization / stereo change)"


def check(steps: list[dict[str, Any]], target: str | None) -> list[str]:
    out: list[str] = []
    made: dict[str, int] = {}  # canonical smiles -> step number that made it
    depth: dict[str, int] = {}
    tkey = None
    if target:
        tm = _mol(target, "target")
        tkey = Chem.MolToInchiKey(tm)
        ts, tu = _stereo(tm)
        out.append(f"target {hill(_formula(tm))}, MW {Descriptors.MolWt(tm):.2f}, "
                   f"{ts} defined + {tu} undefined stereocenters")
    last_prod = None
    for i, st in enumerate(steps, 1):
        label = st.get("label") or f"step {i}"
        try:
            reacts = [_mol(s, f"{label} reactant") for s in st.get("reactants", [])]
            reags = [_mol(s, f"{label} reagent") for s in st.get("reagents", [])]
            prod = _mol(st["product"], f"{label} product")
        except (ValueError, KeyError) as e:
            out.append(f"ERROR {e}")
            continue
        if not reacts:
            out.append(f"ERROR {label}: no reactants")
            continue
        pf = _formula(prod)
        avail = Counter()
        for m in reacts + reags:
            avail.update(_formula(m))
        missing = [e for e in pf if e not in ("H",) and avail[e] == 0]
        main = max(reacts, key=lambda m: m.GetNumHeavyAtoms())
        d = Counter(pf)
        d.subtract(_formula(main))
        d = Counter({k: v for k, v in d.items() if v})
        ps, pu = _stereo(prod)
        ms_, mu = _stereo(main)
        line = (f"{label}: {hill(_formula(main))} -> {hill(pf)} ({_delta_name(d)}); "
                f"stereo {ms_}->{ps} defined")
        out.append(line)
        if missing:
            out.append(f"  ERROR {', '.join(missing)} in the product but in no reactant or "
                       "reagent listed")
        heavy_in = sum(m.GetNumHeavyAtoms() for m in reacts + reags)
        if prod.GetNumHeavyAtoms() > heavy_in:
            out.append(f"  ERROR product has {prod.GetNumHeavyAtoms()} heavy atoms; reactants "
                       f"and reagents together have {heavy_in}")
        if pu:
            out.append(f"  WARN  {pu} stereocenter(s) in the product are undefined: say "
                       "whether it is a mixture, or assign them")
        if ps > ms_ and not st.get("stereo_note"):
            out.append(f"  NOTE  {ps - ms_} new defined stereocenter(s): the step must say "
                       "how each is set (substrate control, reagent, catalyst)")
        if ps < ms_ and pu == 0:
            out.append(f"  NOTE  {ms_ - ps} stereocenter(s) of the main reactant are gone "
                       "(destroyed on purpose, e.g. oxidation of a carbinol?)")
        ck = Chem.MolToSmiles(prod)
        dep = 1 + max((depth.get(Chem.MolToSmiles(m), 0) for m in reacts), default=0)
        made[ck], depth[ck] = i, dep
        last_prod = prod
    if last_prod is not None:
        n = len([s for s in steps if s.get("product")])
        lls = max(depth.values()) if depth else 0
        out.append(f"{n} steps; longest linear sequence {lls} (from the reactant graph)")
        if tkey:
            lk = Chem.MolToInchiKey(last_prod)
            if lk == tkey:
                out.append("OK    last product is the target, stereochemistry included")
            elif lk[:14] == tkey[:14]:
                out.append("ERROR last product has the target's connectivity but different "
                           "stereochemistry: a route to a stereoisomer of the target")
            else:
                out.append("ERROR last product is not the target")
    return out


@tool(
    "route_check",
    "Bookkeeping check of a multistep route. steps: list of {label?, reactants: [SMILES], "
    "reagents?: [SMILES], product: SMILES, stereo_note?}. target: SMILES. Per step: formula "
    "change and its name (+Boc, -TBS, +O ...), elements that appear from nowhere, stereocenters "
    "created, lost or left undefined. Route: step count, longest linear sequence, and whether "
    "the last product is the target or only its stereoisomer. Use it on every proposed route "
    "before presenting it.",
    {"type": "object", "properties": {
        "steps": {"type": "array", "items": {"type": "object"}},
        "target": {"type": "string"}},
     "required": ["steps"]},
)
async def route_check(args: dict[str, Any]) -> dict[str, Any]:
    try:
        return {"content": [{"type": "text", "text": "\n".join(
            check(args["steps"], args.get("target")))}]}
    except Exception as e:  # noqa: BLE001
        return {"content": [{"type": "text", "text": f"ERROR: {e}"}], "is_error": True}
