"""Mechanical checks on the NMR benchmark transcription (forward.jsonl, inverse.jsonl).

Run from the repo root:  uv run python evals/nmr/data/verify.py

Covers forward.jsonl (test), dev.jsonl (prompt-tuning) and inverse.jsonl, and checks the three are disjoint.

Checks per record with data:
  * SMILES parses and is RDKit-canonical
  * RDKit formula == stored neutral formula == formula derived from the HRMS line minus adduct
  * HRMS calcd m/z matches RDKit monoisotopic ion mass (|d| <= 0.003)
  * CIP descriptors in the SI name match RDKit CIP labels of the SMILES
  * sum of 1H integrations == RDKit H count (only exchangeable NH/OH may be missing)
  * 13C line count and sum of nC annotations <= carbon count
  * raw_1h / raw_13c re-parse to the same number of entries and the same shifts as the
    structured lists (guards against silently dropped or altered peaks)
A failing check whose code is listed in the record's "known_issues" is reported as a documented
exception (see CURATION.md) instead of a failure. Exit status is 1 if anything else fails.
"""

import json
import re
import sys
from collections import Counter
from pathlib import Path

from rdkit import Chem
from rdkit.Chem import rdCIPLabeler
from rdkit.Chem.Descriptors import ExactMolWt
from rdkit.Chem.rdMolDescriptors import CalcMolFormula

HERE = Path(__file__).resolve().parent
ELECTRON = 0.000549
MASS = {'H': 1.0078250319, 'Na': 22.98976928, 'N': 14.0030740052, 'K': 38.9637069, 'C': 12.0}
ADDUCT = {'M+H': {'H': 1}, 'M+Na': {'Na': 1}, 'M+NH4': {'N': 1, 'H': 4}, 'M+K': {'K': 1}, 'M': {}}


def parse_formula(s):
    s = re.sub(r'(79|81)Br', 'Br', s)
    c = Counter()
    for el, n in re.findall(r'([A-Z][a-z]?)(\d*)', s):
        c[el] += int(n) if n else 1
    return c


def fstr(c):
    order = ['C', 'H'] + sorted(k for k in c if k not in ('C', 'H'))
    return ''.join(f'{e}{c[e] if c[e] != 1 else ""}' for e in order if c.get(e, 0))


def hrms_parts(hrms):
    m = re.search(r'\[M([+-][A-Za-z0-9]+)?\]\+?', hrms)
    add = 'M' + (m.group(1) or '')
    f = re.search(r'(?:for|calc’d for)\s*\[?(C\d+[A-Za-z0-9]+)\]?', hrms)
    calc = re.search(r'\]\+?·?:?\s*(\d+[.,]\d+)', hrms)
    return parse_formula(f.group(1)), add, float(calc.group(1).replace(',', '.'))


ENT = re.compile(r'(\.?\d+\.\d+)\s*(?:[–-]\s*(\d+\.\d+))?\s*\(((?:[^()]|\([^()]*\))*)\)')
C13 = re.compile(r'(-?\d+(?:\.\d+)?)\s*(\((?:[^()])*\))?')

fails, excused, notes = [], [], []


def check(rec, code, ok, msg):
    if ok:
        return
    line = f"{rec['id']} [{code}] {msg}"
    if code in rec.get('known_issues', []):
        excused.append(line)
    else:
        fails.append(line)


