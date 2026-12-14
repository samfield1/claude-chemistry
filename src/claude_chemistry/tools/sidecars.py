"""Tools backed by third-party models in sidecar envs (see ``claude_chemistry.sidecar``).

All run on this machine. If an env is missing the tool says how to install it, as a tool error.
"""

from __future__ import annotations

import re
from typing import Any

from claude_agent_sdk import tool
from rdkit import Chem
from rdkit.Chem import rdMolDescriptors

from claude_chemistry import sidecar


def _text(body: str) -> dict[str, Any]:
    return {"content": [{"type": "text", "text": body}]}


def _error(exc: Exception) -> dict[str, Any]:
    return {"content": [{"type": "text", "text": f"ERROR: {exc}"}], "is_error": True}


def _split(s: str) -> list[str]:
    return [x for x in re.split(r"[\s,;]+", s.strip()) if x]


def _lines(s: str) -> list[str]:
    return [x.strip() for x in s.strip().splitlines() if x.strip()]


# ---------------------------------------------------------------- names


@tool(
    "iupac_name",
    "IUPAC name for one or more SMILES (whitespace-separated), by Orthonym: rule-based, and every "
    "name is read back to the structure by OPSIN. Tier pin_verified = the Preferred IUPAC Name, "
    "systematic_verified = a correct non-preferred name, abstain = no name (never a guess). Use "
    "this instead of writing a name yourself.",
    {"smiles": str},
)
async def iupac_name(args: dict[str, Any]) -> dict[str, Any]:
    try:
        smis = _split(args["smiles"])
        r = await sidecar.run("names", {"op": "name", "smiles": smis}, timeout=300)
        rows = []
        for x in r["results"]:
            name = x["name"] or f"(no name: {x.get('reason') or 'abstained'})"
            rows.append(f"{x['smiles']}\n  {name}\n  tier: {x['tier']}")
        return _text("\n".join(rows))
    except Exception as exc:  # noqa: BLE001
        return _error(exc)


@tool(
    "name_to_structure",
    "Parse chemical names to structures with OPSIN (systematic IUPAC and many common names; not "
    "trade names). One name per line. Returns canonical SMILES, formula and InChIKey, or says the "
    "name did not parse. Use to check a name in an SI or a vendor listing against a structure.",
    {"names": str},
)
async def name_to_structure(args: dict[str, Any]) -> dict[str, Any]:
    try:
        names = _lines(args["names"])
        r = await sidecar.run("names", {"op": "parse", "names": names}, timeout=180)
        rows = []
        for x in r["results"]:
            mol = Chem.MolFromSmiles(x["smiles"]) if x["smiles"] else None
            if mol is None:
                rows.append(f"{x['name']}\n  did not parse")
                continue
            rows.append(f"{x['name']}\n  SMILES   {Chem.MolToSmiles(mol)}\n  formula  "
                        f"{rdMolDescriptors.CalcMolFormula(mol)}\n  InChIKey "
                        f"{Chem.MolToInchiKey(mol)}")
        return _text("\n".join(rows))
    except Exception as exc:  # noqa: BLE001
        return _error(exc)


# ---------------------------------------------------------------- Simply2D


def _groups(mol: Chem.Mol) -> dict[int, list[int]]:
    ranks = list(Chem.CanonicalRankAtoms(mol, breakTies=False, includeChirality=False))
    g: dict[int, list[int]] = {}
    for i, r in enumerate(ranks):
        g.setdefault(r, []).append(i)
    return g


@tool(
    "nmr_predict_ml",
    "Predict 13C and 1H shifts with Simply2D (graph transformer trained on curated experimental "
    "NMRexp-C data; Kratena lab 2026), locally. Second opinion next to mnova_predict: where the two "
    "agree, trust the value; where they differ by >0.3 ppm (1H) or >3 ppm (13C), treat the "
    "prediction as uncertain. It is a 2D model: blind to stereochemistry, so diastereomers get "
    "identical shifts (use dp5_submit to tell them apart). Args: smiles, solvent (e.g. CDCl3, DMSO-d6; empty if unknown), "
    "nuclei ('13C', '1H' or '13C,1H'). Atom numbers are RDKit indices (0-based); symmetry-"
    "equivalent atoms are listed together.",
    {"smiles": str, "solvent": str, "nuclei": str},
)
async def nmr_predict_ml(args: dict[str, Any]) -> dict[str, Any]:
    try:
        mol = Chem.MolFromSmiles(args["smiles"])
        if mol is None:
            raise ValueError(f"RDKit could not parse SMILES: {args['smiles']!r}")
        smi = args["smiles"]
        nuclei = [n for n in _split(args.get("nuclei") or "13C,1H") if n in ("13C", "1H")]
        r = await sidecar.run("simply2d", {"smiles": [smi], "solvent": args.get("solvent", ""),
                                           "nuclei": nuclei or ["13C", "1H"]}, timeout=600)
        res = r["results"].get(smi) or next(iter(r["results"].values()), {})
        groups = _groups(mol)
        out = [(f"Simply2D prediction for {Chem.MolToSmiles(mol)} "
               f"(solvent: {args.get('solvent') or 'unspecified'})")]
        for nuc in ("13C", "1H"):
            if nuc not in res:
                continue
            shifts = {int(k): float(v) for k, v in res[nuc].items()}
            rows = []
            for members in groups.values():
                hits = [shifts[i] for i in members if i in shifts]
                if not hits:
                    continue
                a = mol.GetAtomWithIdx(members[0])
                nh = a.GetTotalNumHs()
                if (nuc == "13C" and a.GetSymbol() != "C") or (nuc == "1H" and nh == 0):
                    continue
                lab = ",".join(f"{a.GetSymbol()}{i}" for i in members)
                extra = f"  ({nh * len(members)}H)" if nuc == "1H" else ""
                rows.append((sum(hits) / len(hits), f"  {sum(hits) / len(hits):8.2f}  {lab}{extra}"))
            rows.sort(key=lambda t: -t[0])
            label = "1H (on heavy atom)" if nuc == "1H" else "13C"
            out.append(f"\n{label}  ppm  atoms")
            out.extend(r_[1] for r_ in rows)
        return _text("\n".join(out))
    except Exception as exc:  # noqa: BLE001
        return _error(exc)


