"""Mass spectrometry: HRMS line checking, ion assignment, formula search, isotope patterns.

Formula and adduct arithmetic is ported from ~/sidekick/src/sidekick/audit/masses.py (strict
parsing, electron-corrected ion masses as ACS asks). The typo diagnosis follows sidekick's
audit/hrms.py (Kozlowski 2025 check-amm; Christmann 2024 HRMS-Checker 2.0). Loss tables come
from ~/claude-lab/scripts/ms_assign.py, rewritten as formulas so every mass is computed.
Offline; all masses from RDKit's periodic table.
"""

from __future__ import annotations

import itertools
import re
from collections import Counter
from dataclasses import dataclass
from typing import Any

from claude_agent_sdk import tool
from rdkit import Chem
from rdkit.Chem import rdMolDescriptors

ELECTRON = 0.000548579909  # u, CODATA 2018
_PT = Chem.GetPeriodicTable()
_D = 2.01410177812
_ELEMENT = re.compile(r"([A-Z][a-z]?)(\d*)")


# ---------------------------------------------------------------------------------------------
# Formula arithmetic (sidekick audit/masses.py)


# Isotope labels as printed in SI formulas ("C18H2279BrNNaO4"). Only Br and Cl: a bare "2H" or
# "13C" cannot be told apart from an atom count ("C2H5", "C13H20"), so those are not accepted.
_LABELS = {"79Br": "Br", "35Cl": "Cl", "81Br": "\u24b7", "37Cl": "\u24b8"}
_ISO_KEY = {"\u24b7": "81Br", "\u24b8": "37Cl"}
_ISO_MASS = {"81Br": (35, 81), "37Cl": (17, 37)}
_TOKEN = re.compile(r"(\u24b7|\u24b8|[A-Z][a-z]?)(\d*)")


def parse_formula(s: str) -> Counter[str]:
    """Hill or any-order formula, optionally with 79/81Br or 35/37Cl labels."""
    s = re.sub(r"[\s\[\]]+", "", s)
    for lab, rep in _LABELS.items():  # a label follows a count or a symbol: H22|79Br
        s = re.sub(rf"(?<=[A-Za-z\d]){lab}(?![a-z])|^{lab}(?![a-z])", rep, s)
    if not s or _TOKEN.sub("", s):
        raise ValueError(f"not a molecular formula: {s!r}")
    c: Counter[str] = Counter()
    for el, n in _TOKEN.findall(s):
        el = _ISO_KEY.get(el, el)
        if el not in _ISO_MASS and el != "D" and _PT.GetAtomicNumber(el) <= 0:
            raise ValueError(f"unknown element {el!r} in {s!r}")
        c[el] += int(n) if n else 1
    return c


def hill(c: Counter[str]) -> str:
    keys = [k for k, v in c.items() if v > 0]
    order = (["C", "H"] + sorted(k for k in keys if k not in ("C", "H"))) if "C" in keys \
        else sorted(keys)
    return "".join(f"{e}{c[e] if c[e] != 1 else ''}" for e in order if c.get(e, 0) > 0)


def structure_formula(smiles: str) -> Counter[str]:
    mol = Chem.MolFromSmiles(smiles)
    if mol is None:
        raise ValueError(f"SMILES does not parse: {smiles!r}")
    return parse_formula(re.sub(r"[+-]\d*$", "", rdMolDescriptors.CalcMolFormula(mol)))


def _el_mass(e: str) -> float:
    if e == "D":
        return _D
    if e in _ISO_MASS:
        return _PT.GetMassForIsotope(*_ISO_MASS[e])
    return _PT.GetMostCommonIsotopeMass(e)


def mono(c: Counter[str]) -> float:
    return sum(_el_mass(e) * n for e, n in c.items())


def average(c: Counter[str]) -> float:
    return sum((_D if e == "D" else _PT.GetAtomicWeight(e)) * n for e, n in c.items())


def dbe(c: Counter[str]) -> float:
    hal = sum(c[x] for x in ("F", "Cl", "Br", "I")) + c["H"] + c["D"] + c["Na"] + c["K"] + c["Li"]
    tetra = c["C"] + c["Si"] + c["Ge"] + c["Sn"]
    tri = c["N"] + c["P"] + c["B"]
    return tetra - hal / 2 + tri / 2 + 1


