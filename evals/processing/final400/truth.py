"""Reference 1H data in one common format, from four kinds of source.

Common format (data/<id>/truth.json):
    {"type": ..., "ref": <where it came from>, "solvent": ..., "complete": bool,
     "n_H_truth": float, "n_H_structure": int,
     "signals": [{"shift": float|None, "range": [lo, hi]|None, "mult": str|None,
                  "J": [Hz, ...], "nH": float, "atoms": [...]}, ...]}

Types:
    assigned_atoms        per-atom assignments measured on THIS spectrum's sample (BMRB entry,
                          or the nmrshiftdb2 record the nmrXiv deposit was mirrored from)
    assigned_same_cmpd    per-atom assignments for the same compound (InChIKey) in the same
                          solvent, but a separate measurement (nmrshiftdb2 or BMRB), so expect
                          0.01-0.05 ppm concentration/temperature/referencing drift
    si_line               parsed from the paper's SI characterisation line
                          ("1H NMR (500 MHz, CDCl3) δ 7.26 (d, J = 8.0 Hz, 2H), ...")
    table                 per-position table in the paper (P171 flavonoids)
"""

from __future__ import annotations

import re

from rdkit import Chem

# ---------------------------------------------------------------- BMRB NMR-STAR


def bmrb_signals(star: str) -> list[dict]:
    """One signal per assigned shift row; an H atom with k candidate rows (ambiguity code 4)
    gets nH = 1/k on each, matching score.truth()."""
    i = star.find("_Atom_chem_shift.")
    if i < 0:
        return []
    blk = star[i:star.find("stop_", i)]
    cols = [x.strip() for x in blk.splitlines() if x.strip().startswith("_Atom_chem_shift.")]
    it, iv = cols.index("_Atom_chem_shift.Atom_type"), cols.index("_Atom_chem_shift.Val")
    ia = cols.index("_Atom_chem_shift.Atom_ID")
    rows = [x.split() for x in blk.splitlines()
            if x.strip() and not x.strip().startswith(("_", "loop_"))]
    by_atom: dict[str, list[float]] = {}
    for r in rows:
        if len(r) > iv and r[it] == "H":
            try:
                by_atom.setdefault(r[ia], []).append(float(r[iv]))
            except ValueError:
                pass
    return [{"shift": v, "range": None, "mult": None, "J": [], "nH": 1 / len(vs), "atoms": [a]}
            for a, vs in by_atom.items() for v in vs]


# ---------------------------------------------------------------- nmrshiftdb2 SD


def _tagmap(v: str) -> dict[str, str]:
    return {m.group(1): m.group(2).strip()
            for m in re.finditer(r"(\d+):(.*?)(?=\s\d+:|$)", v.strip())}


def _records(path):  # noqa: ANN001, ANN202
    """Stream SD records one at a time (the file is ~140 MB; keep memory flat)."""
    buf: list[str] = []
    with open(path, errors="replace") as fh:
        for line in fh:
            if line.startswith("$$$$"):
                yield "".join(buf)
                buf = []
            else:
                buf.append(line)
    if buf:
        yield "".join(buf)


def nmrshiftdb_index(path, keys: set[str] | None = None) -> dict[str, list[dict]]:  # noqa: ANN001
    """InChIKey-14 -> experimental assigned 1H spectra (predicted ones, listed under the
    'Program' tag, are dropped). With `keys`, only those InChIKey-14s are kept."""
    out: dict[str, list[dict]] = {}
    for r in _records(path):
        if "<Spectrum 1H" not in r:
            continue
        mb = r.split("M  END")[0] + "M  END\n"
        tags = dict(re.findall(r"> <([^>]+)>\n(.*?)\n\n", r, re.S))
        sol, prog = _tagmap(tags.get("Solvent", "")), _tagmap(tags.get("Program", ""))
        fld = _tagmap(tags.get("Field Strength [MHz]", ""))
        m = Chem.MolFromMolBlock(mb)
        if m is None:
            continue
        ik = Chem.MolToInchiKey(m)
        if not ik or (keys is not None and ik[:14] not in keys):
            continue
        for k, v in tags.items():
            if not k.startswith("Spectrum 1H "):
                continue
            idx = k.split()[-1]
            if idx in prog or not v.strip():
                continue
            sig = []
            for part in v.strip().strip("|").split("|"):
                f = part.split(";")
                if len(f) >= 3:
                    try:
                        sig.append((float(f[0]), int(f[2])))
                    except ValueError:
                        pass
            if sig:
                out.setdefault(ik[:14], []).append(
                    {"nsdb_id": tags.get("nmrshiftdb2 ID", "").strip(), "spec": idx,
                     "solvent": sol.get(idx), "field": fld.get(idx), "molblock": mb,
                     "raw": f"rawdata 1H {idx}" in tags, "pairs": sig})
    return out


def nmrshiftdb_signals(rec: dict) -> list[dict]:
    """Shift rows are keyed to heavy-atom indices; each atom's H count is shared over its
    rows (a diastereotopic CH2 listed twice gets 1 H per row)."""
    m = Chem.MolFromMolBlock(rec["molblock"])
    rows: dict[int, list[float]] = {}
    for s, a in rec["pairs"]:
        rows.setdefault(a, []).append(s)
    out = []
    for a, ss in rows.items():
        nh = m.GetAtomWithIdx(a).GetTotalNumHs() if a < m.GetNumAtoms() else 1
        nh = nh or 1
        for s in ss:
            out.append({"shift": s, "range": None, "mult": None, "J": [], "nH": nh / len(ss),
                        "atoms": [a]})
    return out


