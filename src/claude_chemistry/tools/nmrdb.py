"""Empirical NMR shift lookup: atom environments matched against nmrshiftdb2's assigned spectra.

This is the HOSE-code idea (Bremser 1978) done with RDKit: each atom's environment of radius r
is written as a rooted SMILES of the bonds within r of it, with explicit H counts. Every
assigned atom in nmrshiftdb2 (Steinbeck et al., open data, CC-BY-SA) is indexed at r = 1..5.
A query atom is answered from the largest radius that has enough database atoms, with the
median, spread, count and solvent mix, so the model sees evidence, not a bare number.

Offline. The index is built once from the SDF into a local pickle (~/.cache/claude-chemistry),
and the app bundles the pickle. Nothing about a query structure leaves the machine.

Build: uv run python -m claude_chemistry.tools.nmrdb build
"""

from __future__ import annotations

import gzip
import os
import pickle
import statistics
import sys
from collections import defaultdict
from pathlib import Path
from typing import Any

from claude_agent_sdk import tool
from rdkit import Chem, RDLogger

RDLogger.DisableLog("rdApp.*")

MAX_R = 5
CACHE = Path(os.environ.get("CHEM_NMRDB_DIR", Path.home() / ".cache/claude-chemistry/nmrshiftdb2"))
SDF = CACHE / "nmrshiftdb2withsignals.sd"


def index_path() -> Path:
    bundled = Path(__file__).parent.parent / "data" / "nmrdb.pkl.gz"
    return bundled if bundled.exists() else CACHE / "nmrdb.pkl.gz"


def env_key(mol: Chem.Mol, idx: int, r: int) -> str | None:
    if r == 0:
        a = mol.GetAtomWithIdx(idx)
        return f"{a.GetSymbol()}H{a.GetTotalNumHs()}{'a' if a.GetIsAromatic() else ''}"
    bonds = Chem.FindAtomEnvironmentOfRadiusN(mol, r, idx)
    if not bonds:
        return None
    atoms = {idx}
    for b in bonds:
        bd = mol.GetBondWithIdx(b)
        atoms.update((bd.GetBeginAtomIdx(), bd.GetEndAtomIdx()))
    return Chem.MolFragmentToSmiles(mol, atomsToUse=sorted(atoms), bondsToUse=list(bonds),
                                    rootedAtAtom=idx, allHsExplicit=True, isomericSmiles=False,
                                    canonical=True)


def _keys(mol: Chem.Mol, idx: int) -> list[str | None]:
    out, last = [], None
    for r in range(MAX_R + 1):
        k = env_key(mol, idx, r)
        if k is None or (r > 1 and k == last):  # environment stopped growing
            out.append(None)
        else:
            out.append(k)
        last = k if k is not None else last
    return out


def _solvent(block: str) -> str:
    s = block.lower()
    for key, name in (("dmso", "DMSO-d6"), ("chloroform", "CDCl3"), ("cdcl3", "CDCl3"),
                      ("methanol", "CD3OD"), ("cd3od", "CD3OD"), ("d2o", "D2O"),
                      ("acetone", "acetone-d6"), ("benzene", "C6D6")):
        if key in s:
            return name
    return "other"


def _records():
    text = SDF.read_text(errors="replace")
    for chunk in text.split("$$$$"):
        if "M  END" not in chunk:
            continue
        molblock, _, props = chunk.partition("M  END")
        molblock = molblock.removeprefix("\n")  # the newline after the previous $$$$, not the title line
        mol = Chem.MolFromMolBlock(molblock + "M  END", removeHs=False, sanitize=True)
        if mol is None:
            continue
        fields: dict[str, str] = {}
        cur = None
        for line in props.splitlines():
            if line.startswith(">"):
                cur = line[line.find("<") + 1:line.rfind(">")]
                fields[cur] = ""
            elif cur is not None and line.strip():
                fields[cur] += line.strip()
        yield mol, fields


