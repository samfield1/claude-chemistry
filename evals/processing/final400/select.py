"""Build the held-out raw-1H processing benchmark (target ~400; see README for what was reached).

    uv run python evals/processing/final400/harvest.py samples     # nmrXiv metadata -> cache/
    uv run python evals/processing/final400/harvest.py projects
    uv run python evals/processing/final400/select.py candidates   # pool + truth availability
    uv run python evals/processing/final400/select.py download     # raw 1H only, into data/<id>/
    uv run python evals/processing/final400/select.py qc           # nmrglue read + quick FT S/N
    uv run python evals/processing/final400/select.py pick         # diversity pick -> manifest.json

cache/ must also hold the BMRB tag dumps (bmrb2_*.json, api.bmrb.io get_all_values_for_tag),
nmrshiftdb/nmrshiftdb2withsignals.sd (SourceForge), and the SI/paper files under si/ (Europe
PMC supplementaryFiles + fullTextXML). All of it is public and read-only.

Rules
-----
Eligibility (all must hold)
  * real raw time-domain data: Bruker fid + acqus readable by nmrglue (no processed-only data)
  * 1D 1H, SFO1 >= 299 MHz, TD >= 8k complex points, NS >= 1
  * not water-suppressed / fragment-screening: PULPROG without noesy/cpmg/excitation sculpting/
    watergate/WET, and BMRB ids >= bmse011000 (buffered H2O/DMSO fragment library) excluded.
    Single-frequency presaturation of residual HDO (zgpr, zgcppr) is allowed, as in the dev set,
    and flagged (manifest "presat"); a plain zg/zg30 experiment is preferred when both exist.
  * solvent from acqus SOLVENT in {CDCl3, DMSO-d6, D2O, CD3OD, CD3CN} (others kept only as filler)
  * quick-FT S/N: the 20th-tallest local maximum (above 5 noise SD) must be >= 20 x noise SD
    (magnitude spectrum, 0.3 Hz EM; noise SD from the quietest 0.5 ppm window outside
    -1.5..13 ppm). The tallest peak is usually solvent or TMS, so it says little.
  * a usable truth (truth.py types) whose solvent matches the acquisition solvent, and whose H
    count covers >= 70 % of the structure's non-exchangeable H (else "partial", dropped unless
    type is table, see README)
  * the spectral window (O1 +- SW/2, uncalibrated) covers every reference shift with 0.1 ppm
    to spare; narrowed sweeps that pass are flagged (manifest "narrow_sweep")
  * not one of the 40 dev/test ids in ../split.json and not the same compound (InChIKey-14)

Non-metabolite filter (BMRB and nmrXiv alike)
  drop if: heavy atoms < 10; or a free alpha-amino acid / small peptide (<= 3 residues); or a
  N-acyl amino acid; or a sugar / cyclitol / polyol (>= 3 sp3 C-OH with a ring O or < 16 heavy
  atoms); or any P-containing compound (phosphates, nucleotides, CoA); or acyclic with <= 1
  heteroatom type; or, in D2O, acyclic or a small (< 15 heavy atom) acid/salt.

Complexity (common.complexity, from structure): score = 0.04*heavy + 0.5*min(stereo,6)
  + 0.3*min(diastereotopic CH2,8) + 0.12*min(H environments,25) + 0.15*min(sp3 H env,15)
  + 0.25*min(exchangeable H,4) + 0.5*[aromatic and aliphatic H]. Bins: easy < 4, medium 4-7,
  hard >= 7. Targets: easy 20 %, medium 45 %, hard 35 % (relaxed when a bin runs dry).

Diversity: Morgan r=2 2048-bit fingerprints, Butina clustering at Tanimoto distance 0.6 over
  the whole eligible pool (cluster id in the manifest), plus Bemis-Murcko generic scaffold.
  Picking is greedy round-robin: within each solvent quota, repeatedly take the next spectrum
  from the least-used cluster, preferring the complexity bin furthest below target, with caps
  of 12 spectra per nmrXiv project (25 for P42, a collection of unrelated natural products), 2 per Butina cluster per solvent (raised to 3, then 4, once
  every cluster has been visited), D2O capped at 25 % of 400,, and no BMRB cap (it was 100 until Samuel lifted it on
  2026-12-12 because nmrXiv references ran out).

Solvent quotas (of what exists): CDCl3 40 %, DMSO-d6 25 %, D2O 20 %, CD3OD 10 %, CD3CN 5 %;
  shortfall in one solvent is filled from the others in that order of priority.
"""

from __future__ import annotations

import sys

# This file is named select.py (the deliverable name), which shadows the stdlib `select`
# module that urllib/socket import. Take the script directory off sys.path for the stdlib
# imports, then put it back (at the end) for common.py and truth.py.
_HERE_DIR = sys.path.pop(0)

import collections
import glob
import io
import json
import re
import shutil
import time
import zipfile
from pathlib import Path

import numpy as np
from rdkit import Chem, DataStructs
from rdkit.Chem import AllChem
from rdkit.Chem.Scaffolds import MurckoScaffold
from rdkit.ML.Cluster import Butina

