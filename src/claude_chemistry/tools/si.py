"""SI characterization linting and reaction tables.

Parsers adapted from ~/sidekick/prototype/si_check.py (parse_h1, parse_c13, njs_expected,
parse_amounts); HRMS goes through tools/ms.py. Every expected count is computed from the
structure with RDKit, never typed. Offline.
"""

from __future__ import annotations

import re
from typing import Any

from claude_agent_sdk import tool
from rdkit import Chem
from rdkit.Chem import Descriptors

from claude_chemistry.tools.ms import check_hrms, parse_hrms_line, structure_formula

MULT_J = {"s": 0, "m": 0, "d": 1, "t": 1, "q": 1, "p": 1, "quint": 1, "pent": 1, "sext": 1,
          "sxt": 1, "hept": 1, "sept": 1, "hex": 1, "quin": 1}
GAMMA_C_H = 0.25145  # 13C / 1H Larmor frequency ratio


def njs_expected(mult: str) -> int | None:
    m = mult.lower().replace("app", "").replace("br", "").replace(".", "").strip()
    if m in MULT_J:
        return MULT_J[m]
    if re.fullmatch(r"[dtqp]+", m):
        return len(m)
    return None


def parse_h1(body: str) -> list[dict[str, Any]]:
    peaks = []
    for m in re.finditer(r"(-?\d+\.\d+)(?:\s*[-–]\s*(-?\d+\.\d+))?\s*\(([^()]*(?:\([^()]*\))?"
                         r"[^()]*)\)", body):
        inside = m.group(3)
        nh = re.search(r"(\d+(?:\.\d+)?)\s*H\b", inside)
        mult = re.match(r"\s*((?:app\.?\s*|br\.?\s*)*[a-z]+)", inside)
        jm = re.search(r"J\s*(?:\([^)]*\))?\s*=\s*([\d.,\s]+?)\s*Hz", inside)
        peaks.append({"shift": float(m.group(1)),
                      "lo": float(m.group(2)) if m.group(2) else None,
                      "mult": mult.group(1).strip() if mult else "",
                      "J": [float(x) for x in re.findall(r"\d+(?:\.\d+)?", jm.group(1))] if jm
                      else [],
                      "nH": float(nh.group(1)) if nh else None})
    return peaks


def parse_c13(body: str) -> list[float]:
    body = re.sub(r"\((\d+)\s*C\)", r"<\1C>", body)
    body = re.sub(r"\([^()]*\)", " ", body)
    vals: list[float] = []
    for m in re.finditer(r"(-?\d{1,3}\.\d{1,2})(?:\s*<(\d+)C>)?", body):
        vals += [float(m.group(1))] * int(m.group(2) or 1)
    return vals


def _section(text: str, start: str, stops: tuple[str, ...]) -> tuple[str, str] | None:
    m = re.search(start, text, re.IGNORECASE)
    if not m:
        return None
    rest = text[m.end():]
    cut = min((x.start() for s in stops if (x := re.search(s, rest, re.IGNORECASE))), default=len(rest))
    hdr_end = rest.find("δ") if "δ" in rest[:80] else rest.find(")") + 1
    return text[m.start(): m.end() + max(hdr_end, 0)], rest[:cut]


def _mhz(hdr: str) -> float | None:
    m = re.search(r"(\d+(?:\.\d+)?)\s*MHz", hdr)
    return float(m.group(1)) if m else None


def structure_facts(smiles: str) -> dict[str, Any]:
    mol = Chem.MolFromSmiles(smiles)
    if mol is None:
        raise ValueError(f"SMILES does not parse: {smiles!r}")
    nh = sum(a.GetTotalNumHs() for a in mol.GetAtoms())
    exch = sum(a.GetTotalNumHs() for a in mol.GetAtoms() if a.GetSymbol() in ("O", "N", "S"))
    ranks = list(Chem.CanonicalRankAtoms(mol, breakTies=False))
    c_classes = {ranks[a.GetIdx()] for a in mol.GetAtoms() if a.GetSymbol() == "C"}
    n_c = sum(1 for a in mol.GetAtoms() if a.GetSymbol() == "C")
    return {"H": nh, "exch": exch, "C": n_c, "C_unique": len(c_classes)}