def verify(rec):
    rid = rec['id']
    mol = Chem.MolFromSmiles(rec['smiles']) if rec.get('smiles') else None
    check(rec, 'smiles', mol is not None, f"SMILES does not parse: {rec.get('smiles')}")
    if mol is None:
        return None
    check(rec, 'canonical', Chem.MolToSmiles(mol) == rec['smiles'], 'SMILES not RDKit-canonical')
    if not rec.get('source_found', True):
        notes.append(f'{rid}: no source data (structure from Figure 9 only); data checks skipped')
        return None

    rd = CalcMolFormula(mol)
    molH = Chem.AddHs(mol)
    nH = sum(1 for a in molH.GetAtoms() if a.GetSymbol() == 'H')
    nC = sum(1 for a in mol.GetAtoms() if a.GetSymbol() == 'C')
    exch = sum(a.GetTotalNumHs() for a in mol.GetAtoms() if a.GetSymbol() in ('N', 'O'))

    # formula
    check(rec, 'formula', rd == rec['formula'], f"RDKit {rd} != stored {rec['formula']}")
    ion, add, calc = hrms_parts(rec['hrms'])
    neutral = Counter(ion)
    for el, k in ADDUCT[add].items():
        neutral[el] -= k
    check(rec, 'hrms_formula', fstr(+neutral) == rd, f"HRMS-derived {fstr(+neutral)} ({add}) != RDKit {rd}")
    ionmass = ExactMolWt(mol) + sum(MASS[e] * k for e, k in ADDUCT[add].items())
    d = min(abs(ionmass - ELECTRON - calc), abs(ionmass - calc))
    check(rec, 'hrms_mass', d <= 0.003, f"calcd m/z {calc} vs RDKit {ionmass - ELECTRON:.4f} (d={d:.4f})")

    # CIP descriptors from the name
    m = re.search(r'\(((?:\d+[RS],?)+)\)', rec['name'] or '')
    if m:
        want = sorted(x[-1] for x in m.group(1).split(','))
        rdCIPLabeler.AssignCIPLabels(mol)
        got = sorted(a.GetProp('_CIPCode') for a in mol.GetAtoms() if a.HasProp('_CIPCode'))
        check(rec, 'cip', want == got, f'name descriptors {want} vs RDKit {got}')
    else:
        check(rec, 'stereo', '@' not in rec['smiles'], 'SMILES has stereo but SI name has none')

    # 1H integration
    tot = sum(e['nH'] for e in rec['h1'])
    for e in rec['h1']:
        if 'nH_reported' in e:
            notes.append(f"{rid}: '{e['raw']}' stored as nH={e['nH']} (SI says {e['nH_reported']})")
        check(rec, 'h1_entry', (e['shift'] is None) != (e['range'] is None), f"bad entry {e['raw']}")
    if tot != nH:
        missing = nH - tot
        ok = 0 < missing <= exch
        msg = f'1H integration {tot} vs RDKit H {nH} (exchangeable {exch})'
        (notes.append(f'{rid}: {msg}; missing exchangeable H allowed') if ok
         else check(rec, 'h1_total', False, msg))

    # 13C
    n_lines = len(rec['c13'])
    n_c = sum(e.get('nC', 1) for e in rec['c13'])
    check(rec, 'c13_count', n_lines <= nC and n_c <= nC, f'13C lines {n_lines} (sum nC {n_c}) vs {nC} carbons')
    if n_c != nC:
        notes.append(f'{rid}: 13C accounts for {n_c}/{nC} carbons ({n_lines} lines)')

    # re-parse raw strings
    body = re.sub(r'^1H NMR \([^)]*\):?\s*δ:?\s*', '', rec['raw_1h'])
    ents = list(ENT.finditer(body))
    check(rec, 'raw_1h', len(ents) == len(rec['h1']), f'raw_1h has {len(ents)} entries, h1 has {len(rec["h1"])}')
    for m_, e in zip(ents, rec['h1']):
        a = float(m_.group(1).lstrip('.'))
        exp = [min(a, float(m_.group(2))), max(a, float(m_.group(2)))] if m_.group(2) else None
        check(rec, 'raw_1h', (e['range'] == exp) if exp else (e['shift'] == a), f'shift mismatch at {e["raw"]}')
    body = re.sub(r'^13C NMR \([^)]*\):?\s*δ:?\s*', '', rec['raw_13c']).rstrip('.')
    vals = [float(m_.group(1)) for m_ in C13.finditer(body)]
    check(rec, 'raw_13c', vals == [e['shift'] for e in rec['c13']], 'c13 shifts differ from raw_13c')
    return tot, n_lines