sys.path.append(_HERE_DIR)
from common import CACHE, DATA, HERE, HttpFile, complexity, complexity_bin, get, norm_solvent
import truth as T

BMRB = "https://bmrb.io/ftp/pub/bmrb/metabolomics/entry_directories/"
SPLIT = json.loads((HERE.parent / "split.json").read_text())
POOL = HERE / "cache" / "pool.json"
QC = HERE / "cache" / "qc.json"
MAIN = ("CDCl3", "DMSO-d6", "D2O", "CD3OD", "CD3CN")
QUOTA = {"CDCl3": 0.40, "DMSO-d6": 0.25, "D2O": 0.20, "CD3OD": 0.10, "CD3CN": 0.05}
#: hard ceilings (fraction of the 400 target): D2O is the metabolomics-heavy solvent
SOLVENT_MAX = {"D2O": 0.25}
BIN_TARGET = {"easy": 0.20, "medium": 0.45, "hard": 0.35}
SI_PROJECTS = {  # nmrXiv project -> (SI text, paper DOI)
    "P164": ("si/P164_si/CHEM-32-e70928-s001.txt", "10.1002/chem.70928"),
    "P127": ("si/P127_si/3_ChemBioChem_C21OAc_SI_ 2025-11-22_PK.txt", "10.1002/cbic.202500794"),
}
#: per-project cap is 12 (analogue series); P42 is a collection of unrelated natural products
#: ("Classics in Spectroscopy": strychnine, capsanthin, thujones, ...), so the cap is lifted
PROJECT_CAP = {"P42": 25}
#: BMRB was capped at 100 (~25 %); Samuel lifted the cap when nmrXiv references ran out
BMRB_CAP = 10_000
#: nmrXiv projects that are mirrors of nmrshiftdb2 records (same sample, same FID)
NSDB_MIRRORS = {"P10", "P126", "P129", "P133", "P135", "P136", "P138", "P139", "P140", "P141",
                "P142"}
#: solvent-suppression schemes that distort a wide band or need H2O (screening-style samples)
BAD_PULPROG = re.compile(r"(noesy|cpmg|zgesgp|esgp|^zges|wg|watergate|sculpt|wet|dpfgse|1d_sat)",
                         re.I)
#: single-frequency presaturation of residual HDO (zgpr, zgcppr): allowed, as in the dev set
#: (28 of its 40 spectra), but flagged in the manifest
PRESAT = re.compile(r"pr", re.I)


def ik14(m) -> str:  # noqa: ANN001
    try:
        return Chem.MolToInchiKey(m)[:14]
    except Exception:  # noqa: BLE001
        return ""


def dev_keys() -> set[str]:
    keys = set()
    for cid in SPLIT:
        f = HERE.parent / "data" / cid / f"{cid}.sdf"
        if f.exists():
            m = Chem.MolFromMolBlock(f.read_text().split("$$$$")[0])
            if m:
                keys.add(ik14(m))
    return keys


def is_metabolite(m, name: str, solvent: str = "") -> bool:  # noqa: ANN001
    heavy = m.GetNumHeavyAtoms()
    if heavy < 10:
        return True
    aa = Chem.MolFromSmarts("[NX3,NX4+][CX4][CX3](=O)[OX2H1,OX1-]")
    pep = Chem.MolFromSmarts("C(=O)N[CX4]C(=O)")
    if m.HasSubstructMatch(aa) and len(m.GetSubstructMatches(pep)) <= 2:
        return True  # free or N-acyl amino acids, di/tripeptides
    coh = len(m.GetSubstructMatches(Chem.MolFromSmarts("[CX4][OX2H1]")))
    ring_o = m.HasSubstructMatch(Chem.MolFromSmarts("[O;R][C;R]"))
    if coh >= 3 and (ring_o or heavy < 16):
        return True  # sugars, cyclitols, polyols
    if solvent == "D2O" and (heavy < 15 and re.search(r"acid|ate\b", name, re.I)
                             or not m.GetRingInfo().NumRings()):
        return True  # small aqueous organic acids are the metabolomics core
    if any(a.GetSymbol() == "P" for a in m.GetAtoms()):
        return True
    if m.GetRingInfo().NumRings() == 0 and len({a.GetSymbol() for a in m.GetAtoms()} - {"C"}) <= 1:
        return True
    return bool(re.search(r"\b(coenzyme|CoA|phosphate|nucleotide|-ose\b|glycero)", name, re.I))


# ------------------------------------------------------------------ candidates