def build() -> None:
    db: dict[str, dict[str, list]] = {"13C": defaultdict(list), "1H": defaultdict(list)}
    inchikeys: list[str] = []
    n = 0
    for mol, f in _records():
        if "NMRMethod" in f or "NMRBasisSet" in f:
            continue  # calculated (QM) spectrum, not an experimental one
        ik = f.get("INChI key", "")[:14]
        solv = _solvent(f.get("Solvent", ""))
        for name, val in f.items():
            if not name.startswith("Spectrum"):
                continue
            nuc = "13C" if "13C" in name else "1H" if ("1H" in name or name.endswith(" H 0")) else None
            if nuc is None:
                continue
            per_atom: dict[int, list[float]] = defaultdict(list)
            for sig in val.split("|"):
                parts = sig.split(";")
                if len(parts) < 3:
                    continue
                try:
                    shift, idx = float(parts[0]), int(parts[2])
                except ValueError:
                    continue
                if idx >= mol.GetNumAtoms():
                    continue
                a = mol.GetAtomWithIdx(idx)
                if nuc == "1H" and a.GetSymbol() == "H":
                    nbrs = a.GetNeighbors()
                    if not nbrs:
                        continue
                    idx = nbrs[0].GetIdx()
                per_atom[idx].append(shift)
            hmol = Chem.RemoveHs(mol, sanitize=False) if nuc else mol
            # map indices: RemoveHs keeps heavy-atom order when H's come last; recompute safely
            heavy_map = {}
            j = 0
            for a in mol.GetAtoms():
                if a.GetAtomicNum() != 1:
                    heavy_map[a.GetIdx()] = j
                    j += 1
            try:
                Chem.SanitizeMol(hmol)
            except Exception:  # noqa: BLE001
                continue
            for idx, shifts in per_atom.items():
                if idx not in heavy_map:
                    continue
                hidx = heavy_map[idx]
                el = hmol.GetAtomWithIdx(hidx).GetSymbol()
                if nuc == "13C" and el != "C":
                    continue
                if nuc == "1H" and hmol.GetAtomWithIdx(hidx).GetTotalNumHs() == 0:
                    continue
                s = statistics.median(shifts)
                for r, k in enumerate(_keys(hmol, hidx)):
                    if k is not None:
                        db[nuc][f"{r}|{k}"].append((round(s, 2), solv, len(inchikeys)))
        inchikeys.append(ik)
        n += 1
        if n % 5000 == 0:
            print(f"  {n} molecules", file=sys.stderr, flush=True)
    out = {"13C": dict(db["13C"]), "1H": dict(db["1H"]), "inchikeys": inchikeys}
    with gzip.open(CACHE / "nmrdb.pkl.gz", "wb") as fh:
        pickle.dump(out, fh, protocol=pickle.HIGHEST_PROTOCOL)
    print(f"indexed {n} molecules; keys 13C={len(out['13C'])} 1H={len(out['1H'])}")


_DB: dict[str, Any] | None = None
EXCLUDE: set[str] = set()  # InChIKey first blocks to hide (benchmark leakage guard)


def load() -> dict[str, Any]:
    global _DB
    if _DB is None:
        with gzip.open(index_path(), "rb") as fh:
            _DB = pickle.load(fh)
    return _DB