@dataclass(frozen=True)
class Adduct:
    text: str
    n_m: int
    delta: Counter[str]
    charge: int

    def ion(self, neutral: Counter[str]) -> Counter[str]:
        c: Counter[str] = Counter({e: n * self.n_m for e, n in neutral.items()})
        c.update(self.delta)
        if any(v < 0 for v in c.values()):
            raise ValueError(f"{self.text} removes more atoms than the formula has")
        return +c

    def mz(self, ion: Counter[str], electron: bool = True) -> float:
        return (mono(ion) - (self.charge * ELECTRON if electron else 0.0)) / abs(self.charge)


_ADD = re.compile(
    r"^\[\s*(\d*)\s*M\s*((?:[+-]\s*\d*\s*[A-Z][A-Za-z0-9]*\s*)*)\]\s*(\d*)\s*([+-])\s*[•·]?$")
_TERM = re.compile(r"([+-])\s*(\d*)\s*([A-Z][A-Za-z0-9]*)")
_ALIASES = {"MeOH": "CH4O", "MeCN": "C2H3N", "ACN": "C2H3N", "HCOO": "CHO2", "FA": "CH2O2",
            "NH4": "NH4", "OAc": "C2H3O2", "AcO": "C2H3O2", "DMSO": "C2H6OS", "TFA": "C2HF3O2"}


def parse_adduct(text: str) -> Adduct:
    t = text.replace("−", "-").replace("–", "-").strip()
    for k, v in _ALIASES.items():
        t = re.sub(rf"(?<=[+\-\s\d]){k}\b", v, t)
    m = _ADD.match(t)
    if not m:
        raise ValueError(f"unrecognised ion notation {text!r} (write e.g. [M+Na]+, [M-H]-, "
                         "[M+2H]2+, [2M+H]+)")
    delta: Counter[str] = Counter()
    for sign, k, grp in _TERM.findall(m.group(2)):
        for e, n in parse_formula(grp).items():
            delta[e] += (1 if sign == "+" else -1) * n * int(k or 1)
    z = int(m.group(3) or 1)
    return Adduct(text.strip(), int(m.group(1) or 1), delta, z if m.group(4) == "+" else -z)


def _neutral(smiles: str | None, formula: str | None) -> Counter[str]:
    if smiles:
        return structure_formula(smiles)
    if formula:
        return parse_formula(formula)
    raise ValueError("give smiles or formula")


# ---------------------------------------------------------------------------------------------
# HRMS line check (sidekick audit/hrms.py, two steps: right ion formula, then right numbers)


def _digits_note(printed: str, correct: str) -> str:
    if len(printed) != len(correct) or printed == correct:
        return " (integer part differs)" if printed.split(".")[0] != correct.split(".")[0] else ""
    diff = [i for i, (a, b) in enumerate(zip(printed, correct, strict=True)) if a != b]
    if (len(diff) == 2 and diff[1] == diff[0] + 1 and printed[diff[0]] == correct[diff[1]]
            and printed[diff[1]] == correct[diff[0]]):
        return " (two adjacent digits transposed)"
    if len(diff) == 1:
        return " (single-digit typo)"
    return " (integer part differs)" if printed.split(".")[0] != correct.split(".")[0] else ""


def _delta(written: Counter[str], expected: Counter[str]) -> str:
    keys = sorted(set(written) | set(expected))
    return ", ".join(f"{'+' if written[k] > expected[k] else '-'}{abs(written[k] - expected[k])} {k}"
                     for k in keys if written[k] != expected[k])


_ADD_RE = re.compile(r"\[[^\]]+\]\s*\d*\s*[+\-−]\s*[•·]?")
_NUM = r"(\d+\.\d+)"