def bmrb_candidates(dk: set[str]) -> list[dict]:
    L = lambda t: json.loads((CACHE / f"bmrb2_{t}.json").read_text())  # noqa: E731
    mc, ty = L("_Sample_component.Mol_common_name"), L("_Sample_component.Type")
    fs, ef, inchi = L("_NMR_spectrometer.Field_strength"), L("_Experiment_file.Name"), L(
        "_Chem_comp.InChI_code")
    names = json.loads((CACHE / "bmrb__Chem_comp.Name.json").read_text())
    out = []
    for k, files in ef.items():
        if not k.startswith("bmse") or int(k[4:]) >= 11000 or k in SPLIT:
            continue
        sol = {norm_solvent(n) for n, t in zip(mc.get(k, []), ty.get(k, []), strict=False)
               if (t or "").lower() == "solvent"} - {None}
        if len(sol) != 1:
            continue
        try:
            field = max(float(x) for x in fs.get(k, ["0"]) if x not in (".", "?"))
        except ValueError:
            field = 0
        if field < 299:
            continue
        m = Chem.MolFromInchi(inchi.get(k, [""])[0]) if inchi.get(k) else None
        if m is None:
            continue
        name = (names.get(k) or [""])[0]
        solv = next(iter(sol))
        if is_metabolite(m, name, solv) or ik14(m) in dk:
            continue
        out.append({"id": k, "source": "BMRB", "project": "BMRB", "name": name,
                    "url": f"https://bmrb.io/metabolomics/mol_summary/show_data.php?id={k}",
                    "smiles": Chem.MolToSmiles(m), "solvent_meta": solv, "field_meta": field,
                    "truth_kind": "assigned_atoms", "truth_ref": f"BMRB {k} assigned shifts"})
    return out


def nmrxiv_samples() -> list[dict]:
    out = []
    for f in sorted(glob.glob(str(CACHE / "samples_*.json"))):
        out += json.loads(Path(f).read_text())["data"]
    return [s for s in out if any("1d - 1H" in (e or "") for e in (s.get("experiment_types") or []))
            and s.get("molecules") and s.get("doi") and s["doi"].count(".") >= 3]


def nmrxiv_candidates(dk: set[str], nsdb: dict, bmrb_by_key: dict) -> list[dict]:
    si = {p: (CACHE / f).read_text() for p, (f, _) in SI_PROJECTS.items()}
    flav = T.flavonoid_table((CACHE / "si/P171.xml").read_text())
    flav_names = {re.sub(r"[^a-z0-9]", "", n.lower()): n for n, _ in flav}
    out = []
    for s in nmrxiv_samples():
        mols = [m for m in s["molecules"] if m.get("canonical_smiles")]
        if len(mols) != 1:
            continue  # mixtures and multi-component samples have no single reference
        m = Chem.MolFromSmiles(mols[0]["canonical_smiles"])
        if m is None or m.GetNumHeavyAtoms() < 6:
            continue
        key = ik14(m)
        if key in dk:
            continue
        sm0 = re.search(r"Solvent:\s*(\S+)", s.get("description") or "")
        if is_metabolite(m, s["name"], norm_solvent(sm0.group(1)) if sm0 else ""):
            continue  # same class exclusions as BMRB (sugars, amino acids, nucleotides, ...)
        proj = s["doi"].split(".")[2].upper()
        desc = s.get("description") or ""
        sm = re.search(r"Solvent:\s*(\S+)", desc)
        fm = re.search(r"Observed Frequency:\s*([\d.]+)", desc)
        base = {"id": f"nmrxiv_{s['identifier'].split(':')[1]}", "source": "nmrXiv",
                "project": proj, "name": s["name"], "url": s["public_url"],
                "archive": s.get("download_url"), "smiles": Chem.MolToSmiles(m),
                "solvent_meta": norm_solvent(sm.group(1)) if sm else None,
                "field_meta": float(fm.group(1)) if fm else None}
        kinds = []
        if proj in SI_PROJECTS:
            lab = re.match(r"(?:Compound\s+)?(S?\d{1,2}[a-z]?)\b", s["name"])
            if lab:
                kinds.append({"truth_kind": "si_line", "si_label": lab.group(1),
                              "truth_ref": f"SI of doi:{SI_PROJECTS[proj][1]}, compound {lab.group(1)}"})
        if proj == "P171":
            nm = re.sub(r"[^a-z0-9]", "", s["name"].split("_")[0].lower())
            if nm in flav_names:
                kinds.append({"truth_kind": "table", "table_name": flav_names[nm],
                              "truth_ref": "Planta Med doi:10.1055/a-2706-7473 Table 1"})
        if key in nsdb:
            kinds.append({"truth_kind": "assigned_atoms" if proj in NSDB_MIRRORS else
                          "assigned_same_cmpd", "nsdb_key": key,
                          "truth_ref": "nmrshiftdb2 " + ",".join(sorted({r["nsdb_id"] for r in nsdb[key]}))})
        if key in bmrb_by_key:
            kinds.append({"truth_kind": "assigned_same_cmpd", "bmrb_ids": bmrb_by_key[key],
                          "truth_ref": "BMRB " + ",".join(bmrb_by_key[key])})
        if kinds:
            out.append({**base, "truth_options": kinds})
    return out