def predict_atom(mol: Chem.Mol, idx: int, nuc: str, solvent: str | None = None
                 ) -> dict[str, Any] | None:
    """Largest radius backed by enough independent molecules.

    Each database molecule contributes one value (its median), so one mis-assigned entry or one
    heavily repeated compound can't dominate. r >= 3 needs 2 molecules, r <= 2 needs 3.
    """
    db = load()
    table, iks = db[nuc], db["inchikeys"]
    keys = _keys(mol, idx)
    for r in range(MAX_R, -1, -1):
        k = keys[r]
        if k is None:
            continue
        per_mol: dict[int, list[float]] = {}
        per_mol_solv: dict[int, list[float]] = {}
        for shift, solv, mid in table.get(f"{r}|{k}", ()):
            if iks[mid] in EXCLUDE:
                continue
            per_mol.setdefault(mid, []).append(shift)
            if solvent and solv == solvent:
                per_mol_solv.setdefault(mid, []).append(shift)
        # a molecule whose own spectra disagree on this atom has a mis-assignment: drop its vote
        tol = 1.0 if nuc == "1H" else 5.0
        per_mol = {m: v for m, v in per_mol.items() if max(v) - min(v) <= tol}
        per_mol_solv = {m: v for m, v in per_mol_solv.items() if m in per_mol}
        if len(per_mol) < (2 if r >= 3 else 3):
            continue
        vals = sorted(statistics.median(v) for v in per_mol.values())
        svals = [statistics.median(v) for v in per_mol_solv.values()]
        q = len(vals) // 4
        med = statistics.median(vals)
        if svals and abs(statistics.median(svals) - med) > tol:
            svals = []  # same-solvent subset contradicts the consensus; don't show it
        return {"r": r, "n": len(vals), "median": statistics.median(vals),
                "lo": vals[q], "hi": vals[-1 - q] if q else vals[-1],
                "n_solvent": len(svals),
                "median_solvent": statistics.median(svals) if svals else None,
                "n_mols": len(vals)}
    return None


def lookup_table(smiles: str, nucleus: str = "both", solvent: str | None = None) -> str:
    mol = Chem.MolFromSmiles(smiles)
    if mol is None:
        raise ValueError(f"RDKit could not parse SMILES: {smiles!r}")
    ranks = list(Chem.CanonicalRankAtoms(mol, breakTies=False))
    lines = []
    for nuc in (("13C", "1H") if nucleus == "both" else (nucleus,)):
        lines.append(f"== {nuc} database lookup (nmrshiftdb2, sphere radius r: larger = closer "
                     f"analog; median of per-molecule medians, interquartile range, number of molecules"
                     f"{', same-solvent median' if solvent else ''}) ==")
        lines.append("atom  el  H  sym  r  median    IQR             mols     same-solvent")
        seen = set()
        for a in mol.GetAtoms():
            i = a.GetIdx()
            if nuc == "13C" and a.GetSymbol() != "C":
                continue
            if nuc == "1H" and a.GetTotalNumHs() == 0:
                continue
            sym = ranks[i]
            dup = sym in seen
            seen.add(sym)
            p = predict_atom(mol, i, nuc, solvent)
            tag = f"={min(j for j in range(mol.GetNumAtoms()) if ranks[j] == sym)}" if dup else ""
            if p is None:
                lines.append(f"{i:>4}  {a.GetSymbol():<2} {a.GetTotalNumHs()}  {tag:<4} -  no match")
                continue
            ms = f"{p['median_solvent']:.2f} ({p['n_solvent']})" if p["median_solvent"] is not None else "-"
            lines.append(f"{i:>4}  {a.GetSymbol():<2} {a.GetTotalNumHs()}  {tag:<4} {p['r']}  "
                         f"{p['median']:>7.2f}  [{p['lo']:.2f}-{p['hi']:.2f}]"
                         f"{'':<3} {p['n_mols']:>4}     {ms}")
    lines.append("Notes: r<=2 means only a distant analog exists; weigh it lightly. 1H rows are "
                 "per H-bearing heavy atom (all its H). Diastereotopic CH2 H and exchangeable "
                 "NH/OH are not resolved by this lookup. 'sym =k' marks atoms symmetry-equivalent "
                 "to atom k.")
    return "\n".join(lines)