def parse_hrms_line(line: str) -> dict[str, str | None]:
    """Pull ion, printed formula, calcd and found out of an SI HRMS line, in either word order:
    'm/z [M+Na]+ calcd for C10H17NNaO4 238.1050, found 238.1052' or
    'calcd. for C8H9ClN3 [M+H]+: 182.0477; found: 182.0478'."""
    t = line.replace("−", "-")
    add = _ADD_RE.search(t)
    calcd = re.search(r"(?:calcd|calc|calculated)\.?.*?" + _NUM, t, re.IGNORECASE)
    found = re.search(r"(?:found|obsd|observed)\.?\s*:?\s*" + _NUM, t, re.IGNORECASE)
    f = re.search(r"(?:calcd|calc|calculated)\.?\s*(?:for)?\s*:?\s*([A-Z][A-Za-z0-9]*)", t, re.IGNORECASE)
    if not (add and calcd and found):
        raise ValueError("could not find ion, calcd and found in the HRMS line")
    formula = f.group(1) if f and re.fullmatch(r"(?:[A-Z][a-z]?\d*)+", f.group(1)) else None
    return {"add": add.group(0).strip(), "f": formula, "calcd": calcd.group(1),
            "found": found.group(1)}


def _which_ion(neutral: Counter[str], value: float, dec: int) -> str | None:
    """Name the ion a wrong calcd value actually belongs to, if it is a common one."""
    tol = 0.5 * 10 ** -dec + 2e-4
    for a in [*POS_ADDUCTS, *NEG_ADDUCTS, "[M-H]+", "[M-CH3]+", "[M-C2H5]+", "[M-C4H9]+"]:
        try:
            add = parse_adduct(a)
            ion = add.ion(neutral)
            if abs(add.mz(ion) - value) <= tol:
                return f"{a} ({hill(ion)})"
            if abs(add.mz(ion, electron=False) - value) <= tol:
                return f"{a} ({hill(ion)}) without the electron correction"
        except ValueError:
            continue
    return None


def check_hrms(neutral: Counter[str], adduct: str, printed_formula: str | None,
               calcd: str | None, found: str | None, ppm_limit: float = 5.0) -> list[str]:
    add = parse_adduct(adduct)
    ion = add.ion(neutral)
    true = add.mz(ion)
    true_s = f"{true:.4f}"
    out = [f"structure {hill(neutral)}  DBE {dbe(neutral):g}",
           f"ion {add.text}: {hill(ion)}  m/z calcd {true_s} (electron-corrected, monoisotopic)"]
    if printed_formula:
        w = parse_formula(printed_formula)
        if w == ion:
            out.append(f"OK    printed formula {printed_formula} is the ion")
        elif w == neutral:
            out.append(f"ERROR printed formula {printed_formula} is the neutral, not the ion; "
                       f"write {hill(ion)}")
        else:
            out.append(f"ERROR printed formula {printed_formula} is not the {add.text} ion of "
                       f"this structure: {_delta(w, ion)}; write {hill(ion)}")
    if calcd:
        dec = len(calcd.split(".")[1])
        tol = 0.5 * 10 ** -dec + 1e-9
        if abs(float(calcd) - true) <= tol:
            out.append(f"OK    calcd {calcd}" + ("" if dec == 4 else f" (but {dec} decimals; "
                                                  "ACS asks for 4)"))
        elif abs(float(calcd) - add.mz(ion, electron=False)) <= tol:
            out.append(f"ERROR calcd {calcd}: electron mass omitted (ChemDraw 'Exact Mass'); "
                       f"write {true_s}")
        elif abs(float(calcd) - (average(ion) - add.charge * ELECTRON) / abs(add.charge)) < 0.01:
            out.append(f"ERROR calcd {calcd}: average mass, not monoisotopic; write {true_s}")
        elif abs(float(calcd) - true) < 0.002:
            out.append(f"ERROR calcd {calcd} != {true_s}: off by {float(calcd) - true:+.4f}, too "
                       "small for a typo; a different mass table or rounding (if every line in "
                       "a paper is off the same way, it is systematic)")
        else:
            other = _which_ion(neutral, float(calcd), dec)
            out.append(f"ERROR calcd {calcd} != {true_s}{_digits_note(calcd, true_s)}"
                       + (f"; it matches {other}" if other else ""))
    if found:
        ppm = (float(found) - true) / true * 1e6
        tag = "OK   " if abs(ppm) <= ppm_limit else "ERROR"
        out.append(f"{tag} found {found}: {ppm:+.1f} ppm ({float(found) - true:+.4f} Da) "
                   f"vs limit {ppm_limit:g} ppm" + ("" if abs(ppm) <= ppm_limit
                                                    else _digits_note(found, true_s)))
    return out