def candidates() -> None:
    dk = dev_keys()
    print("dev/test InChIKeys excluded:", len(dk))
    nsdb = T.nmrshiftdb_index(CACHE / "nmrshiftdb/nmrshiftdb2withsignals.sd")
    inchi = json.loads((CACHE / "bmrb2__Chem_comp.InChI_code.json").read_text())
    bmrb_by_key: dict[str, list[str]] = collections.defaultdict(list)
    for k, v in inchi.items():
        if k.startswith("bmse") and int(k[4:]) < 11000 and v:
            m = Chem.MolFromInchi(v[0])
            if m:
                bmrb_by_key[ik14(m)].append(k)
    bm = bmrb_candidates(dk)
    nx = nmrxiv_candidates(dk, nsdb, bmrb_by_key)
    pool = bm + nx
    for c in pool:
        m = Chem.MolFromSmiles(c["smiles"])
        c["complexity"] = complexity(m)
        c["bin"] = complexity_bin(c["complexity"]["score"])
    POOL.write_text(json.dumps(pool, indent=1))
    print("BMRB", len(bm), collections.Counter(c["solvent_meta"] for c in bm))
    print("nmrXiv", len(nx), collections.Counter(o["truth_kind"] for c in nx for o in c["truth_options"]))


# ------------------------------------------------------------------ download

KEEP = ("fid", "acqus", "acqu", "pulseprogram")


def _bruker_1h_expnos(z: zipfile.ZipFile) -> list[tuple[str, dict]]:
    """Expno dirs inside an archive whose acqus is a 1D 1H acquisition with a fid."""
    names = set(z.namelist())
    out = []
    for n in names:
        if not n.endswith("/acqus"):
            continue
        d = n[:-5]
        if d + "fid" not in names:
            continue
        txt = z.read(n).decode("latin-1")
        g = lambda k: (re.search(rf"##\${k}=\s*(.*)", txt) or [None, ""])[1].strip()  # noqa: E731
        if g("NUC1") != "<1H>" or (d + "ser") in names:
            continue
        out.append((d, {"pulprog": g("PULPROG").strip("<>"), "td": int(g("TD") or 0),
                        "ns": int(g("NS") or 0), "sfo1": float(g("SFO1") or 0),
                        "solvent": g("SOLVENT").strip("<>")}))
    return out


def download_nmrxiv(c: dict) -> str:
    d = DATA / c["id"]
    if (d / "1H" / "fid").exists():
        return "cached"
    hf = HttpFile(c["archive"])
    z = zipfile.ZipFile(io.BufferedReader(hf, buffer_size=1 << 16))
    exps = [e for e in _bruker_1h_expnos(z) if not BAD_PULPROG.search(e[1]["pulprog"])
            and e[1]["td"] >= 16384]
    if not exps:
        return "no plain 1D 1H fid in archive"
    # plain zg/zg30 first, then the most scans
    exps.sort(key=lambda e: (bool(PRESAT.search(e[1]["pulprog"])),
                             not e[1]["pulprog"].startswith("zg"), -e[1]["ns"], e[0]))
    src, info = exps[0]
    (d / "1H").mkdir(parents=True, exist_ok=True)
    for f in KEEP:
        if src + f in z.namelist():
            (d / "1H" / f).write_bytes(z.read(src + f))
    if src + "pdata/1/procs" in z.namelist():
        (d / "pdata-1").mkdir(exist_ok=True)
        (d / "pdata-1" / "procs").write_bytes(z.read(src + "pdata/1/procs"))
    (d / "source.json").write_text(json.dumps({"archive": c["archive"], "member": src,
                                               "url": c["url"], **info}, indent=1))
    return f"ok {src} ({hf.nreq} range requests)"


def download_bmrb(c: dict) -> str:
    cid, d = c["id"], DATA / c["id"]
    if (d / "1H" / "fid").exists() and (d / f"{cid}.str").exists():
        return "cached"
    d.mkdir(parents=True, exist_ok=True)
    (d / f"{cid}.str").write_bytes(get(BMRB + f"{cid}/{cid}.str"))
    try:
        (d / f"{cid}.sdf").write_bytes(get(BMRB + f"{cid}/{cid}.sdf"))
    except Exception:  # noqa: BLE001, S110
        pass
    sets = re.findall(r'href="(set\d+)/"', get(BMRB + f"{cid}/nmr/").decode())
    found = []  # (presat?, base url, acqus text, pulprog)
    for s in sets:
        listing = get(BMRB + f"{cid}/nmr/{s}/").decode()
        subs = re.findall(r'href="([^"/?]+)/"', listing)
        for sub in subs:  # '1H' (old layout) or Bruker expno dirs '1', '2', ...
            base = BMRB + f"{cid}/nmr/{s}/{sub}/"
            try:
                idx = get(base).decode()
            except Exception:  # noqa: BLE001
                continue
            if '"fid"' not in idx or '"acqus"' not in idx:
                continue
            acq = get(base + "acqus").decode("latin-1")
            if "##$NUC1= <1H>" not in acq or not re.search(r"##\$PARMODE=\s*0", acq):
                continue
            pp = (re.search(r"##\$PULPROG=\s*<(.*?)>", acq) or [None, ""])[1]
            if BAD_PULPROG.search(pp):
                continue
            found.append((bool(PRESAT.search(pp)), base, acq, pp))
            if not found[-1][0]:
                break
        if found and not found[-1][0]:
            break
    if found:
        _, base, acq, pp = sorted(found, key=lambda f: f[0])[0]
        (d / "1H").mkdir(exist_ok=True)
        (d / "1H" / "acqus").write_text(acq, encoding="latin-1")
        for f in ("fid", "acqu", "pulseprogram"):
            try:
                (d / "1H" / f).write_bytes(get(base + f))
            except Exception:  # noqa: BLE001, S110
                pass
        (d / "source.json").write_text(json.dumps({"url": base, "pulprog": pp}, indent=1))
        return f"ok {base.split('/nmr/')[1]}"
    return "no plain 1D 1H fid"