def lint(text: str, smiles: str) -> list[str]:
    f = structure_facts(smiles)
    out = [f"structure: {f['H']} H ({f['exch']} on O/N/S), {f['C']} C, {f['C_unique']} "
           "topologically distinct C"]
    stops = (r"\b13C\s*NMR", r"\b1H\s*NMR", r"HRMS", r"\bIR\b", r"\[α\]", r"\bRf\b",
             r"m\.p\.", r"19F\s*NMR", r"31P\s*NMR")
    h = _section(text, r"\b1H\s*NMR", stops)
    c = _section(text, r"\b13C\s*\{?1?H?\}?\s*NMR", stops)
    h_mhz = c_mhz = None
    if h:
        h_mhz = _mhz(h[0])
        peaks = parse_h1(h[1])
        out.append(f"1H: {len(peaks)} signals parsed")
        tot = sum(p["nH"] or 0 for p in peaks)
        if abs(tot - f["H"]) < 0.01:
            out.append(f"OK    1H integrals sum to {tot:g} H = structure")
        elif f["H"] - f["exch"] <= tot < f["H"]:
            out.append(f"WARN  1H integrals sum to {tot:g} H; structure has {f['H']} "
                       f"({f['H'] - tot:g} missing; {f['exch']} exchangeable could be unobserved)")
        else:
            out.append(f"ERROR 1H integrals sum to {tot:g} H; structure has {f['H']}")
        for p in peaks:
            want = njs_expected(p["mult"]) if p["mult"] else None
            if p["nH"] is None:
                out.append(f"ERROR {p['shift']:.2f}: no integration")
            if want is not None and p["lo"] is None and len(p["J"]) != want:
                out.append(f"ERROR {p['shift']:.2f} ({p['mult']}): {len(p['J'])} J value(s), "
                           f"a {p['mult']} needs {want}")
            if p["mult"] in ("dd", "ddd", "dt", "td") and len(set(p["J"])) < len(p["J"]):
                out.append(f"WARN  {p['shift']:.2f} ({p['mult']}): repeated J "
                           f"{p['J']}; equal couplings make a t, not a dd")
        sh = [p["shift"] for p in peaks]
        if any(a < b for a, b in zip(sh, sh[1:], strict=False)):
            out.append("STYLE 1H signals are not in descending order")
        js = [(p["shift"], j) for p in peaks for j in p["J"]]
        lonely = [(s, j) for s, j in js if j >= 2.0 and not any(
            abs(j - j2) <= 0.4 and abs(s - s2) > 0.005 for s2, j2 in js)]
        for s, j in lonely:
            out.append(f"WARN  J = {j:g} Hz at {s:.2f} has no partner within 0.4 Hz (couplings "
                       "are mutual; a partner may hide in an 'm')")
    else:
        out.append("ERROR no 1H NMR data found")
    if c:
        c_mhz = _mhz(c[0])
        vals = parse_c13(c[1])
        n = len(vals)
        if n == f["C"]:
            out.append(f"OK    13C: {n} carbons listed = {f['C']} C")
        elif n == f["C_unique"]:
            out.append(f"OK    13C: {n} lines = {f['C_unique']} distinct carbons (symmetry)")
        elif n < f["C_unique"]:
            out.append(f"WARN  13C: {n} lines for {f['C_unique']} distinct carbons; "
                       f"{f['C_unique'] - n} missing or overlapped (say so, or mark '2C')")
        else:
            out.append(f"WARN  13C: {n} lines for {f['C']} C ({f['C_unique']} distinct): extra "
                       "lines (rotamers, diastereomers, C–F coupling, impurity?)")
        dup = sorted({v for v in vals if vals.count(v) > 1 and not re.search(
            rf"{v}\s*\(\s*\d\s*C", c[1])})
        if dup:
            out.append(f"WARN  13C values repeated without '(2C)': {dup}")
    else:
        out.append("WARN  no 13C NMR data found")
    if h_mhz and c_mhz:
        ratio = c_mhz / h_mhz
        if abs(ratio - GAMMA_C_H) > 0.01:
            out.append(f"WARN  13C at {c_mhz:g} MHz does not pair with 1H at {h_mhz:g} MHz "
                       f"(same magnet would give {h_mhz * GAMMA_C_H:.0f} MHz): two instruments, "
                       "or a typo")
    if re.search(r"HRMS", text):
        try:
            m = parse_hrms_line(text[text.find("HRMS"):])
            out += check_hrms(structure_formula(smiles), m["add"], m["f"], m["calcd"],
                              m["found"])[2:]
        except ValueError as e:
            out.append(f"ERROR HRMS: {e}")
    else:
        out.append("WARN  no HRMS")
    return out