# ---------------------------------------------------------------- SI 1H lines

_HEAD = re.compile(r"1\s*H\s*[- ]?NMR\s*\(([^)]*)\)\s*[:,]?\s*(?:δ|d|δ)?\s*H?\s*[=:]?\s*(?:\(ppm\))?",
                   re.I)
_NUM = r"-?\d+(?:\.\d+)?"


def parse_si_line(text: str) -> dict | None:
    """'1H NMR (400 MHz, CDCl3) δ 7.26 (d, J = 8.0 Hz, 2H), 3.50-3.41 (m, 1H), ...' ->
    {"field": 400, "solvent": "CDCl3", "signals": [...]}. Handles δ/δH, en/em dashes for
    ranges, '(2H, d, J = ...)' order, 'br s', 'dd, J = 8.0, 2.0 Hz', and 'J1 = ' forms."""
    m = _HEAD.search(text)
    if not m:
        return None
    hdr = m.group(1)
    fm = re.search(r"(\d{3})\s*MHz", hdr)
    sm = re.search(r"(CDCl3|CD3OD|DMSO[- ]?d6|D2O|CD3CN|acetone[- ]?d6|C6D6|CD2Cl2|methanol[- ]?d4|"
                   r"pyridine[- ]?d5|THF[- ]?d8)", hdr.replace("‐", "-"), re.I)
    body = text[m.end():]
    stop = re.search(r"(13\s*C\s*[- ]?NMR|19\s*F|HRMS|IR \(|\[α\]|MS \(|Anal\.|LRMS|ESI)", body)
    body = body[:stop.start()] if stop else body[:3000]
    body = body.replace("\n", " ").replace("–", "-").replace("−", "-").replace("—", "-")
    sigs = []
    for sm_ in re.finditer(rf"({_NUM})(?:\s*-\s*({_NUM}))?\s*\(([^()]*(?:\([^()]*\)[^()]*)*)\)", body):
        a, b, inner = sm_.group(1), sm_.group(2), sm_.group(3)
        nh = re.search(r"(\d+(?:\.\d+)?)\s*H\b", inner)
        if not nh:
            continue
        a = float(a)
        if not -1 < a < 16:
            continue
        mult = re.search(r"\b(br\.?\s*s|br\.?\s*d|br\.?\s*t|br|app\.?\s*\w+|s|d|t|q|p|m|dd|dt|td|ddd|"
                         r"dq|qd|tt|ddt|dddd|quint|sext|sept|hept|AB|ABq|ov|bs)\b", inner)
        js = [float(x) for x in re.findall(rf"(?<![\d.])(\d{{1,2}}\.\d)(?=\s*(?:,|Hz|and|\)|$))",
                                          inner.split("J", 1)[1])] if "J" in inner else []
        rng = sorted([a, float(b)]) if b is not None else None
        sigs.append({"shift": None if rng else a, "range": rng,
                     "mult": mult.group(1) if mult else None, "J": js,
                     "nH": float(nh.group(1)), "atoms": []})
    if not sigs:
        return None
    return {"field": int(fm.group(1)) if fm else None, "solvent": sm.group(1) if sm else None,
            "signals": sigs}


# ---------------------------------------------------------------- P171 flavonoid tables


def flavonoid_table(xml: str) -> dict[tuple[str, str], list[dict]]:
    """Table 1 of Planta Med 10.1055/a-2706-7473: rows of flavonoid x solvent, columns 2-H ...
    4'-OH, 1''-H. Returns {(name, solvent): signals}; nH per position from the column name and
    the B-ring symmetry (2'/6' and 3'/5' share a value when the table gives the same number)."""
    tw = re.findall(r"<table-wrap.*?</table-wrap>", xml, re.S)[0]
    head = [re.sub(r"<[^>]+>", "", c).strip() for c in re.findall(r"<th[^>]*>(.*?)</th>", tw, re.S)]
    cols = head[2:]
    out, name = {}, None
    for tr in re.findall(r"<tr[^>]*>(.*?)</tr>", tw, re.S):
        cells = [re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", c)).strip()
                 for c in re.findall(r"<td[^>]*?/>|<td[^>]*>(.*?)</td>", tr, re.S)]
        if not cells:
            continue
        if len(cells) >= 1 and "," in cells[0] and len([c for c in cells if c]) <= 2:
            name = cells[0].split(",")[0].strip()
            continue
        if len(cells) < 3:
            continue
        if cells[0] and "," in cells[0]:  # name and first solvent on one row
            name = cells[0].split(",")[0].strip()
            cells = cells[1:]
        solv, vals = cells[0], cells[1:]
        sigs = []
        for col, v in zip(cols, vals, strict=False):
            mm = re.match(rf"({_NUM})\s*(\w+)?\s*(?:\(([^)]*)\))?", v)
            if not mm:
                continue
            js = [float(x) for x in re.findall(_NUM, mm.group(3) or "")]
            sigs.append({"shift": float(mm.group(1)), "range": None, "mult": mm.group(2),
                         "J": js, "atoms": [col],
                         # the last column holds the anomeric H or, for methyl ethers, OMe (3H)
                         "nH": 3.0 if col.startswith("1′′") and 3.5 < float(mm.group(1)) < 4.1
                         and mm.group(2) in (None, "s") else 1.0})
        out[(name, solv)] = sigs
    return out