def download() -> None:
    pool = json.loads(POOL.read_text())
    want = [c for c in pool if c["source"] == "nmrXiv"]
    # BMRB: every candidate that survived the non-metabolite filter, diversity-ordered (the
    # first 220 were fetched in a first pass while BMRB was capped at 100; the cap was lifted)
    bm = [c for c in pool if c["source"] == "BMRB"]
    want += preorder(bm, len(bm))
    log = {}
    lf = HERE / "cache" / "download_log.json"
    if lf.exists():
        log = json.loads(lf.read_text())
    todo = [c for c in want if not (DATA / c["id"] / "1H" / "fid").exists()
            and not (c["id"] in log and not log[c["id"]].startswith("ERR"))]

    def one(c: dict) -> str:
        try:
            return download_nmrxiv(c) if c["source"] == "nmrXiv" else download_bmrb(c)
        except Exception as e:  # noqa: BLE001
            shutil.rmtree(DATA / c["id"], ignore_errors=True)
            return f"ERR {type(e).__name__}: {e}"[:200]

    # small concurrency (4 workers, each strictly sequential) to stay polite to S3 and BMRB
    from concurrent.futures import ThreadPoolExecutor, as_completed
    with ThreadPoolExecutor(4) as ex:
        futs = {ex.submit(one, c): c for c in todo}
        for i, f in enumerate(as_completed(futs)):
            c = futs[f]
            log[c["id"]] = f.result()
            print(i, len(todo), c["id"], log[c["id"]], flush=True)
            lf.write_text(json.dumps(log, indent=1))


def preorder(cands: list[dict], n: int) -> list[dict]:
    """Diversity-first ordering (round-robin over Butina clusters, solvent-balanced)."""
    fps = [AllChem.GetMorganFingerprintAsBitVect(Chem.MolFromSmiles(c["smiles"]), 2, 2048)
           for c in cands]
    cl = butina(fps)
    by: dict[tuple[str, int], list[dict]] = collections.defaultdict(list)
    for c, k in zip(cands, cl, strict=True):
        by[(c["solvent_meta"], k)].append(c)
    out, rnd = [], 0
    while len(out) < n and any(by.values()):
        for key in sorted(by, key=lambda k: (MAIN.index(k[0]) if k[0] in MAIN else 9, k[1])):
            if by[key]:
                by[key].sort(key=lambda c: -c["complexity"]["score"])
                out.append(by[key].pop(0))
        rnd += 1
    return out[:n]


def butina(fps: list, cut: float = 0.6) -> list[int]:
    n = len(fps)
    dists = []
    for i in range(1, n):
        sims = DataStructs.BulkTanimotoSimilarity(fps[i], fps[:i])
        dists.extend(1 - x for x in sims)
    clusters = Butina.ClusterData(dists, n, cut, isDistData=True)
    lab = [0] * n
    for k, cl in enumerate(clusters):
        for i in cl:
            lab[i] = k
    return lab


# ------------------------------------------------------------------ QC


def quick_sn(d: Path) -> dict:
    import nmrglue as ng
    dic, fid = ng.bruker.read(str(d / "1H"))
    ac = dic["acqus"]
    data = ng.bruker.remove_digital_filter(dic, fid)
    data = ng.proc_base.em(data, 0.3 / ac["SW_h"])
    spec = np.abs(ng.proc_base.fft(ng.proc_base.zf_size(data, 65536)))[::-1]
    n = spec.size
    sw, o1 = ac["SW_h"] / ac["SFO1"], ac["O1"] / ac["SFO1"]
    ppm = o1 + sw / 2 - np.arange(n) * sw / n
    # noise: the quietest 0.5 ppm window among the spectral edges (outside -0.5..13 ppm if
    # the sweep reaches that far, else the first/last 5 %)
    cands = [spec[(ppm > a) & (ppm < a + 0.5)] for a in (13.0, 13.5, 14.0, -1.5, -1.0)]
    cands = [x for x in cands if x.size > 50]
    if not cands:
        k = n // 20
        cands = [spec[:k], spec[-k:]]
    noise = min(float(np.std(x - np.median(x))) for x in cands)
    sig = spec[(ppm > -0.3) & (ppm < 12.5)]
    base = float(np.median(sig))
    mx = (sig[1:-1] > sig[:-2]) & (sig[1:-1] >= sig[2:]) & (sig[1:-1] - base > 5 * noise)
    peaks = np.sort(sig[1:-1][mx] - base)[::-1]
    p20 = float(peaks[min(19, peaks.size - 1)]) if peaks.size else 0.0
    return {"sn": float((sig.max() - base) / noise) if noise else 0.0,
            "sn20": p20 / noise if noise else 0.0, "n_peaks_5sd": int(peaks.size),
            "sfo1": float(ac["SFO1"]), "td": int(ac["TD"]), "ns": int(ac["NS"]),
            "pulprog": str(ac.get("PULPROG", "")), "solvent_acq": str(ac.get("SOLVENT", "")),
            "sw_ppm": round(sw, 2), "bf1": float(ac.get("BF1", 0)),
            "vendor": "Bruker", "dtypa": int(ac.get("DTYPA", 0))}