@tool(
    "nmr_shift_lookup",
    "Empirical 1H/13C shift evidence for every atom of a structure from nmrshiftdb2 "
    "experimental assignments, matched by atom environment (HOSE-like spheres). Returns per "
    "atom the database median, range, and number of matching atoms at the largest matching "
    "radius. Use it as evidence when predicting or assigning spectra; correct it with your own "
    "reasoning where the analog is distant (small r) or the environment is unusual. "
    "nucleus: '13C', '1H' or 'both'. solvent optional (e.g. 'CDCl3', 'DMSO-d6').",
    {"type": "object", "properties": {"smiles": {"type": "string"},
                                      "nucleus": {"type": "string"},
                                      "solvent": {"type": "string"}},
     "required": ["smiles"]},
)
async def nmr_shift_lookup(args: dict[str, Any]) -> dict[str, Any]:
    try:
        text = lookup_table(args["smiles"], args.get("nucleus") or "both", args.get("solvent"))
        return {"content": [{"type": "text", "text": text}]}
    except Exception as exc:  # noqa: BLE001
        return {"content": [{"type": "text", "text": f"ERROR: {exc}"}], "is_error": True}


if __name__ == "__main__":
    if sys.argv[1:] == ["build"]:
        build()
    else:
        print(lookup_table(sys.argv[1], "both", sys.argv[2] if len(sys.argv) > 2 else None))


# ---------------------------------------------------------------------------------------------
# One-call groundwork for an NMR prediction: environments, H counts, diastereotopic CH2,
# exchangeable H, plus the database evidence for each environment.


def _diastereotopic_ch2(mol: Chem.Mol) -> set[int]:
    """Heavy-atom indices of CH2 groups whose two H are diastereotopic.

    Replace each H of a CH2 by deuterium in turn, on one 3D embedding, and compare the two
    isotopomers: identical -> homotopic, mirror images -> enantiotopic (isochronous in an
    achiral solvent), anything else -> diastereotopic.
    """
    from rdkit.Chem import AllChem

    mh = Chem.AddHs(mol)
    if AllChem.EmbedMolecule(mh, randomSeed=7) != 0:
        return set()
    out = set()
    for a in mol.GetAtoms():
        if a.GetTotalNumHs() != 2 or a.GetSymbol() != "C":
            continue
        hs = [n.GetIdx() for n in mh.GetAtomWithIdx(a.GetIdx()).GetNeighbors()
              if n.GetAtomicNum() == 1]
        if len(hs) != 2:
            continue
        smis = []
        for h in hs:
            m2 = Chem.RWMol(mh)
            m2.GetAtomWithIdx(h).SetIsotope(2)
            m2 = m2.GetMol()
            Chem.AssignStereochemistryFrom3D(m2)
            smis.append(Chem.MolToSmiles(Chem.RemoveHs(m2, sanitize=False)))
        if smis[0] == smis[1]:
            continue
        mirror = [s.replace("@@", "!").replace("@", "@@").replace("!", "@") for s in smis[:1]]
        m_mirror = Chem.MolFromSmiles(mirror[0])
        if m_mirror is not None and Chem.MolToSmiles(m_mirror) == smis[1]:
            continue  # enantiotopic
        out.add(a.GetIdx())
    return out