# ---------------------------------------------------------------------------------------------
# Ion assignment: which adduct / loss explains each observed m/z


POS_ADDUCTS = ["[M+H]+", "[M+Na]+", "[M+K]+", "[M+NH4]+", "[M+H-H2O]+", "[M+2H]2+",
               "[M+H+Na]2+", "[2M+H]+", "[2M+Na]+", "[M+CH4O+H]+", "[M+C2H3N+H]+",
               "[M+C2H3N+Na]+", "[M]+"]
NEG_ADDUCTS = ["[M-H]-", "[M+Cl]-", "[M+CHO2]-", "[M+C2H3O2]-", "[M-2H]2-", "[2M-H]-"]
LOSSES = {  # neutral losses seen in-source; formulas, so masses are exact
    "H2O": "H2O", "2 H2O": "H4O2", "NH3": "NH3", "MeOH": "CH4O", "CO": "CO", "CO2": "CO2",
    "HF": "HF", "HCl": "HCl", "HBr": "HBr", "C2H4": "C2H4", "propene": "C3H6",
    "isobutylene (tBu)": "C4H8", "MeCN": "C2H3N", "HCOOH": "CH2O2", "AcOH": "C2H4O2",
    "Boc (C4H8+CO2)": "C5H8O2", "TMSOH": "C3H10OSi", "TBSOH": "C6H16OSi",
    "TBS-F": "C6H15FSi", "BnOH": "C7H8O", "toluene": "C7H8", "acetone (acetonide)": "C3H6O",
    "DHP (THP)": "C5H8O", "TsOH": "C7H8O3S", "MsOH": "CH4O3S", "dibenzofulvene (Fmoc)": "C14H10",
    "Fmoc (C15H10O2)": "C15H10O2", "Cbz (BnOH+CO2)": "C8H8O3", "TrH": "C19H16",
}


def assign_ions(neutral: Counter[str], mzs: list[float], tol_ppm: float, negative: bool
                ) -> list[str]:
    cands: list[tuple[str, float]] = []
    for a in NEG_ADDUCTS if negative else POS_ADDUCTS:
        add = parse_adduct(a)
        try:
            cands.append((a, add.mz(add.ion(neutral))))
        except ValueError:
            continue
        if a in ("[M+H]+", "[M+Na]+", "[M+NH4]+", "[M-H]-"):
            for lname, lf in LOSSES.items():
                loss = parse_formula(lf)
                try:
                    ion = add.ion(neutral)
                    ion.subtract(loss)
                    if any(v < 0 for v in ion.values()):
                        continue
                    cands.append((f"{a} - {lname}", add.mz(+ion)))
                except ValueError:
                    continue
    out = [f"M = {hill(neutral)}, monoisotopic {mono(neutral):.4f}; tolerance {tol_ppm:g} ppm"]
    for mz in mzs:
        hits = sorted(((abs(mz - m) / m * 1e6, n, m) for n, m in cands if abs(mz - m) / m * 1e6
                       <= tol_ppm))
        if hits:
            out.append(f"  {mz:10.4f}  " + "; ".join(f"{n} (calc {m:.4f}, {(mz - m) / m * 1e6:+.1f}"
                                                     " ppm)" for _, n, m in hits[:3]))
        else:
            near = min(cands, key=lambda c: abs(mz - c[1]))
            out.append(f"  {mz:10.4f}  unexplained (nearest {near[0]} {near[1]:.4f}, "
                       f"{mz - near[1]:+.4f} Da); try formula_search")
    if len(mzs) > 1:
        swaps = {"Na/H": 21.98194, "K/H": 37.95588, "NH4/H": 17.02655, "K/Na": 15.97394}
        pairs = []
        for a, b in itertools.combinations(sorted(mzs), 2):
            for n, d in swaps.items():
                if abs((b - a) - d) < 0.003:
                    pairs.append(f"  {a:.4f} / {b:.4f}: differ by {n} swap, same neutral")
        out += pairs
    return out


# ---------------------------------------------------------------------------------------------
# Formula search and isotope pattern