def qc() -> None:
    pool = {c["id"]: c for c in json.loads(POOL.read_text())}
    res = json.loads(QC.read_text()) if QC.exists() else {}
    for cid in sorted(pool):
        d = DATA / cid
        if cid in res or not (d / "1H" / "fid").exists():
            continue
        try:
            try:
                res[cid] = quick_sn(d)
            except UnicodeDecodeError:
                # nmrglue reads JCAMP headers as UTF-8; some TopSpin headers are Latin-1
                # (umlauts in TITLE/OWNER). Transcode in place, and record that we did.
                for f in ("acqus", "acqu"):
                    if (d / "1H" / f).exists():
                        b = (d / "1H" / f).read_bytes()
                        (d / "1H" / f).write_text(b.decode("latin-1"), encoding="utf-8")
                (d / "1H" / "TRANSCODED_HEADER_LATIN1_TO_UTF8").write_text("")
                res[cid] = quick_sn(d)
        except Exception as e:  # noqa: BLE001
            res[cid] = {"error": f"{type(e).__name__}: {e}"[:200]}
        print(cid, res[cid].get("sn", res[cid].get("error")), flush=True)
    QC.write_text(json.dumps(res, indent=1))


# ------------------------------------------------------------------ truth


def _nh_cover(sigs: list[dict], comp: dict) -> float:
    non_exch = comp["n_H"] - comp["exch"]
    return sum(s["nH"] for s in sigs) / non_exch if non_exch else 0.0


def build_truth(c: dict, solvent: str, nsdb: dict, si_cache: dict, flav: dict) -> dict | None:
    """First usable truth among the candidate's options, in order of strength."""
    comp = c["complexity"]
    if c["source"] == "BMRB":
        star = (DATA / c["id"] / f"{c['id']}.str").read_text()
        sigs = T.bmrb_signals(star)
        return {"type": "assigned_atoms", "ref": c["truth_ref"], "solvent": solvent,
                "signals": sigs} if sigs else None
    order = {"assigned_atoms": 0, "si_line": 1, "table": 2, "assigned_same_cmpd": 3}
    for o in sorted(c["truth_options"], key=lambda o: order[o["truth_kind"]]):
        k = o["truth_kind"]
        if "nsdb_key" in o:
            recs = [r for r in nsdb.get(o["nsdb_key"], []) if norm_solvent(r["solvent"]) == solvent]
            recs.sort(key=lambda r: (not r["raw"], -len(r["pairs"])))
            if recs:
                r = recs[0]
                return {"type": k, "ref": f"nmrshiftdb2 {r['nsdb_id']} spectrum {r['spec']} "
                        f"({r['field']} MHz)", "solvent": solvent, "signals": T.nmrshiftdb_signals(r)}
        elif "bmrb_ids" in o:
            for b in o["bmrb_ids"]:
                sol = si_cache.setdefault(("bmrbsol", b), _bmrb_solvent(b))
                if sol == solvent:
                    star = si_cache.setdefault(("bmrb", b), get(BMRB + f"{b}/{b}.str").decode())
                    sigs = T.bmrb_signals(star)
                    if sigs:
                        return {"type": k, "ref": f"BMRB {b} assigned shifts", "solvent": solvent,
                                "signals": sigs}
        elif k == "si_line":
            lines = si_cache.setdefault(c["project"], si_lines(c["project"]))
            hits = [p for lab, p in lines if lab == o["si_label"]
                    and norm_solvent(p["solvent"]) == solvent]
            # the structure decides between isomer / two-solvent lines with the same label
            good = [p for p in hits if 0.85 <= _nh_cover(p["signals"], comp) <= 1.25]
            if len(good) == 1 or (len(good) > 1 and all(_same(good[0], g) for g in good[1:])):
                p = good[0]
                return {"type": "si_line", "ref": o["truth_ref"], "solvent": solvent,
                        "field_reported": p["field"], "signals": p["signals"]}
        elif k == "table":
            for (name, sol), sigs in flav.items():
                if name == o["table_name"] and norm_solvent(sol) == solvent and sigs:
                    return {"type": "table", "ref": o["truth_ref"], "solvent": solvent,
                            "signals": sigs}
    return None


def window(d: Path) -> tuple[float, float]:
    """Spectral window in ppm (uncalibrated: O1 +- SW/2)."""
    txt = (d / "1H" / "acqus").read_text(errors="replace")
    g = lambda k: float(re.search(rf"##\${k}=\s*([-\d.eE+]+)", txt).group(1))  # noqa: E731
    sw, o1 = g("SW_h") / g("SFO1"), g("O1") / g("SFO1")
    return o1 - sw / 2, o1 + sw / 2