@tool(
    "si_check",
    "Lint one compound's characterization data (the SI paragraph: 1H NMR, 13C NMR, HRMS) "
    "against its structure, like a careful reviewer. Checks 1H integral sum vs H count, "
    "multiplicity vs number of J values, J reciprocity, shift order, 13C line count vs "
    "distinct carbons, 1H/13C spectrometer frequency pairing, and the HRMS line (ion formula, "
    "calcd, ppm, typos). Use it before a chemist submits an SI, or to sanity-check data.",
    {"type": "object", "properties": {"text": {"type": "string"},
                                      "smiles": {"type": "string"}},
     "required": ["text", "smiles"]},
)
async def si_check(args: dict[str, Any]) -> dict[str, Any]:
    try:
        return {"content": [{"type": "text", "text": "\n".join(lint(args["text"],
                                                                     args["smiles"]))}]}
    except Exception as e:  # noqa: BLE001
        return {"content": [{"type": "text", "text": f"ERROR: {e}"}], "is_error": True}


# ---------------------------------------------------------------------------------------------
# Reaction table


def reaction_rows(rows: list[dict[str, Any]], scale_mmol: float | None) -> list[str]:
    """Each row: name, smiles or mw, equiv, optional density (g/mL), molarity (M), purity (%,
    or wt% for solutions/dispersions). One row may carry mass_mg or mmol to set the scale."""
    calc = []
    for r in rows:
        mw = r.get("mw")
        if r.get("smiles"):
            mol = Chem.MolFromSmiles(r["smiles"])
            if mol is None:
                raise ValueError(f"{r.get('name', '?')}: SMILES does not parse")
            mw = Descriptors.MolWt(mol)
        if not mw:
            raise ValueError(f"{r.get('name', '?')}: give smiles or mw")
        calc.append({**r, "mw": float(mw), "equiv": float(r.get("equiv", 1.0))})
    if scale_mmol is None:
        for r in calc:
            pur = float(r.get("purity", 100)) / 100
            if r.get("mmol"):
                scale_mmol = float(r["mmol"]) / r["equiv"]
                break
            if r.get("mass_mg"):
                scale_mmol = float(r["mass_mg"]) * pur / r["mw"] / r["equiv"]
                break
    if not scale_mmol:
        raise ValueError("set the scale: scale_mmol, or mass_mg / mmol on one row")
    out = [f"scale: {scale_mmol:.4g} mmol of limiting reagent (1.00 equiv)",
           f"{'reagent':<22} {'MW':>8} {'equiv':>6} {'mmol':>9} {'mass':>10} {'volume':>10}"]
    for r in calc:
        mmol = scale_mmol * r["equiv"]
        pur = float(r.get("purity", 100)) / 100
        mass = mmol * r["mw"] / pur  # mg of the material as supplied
        vol = ""
        if r.get("molarity"):
            vol = f"{mmol / float(r['molarity']) * 1000:.0f} µL" if mmol / float(
                r["molarity"]) < 1 else f"{mmol / float(r['molarity']):.2f} mL"
        elif r.get("density"):
            ul = mass / float(r["density"])
            vol = f"{ul:.0f} µL" if ul < 1000 else f"{ul / 1000:.2f} mL"
        mass_s = f"{mass:.1f} mg" if mass < 1000 else f"{mass / 1000:.3f} g"
        if r.get("molarity"):
            mass_s = "(solution)"
        out.append(f"{str(r.get('name', '?'))[:22]:<22} {r['mw']:8.2f} {r['equiv']:6.2f} "
                   f"{mmol:9.4g} {mass_s:>10} {vol:>10}")
    out.append("MW from SMILES (RDKit average mass). Mass is of material as supplied (purity "
               "corrected); check hydrates and salt forms, which a SMILES may not carry.")
    return out


@tool(
    "reaction_table",
    "Build a reaction (stoichiometry) table: for each reagent give name and smiles (or mw), "
    "equiv, and optionally density (g/mL), molarity (M, for solutions), purity (%). Set the "
    "scale with scale_mmol or with mass_mg / mmol on one row. Returns mmol, mass and volume "
    "per reagent, computed, never estimated.",
    {"type": "object", "properties": {
        "rows": {"type": "array", "items": {"type": "object"}},
        "scale_mmol": {"type": "number"}},
     "required": ["rows"]},
)
async def reaction_table(args: dict[str, Any]) -> dict[str, Any]:
    try:
        return {"content": [{"type": "text", "text": "\n".join(
            reaction_rows(args["rows"], args.get("scale_mmol")))}]}
    except Exception as e:  # noqa: BLE001
        return {"content": [{"type": "text", "text": f"ERROR: {e}"}], "is_error": True}