def formula_search(mz: float, adduct: str, tol_ppm: float = 5.0, elements: str = "CHNO",
                   max_counts: dict[str, int] | None = None, limit: int = 15) -> list[str]:
    add = parse_adduct(adduct)
    if add.n_m != 1:
        raise ValueError("formula_search takes a 1M adduct")
    els = parse_formula(elements)
    target_neutral = mz * abs(add.charge) + add.charge * ELECTRON - mono(+add.delta) + \
        mono(Counter({e: -n for e, n in add.delta.items() if n < 0}))
    hetero = [e for e in els if e not in ("C", "H")]
    caps = {"N": 10, "O": 20, "S": 4, "P": 3, "F": 12, "Cl": 4, "Br": 4, "I": 3, "Si": 4,
            "B": 2, "Na": 1, "Sn": 1}
    caps.update(max_counts or {})
    mC, mH = mono(Counter({"C": 1})), mono(Counter({"H": 1}))
    tol = target_neutral * tol_ppm * 1e-6
    res = []
    for combo in itertools.product(*(range(caps.get(e, 4) + 1) for e in hetero)):
        c = Counter(dict(zip(hetero, combo, strict=True)))
        rest = target_neutral - mono(c)
        if rest < -tol:
            continue
        for nC in range(int(rest / mC) + 1):
            h = round((rest - nC * mC) / mH)
            if h < 0:
                continue
            f = +Counter({**c, "C": nC, "H": h})
            m = mono(f)
            if abs(m - target_neutral) > tol:
                continue
            d = dbe(f)
            if d < 0 or d != int(d) or nC == 0 or h > 2 * nC + 3 + f["N"] + f["Si"] * 2:
                continue
            res.append((abs(m - target_neutral), f, d))
    res.sort(key=lambda r: r[0])
    out = [f"neutral mass {target_neutral:.4f} from m/z {mz} as {add.text}; elements "
           f"{','.join(sorted(els))}; {tol_ppm:g} ppm; integer-DBE, H <= 2C+N+3"]
    for err, f, d in res[:limit]:
        out.append(f"  {hill(f):<22} neutral {mono(f):.4f}  {err / target_neutral * 1e6:+.2f} "
                   f"ppm  DBE {d:g}")
    if not res:
        out.append("  no formula in range; widen the tolerance or the element set")
    elif len(res) > limit:
        out.append(f"  ... {len(res) - limit} more; constrain with structure knowledge")
    return out


def _iso_dist(el: str) -> list[tuple[float, float]]:
    z = _PT.GetAtomicNumber(el)
    base = _PT.GetMostCommonIsotope(el)
    out = []
    for iso in range(max(1, base - 6), base + 9):
        try:
            ab = _PT.GetAbundanceForIsotope(z, iso)
        except Exception:  # noqa: BLE001, S112
            continue
        if ab > 0:
            out.append((_PT.GetMassForIsotope(z, iso), ab / 100))
    return out


def isotope_pattern(c: Counter[str], charge: int = 1, top: int = 8) -> list[tuple[float, float]]:
    """Coarse pattern: peaks binned to nominal mass offsets, intensity relative to the max."""
    dist = {0: (0.0, 1.0)}  # nominal offset -> (mean mass excess over mono, probability)
    for el, n in c.items():
        iso = _iso_dist(el) if el != "D" else [(_D, 1.0)]
        m0 = _PT.GetMostCommonIsotopeMass(el) if el != "D" else _D
        for _ in range(n):
            new: dict[int, list[float]] = {}
            for off, (ex, p) in dist.items():
                for mi, pi in iso:
                    q = p * pi
                    if q < 1e-12:
                        continue
                    acc = new.setdefault(off + round(mi - m0), [0.0, 0.0])
                    acc[0] += (ex + mi - m0) * q
                    acc[1] += q
            dist = {k: (v[0] / v[1], v[1]) for k, v in new.items()}
    m_mono = mono(c)
    peaks = [(m_mono + ex, p) for _, (ex, p) in sorted(dist.items())]
    mx = max(p for _, p in peaks)
    out = [((m - charge * ELECTRON) / abs(charge), 100 * p / mx) for m, p in peaks
           if p / mx > 0.001]
    return out[:top]


# ---------------------------------------------------------------------------------------------
# Tools


def _ok(text: str) -> dict[str, Any]:
    return {"content": [{"type": "text", "text": text}]}


def _err(e: Exception) -> dict[str, Any]:
    return {"content": [{"type": "text", "text": f"ERROR: {e}"}], "is_error": True}