def _same(a: dict, b: dict) -> bool:
    return [s["shift"] for s in a["signals"]] == [s["shift"] for s in b["signals"]]


def _bmrb_solvent(b: str) -> str | None:
    mc = json.loads((CACHE / "bmrb2__Sample_component.Mol_common_name.json").read_text())
    ty = json.loads((CACHE / "bmrb2__Sample_component.Type.json").read_text())
    s = {norm_solvent(n) for n, t in zip(mc.get(b, []), ty.get(b, []), strict=False)
         if (t or "").lower() == "solvent"} - {None}
    return s.pop() if len(s) == 1 else None


LAB = re.compile(r"(?<![\w.\-])(S?\d{1,2}[a-z]?)\s*\(\s*\d+(?:\.\d+)?\s*(?:mg|g|µmol|μmol|mmol)")


def si_lines(proj: str) -> list[tuple[str, dict]]:
    """(compound label, parsed line) for every 1H NMR line in the SI; the label is the last
    'label (12.3 mg' yield statement within 2500 characters before the line."""
    t = (CACHE / SI_PROJECTS[proj][0]).read_text()
    out = []
    for m in re.finditer(r"1\s?H[ -]?NMR\s*\(", t):
        labs = LAB.findall(t[max(0, m.start() - 2500):m.start()])
        p = T.parse_si_line(t[m.start():m.start() + 4000])
        if p and labs:
            out.append((labs[-1], p))
    return out


# ------------------------------------------------------------------ pick