def load(name):
    return [json.loads(line) for line in (HERE / name).read_text().splitlines() if line.strip()]


fwd, inv, dev = load('forward.jsonl'), load('inverse.jsonl'), load('dev.jsonl')
assert [r['id'] for r in fwd] == [f'F{i:02d}' for i in range(1, 21)]
assert [r['id'] for r in inv] == [f'Q{i}' for i in range(1, 16)]
assert [r['id'] for r in dev] == [f'D{i:02d}' for i in range(1, 13)]

H = C = 0
per_class = Counter()
print(f"{'id':4} {'class':5} {'label':6} {'1H':>4} {'13C':>4}  formula")
for r in fwd:
    h, c = verify(r)
    H += h
    C += c
    per_class[r['class']] += 1
    print(f"{r['id']:4} {r['class']:5} {r['si_label']:6} {h:4d} {c:4d}  {r['formula']}")
print(f'forward totals: 1H = {H} (paper 401), 13C lines = {C} (paper 225); per class {dict(per_class)}')

dH = dC = 0
for r in dev:
    h, c = verify(r)
    dH += h
    dC += c
    print(f"{r['id']:4} {r['class']:5} {r['si_label']:8} {h:4d} {c:4d}  {r['formula']}")
print(f'dev totals: 1H = {dH}, 13C lines = {dC}; per class {dict(Counter(r["class"] for r in dev))}')

# disjointness: by structure (stereo-blind InChIKey skeleton) and by (class, SI label)
def skel(smi):
    return Chem.MolToInchiKey(Chem.MolFromSmiles(smi)).split('-')[0]
sets = {'forward': fwd, 'dev': dev, 'inverse': inv}
for a, b in (('forward', 'dev'), ('forward', 'inverse'), ('dev', 'inverse')):
    ka = {(r['class'], r['si_label']) for r in sets[a] if r.get('si_label')}
    kb = {(r['class'], r['si_label']) for r in sets[b] if r.get('si_label')}
    sa = {skel(r['smiles']) for r in sets[a]}
    sb = {skel(r['smiles']) for r in sets[b]}
    if ka & kb or sa & sb:
        msg = f'{a}/{b} overlap: labels {sorted(ka & kb)} skeletons {sorted(sa & sb)}'
        if a == 'dev' and b == 'inverse' and not (ka & kb):
            notes.append(msg + ' (stereoisomers/same constitution only)')
        else:
            fails.append(msg)

for r in inv:
    verify(r)
    check(r, 'condition', r['condition'] in ('spectra_only', 'with_sm'), 'bad condition')
    check(r, 'success', re.fullmatch(r'[0-3]/3', r['success_opus47']) is not None, 'bad success string')
    for s in r['sm_smiles']:
        check(r, 'sm_smiles', Chem.MolFromSmiles(s) is not None, f'SM SMILES does not parse: {s}')
    if r['condition'] == 'with_sm' and r.get('source_found', True):
        check(r, 'sm_smiles', len(r['sm_smiles']) > 0, 'with_sm record has no starting material')
    if not r.get('source_found', True):
        excused.append(f"{r['id']} [no_source] structure only; not in the four local preprints")

print('\nnotes:')
for n in notes:
    print('  ' + n)
print('\ndocumented exceptions (see CURATION.md):')
for e in excused:
    print('  ' + e)
print('\nfailures:')
for f in fails:
    print('  ' + f)
print(f'\n{"PASS" if not fails else "FAIL"}: {len(fwd)} forward, {len(dev)} dev, {len(inv)} inverse, '
      f'{len(fails)} failures, {len(excused)} documented exceptions')
sys.exit(1 if fails else 0)