@tool(
    "hrms_check",
    "Check an HRMS result the way a reviewer would, with computed (not remembered) masses. "
    "Give the structure (smiles, preferred) or neutral formula, the ion (e.g. '[M+Na]+'), and "
    "optionally the printed ion formula, calcd and found values, or a whole SI line in `line`. "
    "Returns the ion formula, electron-corrected calcd m/z to 4 decimals, ppm error, and a "
    "diagnosis of mistakes: neutral formula printed for the ion, electron mass omitted, "
    "average mass used, transposed or mistyped digits. Also gives the isotope pattern.",
    {"type": "object", "properties": {
        "smiles": {"type": "string"}, "formula": {"type": "string"},
        "adduct": {"type": "string"}, "printed_formula": {"type": "string"},
        "calcd": {"type": "string"}, "found": {"type": "string"}, "line": {"type": "string"},
        "ppm_limit": {"type": "number"}}},
)
async def hrms_check(args: dict[str, Any]) -> dict[str, Any]:
    try:
        neutral = _neutral(args.get("smiles"), args.get("formula"))
        adduct, pf, calcd, found = (args.get("adduct"), args.get("printed_formula"),
                                    args.get("calcd"), args.get("found"))
        if args.get("line"):
            m = parse_hrms_line(args["line"])
            adduct, pf = adduct or m["add"], pf or m["f"]
            calcd, found = calcd or m["calcd"], found or m["found"]
        lines = check_hrms(neutral, adduct or "[M+H]+", pf, calcd, found,
                           float(args.get("ppm_limit") or 5.0))
        add = parse_adduct(adduct or "[M+H]+")
        pat = isotope_pattern(add.ion(neutral), add.charge)
        lines.append("isotope pattern: " + "  ".join(f"{m:.4f} ({i:.0f})" for m, i in pat))
        return _ok("\n".join(lines))
    except Exception as e:  # noqa: BLE001
        return _err(e)


@tool(
    "ms_assign",
    "Explain observed m/z values for a known structure: matches each against common adducts "
    "([M+H]+, [M+Na]+, [M+NH4]+, [2M+Na]+, dications, or negative-mode ions) and in-source "
    "losses (H2O, tBu, Boc, TBSOH, THP, acetonide, Fmoc ...), and flags pairs of peaks that are "
    "the same molecule with a different cation. Use it when an LC-MS shows unexpected peaks.",
    {"type": "object", "properties": {
        "smiles": {"type": "string"}, "formula": {"type": "string"},
        "mz": {"type": "array", "items": {"type": "number"}},
        "tol_ppm": {"type": "number"}, "negative": {"type": "boolean"}},
     "required": ["mz"]},
)
async def ms_assign(args: dict[str, Any]) -> dict[str, Any]:
    try:
        neutral = _neutral(args.get("smiles"), args.get("formula"))
        tol = float(args.get("tol_ppm") or 10.0)
        return _ok("\n".join(assign_ions(neutral, [float(x) for x in args["mz"]], tol,
                                         bool(args.get("negative")))))
    except Exception as e:  # noqa: BLE001
        return _err(e)


@tool(
    "formula_search",
    "Candidate molecular formulas for an accurate m/z: enumerates neutral formulas from the "
    "element set (default CHNO; add e.g. 'CHNOSSiClBr') within tol_ppm, keeping integer DBE "
    "and a sane H count, ranked by error. Use for an unknown peak or to test whether an HRMS "
    "value is unique. max_counts caps elements, e.g. {\"Br\": 1}.",
    {"type": "object", "properties": {
        "mz": {"type": "number"}, "adduct": {"type": "string"}, "tol_ppm": {"type": "number"},
        "elements": {"type": "string"}, "max_counts": {"type": "object"}},
     "required": ["mz"]},
)
async def formula_search_tool(args: dict[str, Any]) -> dict[str, Any]:
    try:
        return _ok("\n".join(formula_search(float(args["mz"]), args.get("adduct") or "[M+H]+",
                                            float(args.get("tol_ppm") or 5.0),
                                            args.get("elements") or "CHNO",
                                            args.get("max_counts"))))
    except Exception as e:  # noqa: BLE001
        return _err(e)