# ---------------------------------------------------------------- RXNMapper


def _bond_changes(mapped: str) -> list[str]:
    rs, _, ps = mapped.partition(">>")
    if ">" in rs:  # reactants>agents>products
        rs = rs.split(">")[0]

    def bonds(side: str) -> dict[tuple[int, int], float]:
        mol = Chem.MolFromSmiles(side)
        out = {}
        if mol is None:
            return out
        for b in mol.GetBonds():
            a1, a2 = b.GetBeginAtom().GetAtomMapNum(), b.GetEndAtom().GetAtomMapNum()
            if a1 and a2:
                out[tuple(sorted((a1, a2)))] = b.GetBondTypeAsDouble()
        return out

    def symbols(side: str) -> dict[int, str]:
        mol = Chem.MolFromSmiles(side)
        return {a.GetAtomMapNum(): a.GetSymbol() for a in mol.GetAtoms()} if mol else {}

    br, bp = bonds(rs), bonds(ps)
    sym = {**symbols(rs), **symbols(ps)}
    lab = lambda k: f"{sym.get(k[0], '?')}{k[0]}-{sym.get(k[1], '?')}{k[1]}"
    ch = [f"broken  {lab(k)}" for k in br if k not in bp]
    ch += [f"formed  {lab(k)}" for k in bp if k not in br]
    ch += [f"order   {lab(k)} {br[k]:g}->{bp[k]:g}" for k in br if k in bp and br[k] != bp[k]]
    # bonds from a mapped reactant atom to an unmapped one: that atom left (halide, B(OH)2, OH...)
    rmol = Chem.MolFromSmiles(rs)
    if rmol is not None:
        for b in rmol.GetBonds():
            a, c = b.GetBeginAtom(), b.GetEndAtom()
            for x, y in ((a, c), (c, a)):
                if x.GetAtomMapNum() and not y.GetAtomMapNum():
                    ch.append(f"broken  {x.GetSymbol()}{x.GetAtomMapNum()}-{y.GetSymbol()} "
                              "(leaving group)")
    return ch


@tool(
    "atom_map",
    "Atom-map reactions with RXNMapper (attention-guided, trained on USPTO) and list the bonds "
    "broken, formed and changed in order. One reaction SMILES per line (reactants>>products or "
    "reactants>agents>products). Low confidence (<0.5) or a bond list that makes no chemical "
    "sense means the step is unbalanced or unusual: check it. Local.",
    {"reactions": str},
)
async def atom_map(args: dict[str, Any]) -> dict[str, Any]:
    try:
        rxns = _lines(args["reactions"])
        r = await sidecar.run("rxnmapper", {"reactions": rxns}, timeout=300)
        out = []
        for rx, res in zip(rxns, r["results"], strict=False):
            if "error" in res:
                out.append(f"{rx}\n  ERROR {res['error']}")
                continue
            ch = _bond_changes(res["mapped_rxn"])
            out.append(f"{rx}\n  mapped      {res['mapped_rxn']}\n  confidence  "
                       f"{res['confidence']:.3f}\n  " + ("\n  ".join(ch) or "no bond changes"))
        return _text("\n\n".join(out))
    except Exception as exc:  # noqa: BLE001
        return _error(exc)


# ---------------------------------------------------------------- retrosynthesis


def _fmt_chimera(target: str, r: dict) -> str:
    out = [(f"target {target}: {'solved' if r['solved'] else 'NOT solved'}; "
           f"{len(r['routes'])} route(s) from {r['nodes']} nodes explored, model {r['model']}, "
           f"inventory {r['stock_size']} building blocks")]
    for i, rt in enumerate(r["routes"], 1):
        out.append(f"\nroute {i}: {rt['steps']} steps")
        for j, rx in enumerate(rt["reactions"], 1):  # deepest first = forward order
            p = f"  p={rx['probability']}" if rx.get("probability") is not None else ""
            out.append(f"  step {j}: {rx['smiles']}{p}")
        leaves = ", ".join(f"{lf['smiles']}{'' if lf['in_stock'] else ' (NOT in stock)'}"
                           for lf in rt["leaves"])
        out.append(f"  starting materials: {leaves}")
    return "\n".join(out)