def pick() -> None:
    pool = {c["id"]: c for c in json.loads(POOL.read_text())}
    qcr = json.loads(QC.read_text())
    keys = {o["nsdb_key"] for c in pool.values() for o in c.get("truth_options", []) if "nsdb_key" in o}
    sub = CACHE / "nsdb_subset.json"
    if not sub.exists():
        sub.write_text(json.dumps(T.nmrshiftdb_index(CACHE / "nmrshiftdb/nmrshiftdb2withsignals.sd", keys)))
    nsdb = json.loads(sub.read_text())
    flav = T.flavonoid_table((CACHE / "si/P171.xml").read_text())
    si_cache: dict = {}
    rejects: collections.Counter = collections.Counter()
    rej_ids: dict[str, str] = {}
    elig = []

    def reject(cid: str, why: str) -> None:
        rejects[why] += 1
        rej_ids[cid] = why

    for cid, c in pool.items():
        q = qcr.get(cid)
        if q is None:
            reject(cid, "not downloaded (no plain 1D 1H fid / not in BMRB over-sample)")
            continue
        if "error" in q:
            reject(cid, "nmrglue could not read")
            continue
        if q["sfo1"] < 299:
            reject(cid, "field < 300 MHz")
            continue
        if BAD_PULPROG.search(q["pulprog"]):
            reject(cid, "solvent-suppression pulse program")
            continue
        if q["sn20"] < 20:
            reject(cid, "weak: 20th-tallest peak S/N < 20")
            continue
        solvent = norm_solvent(q["solvent_acq"]) or c.get("solvent_meta")
        if c["source"] == "BMRB" and c.get("solvent_meta"):
            # BMRB's deposited sample solvent wins: older entries often leave acqus SOLVENT at the
            # D2O default (10 of the 40 dev spectra do; checked by eye on the residual peaks)
            solvent = c["solvent_meta"]
        if solvent is None:
            reject(cid, "solvent unknown")
            continue
        tr = build_truth(c, solvent, nsdb, si_cache, flav)
        if tr is None:
            reject(cid, "no truth in the acquisition solvent")
            continue
        cover = _nh_cover(tr["signals"], c["complexity"])
        tr["n_H_truth"] = round(sum(s["nH"] for s in tr["signals"]), 2)
        tr["n_H_structure"] = c["complexity"]["n_H"]
        tr["complete"] = cover >= 0.9
        if cover < 0.7 and tr["type"] != "table":
            reject(cid, "truth covers < 70 % of non-exchangeable H")
            continue
        lo, hi = window(DATA / cid)
        tsh = [x for sg in tr["signals"] for x in ([sg["shift"]] if sg["shift"] is not None
                                                    else sg["range"])]
        if tsh and (min(tsh) < lo + 0.1 or max(tsh) > hi - 0.1):
            reject(cid, "sweep width does not cover every reference shift")
            continue
        tr["sweep_ppm"] = [round(lo, 2), round(hi, 2)]
        if tr["type"] == "table" and cover < 0.7:
            reject(cid, "flavonoid table covers < 70 % (glycoside sugar H unassigned)")
            continue
        elig.append((c, q, solvent, tr))
    print("eligible", len(elig), dict(rejects))
    (HERE / "cache" / "eligible.json").write_text(json.dumps(
        [{"id": c["id"], "project": c["project"], "solvent": sol, "truth": tr["type"],
          "bin": c["bin"]} for c, q, sol, tr in elig], indent=1))

    fps = [AllChem.GetMorganFingerprintAsBitVect(Chem.MolFromSmiles(c["smiles"]), 2, 2048)
           for c, *_ in elig]
    cl = butina(fps)
    target_n = 400
    avail = collections.Counter(s for _, _, s, _ in elig)
    quota = {s: int(round(QUOTA[s] * target_n)) for s in MAIN}
    chosen: list[int] = []
    used_cl: collections.Counter = collections.Counter()
    used_proj: collections.Counter = collections.Counter()
    used_bin: collections.Counter = collections.Counter()
    used_sol: collections.Counter = collections.Counter()
    order = sorted(range(len(elig)), key=lambda i: (-elig[i][0]["complexity"]["score"], elig[i][0]["id"]))
    clcap, progress, stuck = 2, True, set()
    while len(chosen) < target_n:
        if not progress:
            if clcap >= 4:
                break
            clcap += 1  # every cluster visited at 2 per solvent: allow a third
            stuck = set()
        progress = False
        for s in sorted(MAIN, key=lambda s: used_sol[s] / max(quota[s], 1)):
            if used_sol[s] >= SOLVENT_MAX.get(s, 1.0) * target_n:
                continue
            # over quota: wait while a solvent under quota can still take one (not `stuck`)
            if used_sol[s] >= quota[s] and any(used_sol[x] < quota[x] and x not in stuck
                                                for x in MAIN):
                continue
            best, bkey = None, None
            n = max(len(chosen), 1)
            for i in order:
                if i in chosen:
                    continue
                c, q, sol, tr = elig[i]
                if sol != s:
                    continue
                proj = c["project"]
                if proj == "BMRB" and used_proj["BMRB"] >= BMRB_CAP:
                    continue
                if proj != "BMRB" and used_proj[proj] >= PROJECT_CAP.get(proj, 12):
                    continue
                if used_cl[(cl[i], s)] >= clcap:
                    continue
                b = c["bin"]
                deficit = BIN_TARGET[b] - used_bin[b] / n
                key = (used_cl[(cl[i], s)], -deficit, proj == "BMRB",
                       {"assigned_atoms": 0, "si_line": 1, "table": 2, "assigned_same_cmpd": 3}[tr["type"]],
                       -c["complexity"]["score"])
                if bkey is None or key < bkey:
                    best, bkey = i, key
            if best is None:
                stuck.add(s)
            if best is not None:
                c, q, sol, tr = elig[best]
                chosen.append(best)
                used_cl[(cl[best], s)] += 1
                used_proj[c["project"]] += 1
                used_bin[c["bin"]] += 1
                used_sol[s] += 1
                progress = True
    manifest = []
    for i in chosen:
        c, q, sol, tr = elig[i]
        d = DATA / c["id"]
        m = Chem.MolFromSmiles(c["smiles"])
        scaf = MurckoScaffold.MurckoScaffoldSmiles(mol=MurckoScaffold.MakeScaffoldGeneric(
            MurckoScaffold.GetScaffoldForMol(m))) if m.GetRingInfo().NumRings() else ""
        (d / "structure.smi").write_text(c["smiles"] + "\t" + c["id"] + "\n")
        (d / "structure.mol").write_text(Chem.MolToMolBlock(m))
        (d / "truth.json").write_text(json.dumps(tr, indent=1))
        manifest.append({"id": c["id"], "source": c["source"], "project": c["project"],
                         "name": c["name"], "url": c["url"], "smiles": c["smiles"],
                         "solvent": sol, "acqus_solvent": q["solvent_acq"],
                         "acqus_solvent_mismatch": norm_solvent(q["solvent_acq"]) != sol, "field_MHz": round(q["sfo1"], 2), "vendor": q["vendor"],
                         "pulprog": q["pulprog"], "presat": bool(PRESAT.search(q["pulprog"])), "ns": q["ns"], "td": q["td"],
                         "sweep_ppm": tr["sweep_ppm"], "narrow_sweep": tr["sweep_ppm"][1] - tr["sweep_ppm"][0] < 9,
                         "sn_quick": round(q["sn"]), "sn20_quick": round(q["sn20"]), "truth_type": tr["type"],
                         "truth_ref": tr["ref"], "truth_complete": tr["complete"],
                         "n_H_truth": tr["n_H_truth"], "n_H_structure": tr["n_H_structure"],
                         "complexity": c["complexity"], "complexity_bin": c["bin"],
                         "cluster": cl[i], "scaffold": scaf})
    manifest.sort(key=lambda r: (r["source"], r["id"]))
    (HERE / "manifest.json").write_text(json.dumps(manifest, indent=1))
    (HERE / "cache" / "rejects.json").write_text(json.dumps(rej_ids, indent=1))
    C = collections.Counter
    print("picked", len(manifest))
    for k in ("source", "solvent", "truth_type", "complexity_bin", "project"):
        print(k, dict(C(r[k] for r in manifest)))
    print("eligible by solvent", dict(avail))
    print("clusters", len({r["cluster"] for r in manifest}), "scaffolds", len({r["scaffold"] for r in manifest}))


if __name__ == "__main__":
    {"candidates": candidates, "download": download, "qc": qc, "pick": pick}[sys.argv[1]]()