def environments_table(smiles: str, solvent: str | None = None) -> str:
    mol = Chem.MolFromSmiles(smiles)
    if mol is None:
        raise ValueError(f"RDKit could not parse SMILES: {smiles!r}")
    from rdkit.Chem import rdMolDescriptors

    ranks = list(Chem.CanonicalRankAtoms(mol, breakTies=False))
    dia = _diastereotopic_ch2(mol)
    groups: dict[int, list[int]] = {}
    for a in mol.GetAtoms():
        groups.setdefault(ranks[a.GetIdx()], []).append(a.GetIdx())
    formula = rdMolDescriptors.CalcMolFormula(mol)
    n_h = sum(a.GetTotalNumHs() for a in mol.GetAtoms())
    n_c = sum(1 for a in mol.GetAtoms() if a.GetSymbol() == "C")
    lines = [f"formula {formula}; {n_c} C, {n_h} H; solvent {solvent or 'unspecified'}",
             "", "== 1H environments (one row per symmetry class of H-bearing atoms) =="]
    lines.append("atoms        el  nH  type                 db median  IQR            mols  r")
    exp_signals = 0
    for _, idxs in sorted(groups.items(), key=lambda kv: kv[1][0]):
        a = mol.GetAtomWithIdx(idxs[0])
        h = a.GetTotalNumHs()
        if h == 0:
            continue
        nh = h * len(idxs)
        el = a.GetSymbol()
        if el in ("N", "O", "S"):
            kind = "exchangeable"
        elif idxs[0] in dia:
            kind = "CH2 diastereotopic"
        elif a.GetIsAromatic():
            kind = "aromatic CH"
        else:
            kind = {3: "CH3", 2: "CH2", 1: "CH"}.get(h, f"CH{h}")
        exp_signals += 2 if idxs[0] in dia else 1
        p = predict_atom(mol, idxs[0], "1H", solvent)
        ev = (f"{p['median']:>6.2f}    [{p['lo']:.2f}-{p['hi']:.2f}]{'':<4} {p['n_mols']:>4}  {p['r']}"
              if p else "     -    no database match")
        lines.append(f"{','.join(map(str, idxs)):<12} {el:<3} {nh:<3} {kind:<20} {ev}")
    lines.append(f"expected 1H signals if nothing coincides: {exp_signals} "
                 "(each diastereotopic CH2 counts as two 1H signals)")
    lines += ["", "== 13C environments =="]
    lines.append("atoms        nC  H  type        db median  IQR              mols  r")
    n13 = 0
    for _, idxs in sorted(groups.items(), key=lambda kv: kv[1][0]):
        a = mol.GetAtomWithIdx(idxs[0])
        if a.GetSymbol() != "C":
            continue
        n13 += 1
        kind = ("aromatic " if a.GetIsAromatic() else "") + {0: "C", 1: "CH", 2: "CH2", 3: "CH3"}[
            min(a.GetTotalNumHs(), 3)]
        p = predict_atom(mol, idxs[0], "13C", solvent)
        ev = (f"{p['median']:>7.1f}    [{p['lo']:.1f}-{p['hi']:.1f}]{'':<4} {p['n_mols']:>4}  {p['r']}"
              if p else "      -    no database match")
        lines.append(f"{','.join(map(str, idxs)):<12} {len(idxs):<3} {a.GetTotalNumHs()}  {kind:<11} {ev}")
    lines.append(f"expected 13C lines: {n13}")
    lines.append("Evidence quality: r = sphere radius of the matched environment (5 = near-identical"
                 " surroundings, 1-2 = distant analog). Trust r>=3 with several molecules; reason "
                 "from first principles where r<=2 or there is no match.")
    return "\n".join(lines)


@tool(
    "nmr_environments",
    "Groundwork for predicting or assigning 1H/13C NMR, in one call: symmetry classes of every "
    "atom, H count per environment, which CH2 groups are diastereotopic (computed, not guessed),"
    " exchangeable H, the expected number of 1H signals and 13C lines, and nmrshiftdb2 "
    "experimental shift evidence for each environment. Call this first for any NMR question "
    "about a known structure. solvent optional (e.g. 'CDCl3', 'DMSO-d6').",
    {"type": "object", "properties": {"smiles": {"type": "string"},
                                      "solvent": {"type": "string"}},
     "required": ["smiles"]},
)
async def nmr_environments(args: dict[str, Any]) -> dict[str, Any]:
    try:
        return {"content": [{"type": "text",
                             "text": environments_table(args["smiles"], args.get("solvent"))}]}
    except Exception as exc:  # noqa: BLE001
        return {"content": [{"type": "text", "text": f"ERROR: {exc}"}], "is_error": True}