def _fmt_aizynth(target: str, r: dict) -> str:
    st = r.get("stats", {})
    out = [(f"target {target}: {'solved' if r['solved'] else 'NOT solved'}; "
           f"{st.get('number_of_solved_routes', '?')} solved of "
           f"{st.get('number_of_routes', '?')} routes, search {st.get('search_time', 0):.0f} s "
           "(AiZynthFinder templates)")]
    for i, rt in enumerate(r["routes"], 1):
        out.append(f"\nroute {i}: {rt['steps']} steps, score {rt['score']}, "
                   f"{'all leaves in stock' if rt['solved'] else 'NOT all in stock'}")
        for j, rx in enumerate(reversed(rt["reactions"]), 1):  # forward order
            cls = f"  [{rx['class']}]" if rx.get("class") else ""
            prob = f"  p={rx['prob']}" if rx.get("prob") is not None else ""
            out.append(f"  step {j}: {rx['smiles']}{cls}{prob}")
        leaves = ", ".join(f"{lf['smiles']}{'' if lf['in_stock'] else ' (NOT in stock)'}"
                           for lf in rt["leaves"])
        out.append(f"  starting materials: {leaves}")
    return "\n".join(out)


@tool(
    "retrosynthesis",
    "Search retrosynthetic routes locally with Syntheseus (Retro* search) driving RetroChimera, "
    "the current state of the art single-step model: it proposes disconnections from a learned "
    "model of reactions rather than a template library, and in blind tests industrial chemists "
    "preferred its suggestions to the literature reactions it was trained on. Routes terminate at "
    "purchasable building blocks. Falls back to AiZynthFinder (USPTO templates) if RetroChimera "
    "is not installed; engine='aizynth' forces it, which is also a useful second opinion, since a "
    "disconnection both models propose is better supported than one only a template gives. "
    "Suggestions are not answers: judge each step's chemo-, regio- and stereoselectivity, check "
    "real availability on SciQuest, and run route_check. Args: smiles, time_limit seconds "
    "(default 120, max 900), engine ('' = best available).",
    {"smiles": str, "time_limit": int, "engine": str},
)
async def retrosynthesis(args: dict[str, Any]) -> dict[str, Any]:
    try:
        mol = Chem.MolFromSmiles(args["smiles"])
        if mol is None:
            raise ValueError(f"RDKit could not parse SMILES: {args['smiles']!r}")
        target = Chem.MolToSmiles(mol)
        tl = max(10, min(int(args.get("time_limit") or 120), 900))
        engine = (args.get("engine") or "").strip().lower()
        if not engine:
            engine = "syntheseus" if sidecar.env_python("syntheseus") else "aizynth"
        if engine in ("syntheseus", "retrochimera"):
            r = await sidecar.run("syntheseus", {"smiles": target, "time_limit": tl,
                                                 "max_routes": 5, "num_results": 5},
                                  timeout=tl + 420)
            return _text(_fmt_chimera(target, r))
        r = await sidecar.run("aizynth", {"smiles": target, "time_limit": tl, "iterations": 1000,
                                          "max_routes": 5}, timeout=tl + 240)
        return _text(_fmt_aizynth(target, r))
    except Exception as exc:  # noqa: BLE001
        return _error(exc)


# ---------------------------------------------------------------- DECIMER


@tool(
    "structure_from_image",
    "Read chemical structures from image files (PNG/JPG of a drawn structure, a cropped scheme "
    "panel) with DECIMER, locally. One path per line; hand_drawn true for sketches. Returns SMILES "
    "with formula and InChIKey. OCR can misread stereo, abbreviations and charges: compare "
    "against the image before relying on it.",
    {"paths": str, "hand_drawn": bool},
)
async def structure_from_image(args: dict[str, Any]) -> dict[str, Any]:
    try:
        paths = _lines(args["paths"])
        r = await sidecar.run("decimer", {"images": paths,
                                          "hand_drawn": bool(args.get("hand_drawn"))},
                              timeout=900)
        out = []
        for x in r["results"]:
            if "error" in x:
                out.append(f"{x['image']}\n  ERROR {x['error']}")
                continue
            mol = Chem.MolFromSmiles(x["smiles"])
            if mol is None:
                out.append(f"{x['image']}\n  raw {x['smiles']} (RDKit cannot parse it)")
                continue
            out.append(f"{x['image']}\n  SMILES   {Chem.MolToSmiles(mol)}\n  formula  "
                       f"{rdMolDescriptors.CalcMolFormula(mol)}\n  InChIKey "
                       f"{Chem.MolToInchiKey(mol)}")
        return _text("\n".join(out))
    except Exception as exc:  # noqa: BLE001
        return _error(exc)


SIDECAR_TOOLS = [iupac_name, name_to_structure, nmr_predict_ml, atom_map, retrosynthesis,
                 structure_from_image]
