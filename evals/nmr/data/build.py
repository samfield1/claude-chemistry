"""Build forward.jsonl / inverse.jsonl from extracted SI text. Run with the repo venv (rdkit)."""
import json, re, sys
from rdkit import Chem
from rdkit.Chem import rdCIPLabeler
from rdkit.Chem.EnumerateStereoisomers import EnumerateStereoisomers

SP = '/tmp/claude-1000/s/365111177115/scratchpad/txt/'
OUT = '/home/smansfield/claude-chemistry/evals/nmr/data/'
TXT = {k: open(SP + f).read() for k, f in
       {'P1': 'pp1.txt', 'P2': 'si2_1.txt', 'P3': 'si3_3.txt', 'P4': 'si4_1.txt'}.items()}
DOI = {'P1': '10.26434/chemrxiv.15002316/v1', 'P2': '10.26434/chemrxiv.15002423/v1',
       'P3': '10.26434/chemrxiv-2025-59lfh', 'P4': '10.26434/chemrxiv.15002274/v1'}


def clean(s):
    # drop page-break furniture, join lines
    s = re.sub(r'=====PAGE \d+=====', ' ', s)
    s = re.sub(r'Straightforward and Modular Maleimide Synthesis from Ynamides\s*S\d+', ' ', s)
    out = ''
    for line in s.split('\n'):
        line = line.strip()
        if not line:
            continue
        if out.endswith('-') and re.search(r'\d-$', out):
            out += line
        else:
            out += (' ' if out else '') + line
    out = out.replace('1 3CNMR', '13C NMR')
    return re.sub(r'\s+', ' ', out).strip()


def block(cls, header):
    t = TXT[cls]
    i = t.index(header)
    m = re.compile(r'found:?\s*\d+[.,]\d+').search(t, i)
    j = m.end()
    if re.match(r';\s*m/z calcd', t[j:]):
        j = re.compile(r'found:?\s*\d+[.,]\d+').search(t, j).end()
    return t[i:j]


def split_sections(b):
    c = clean(b)
    m1 = re.search(r'1H NMR \((\d+) MHz, ([^)]+)\):?\s*', c)
    m13 = re.search(r'13C NMR \((\d+) MHz, ([^)]+)\):?\s*', c)
    end1 = m13.start()
    raw1 = c[m1.start():end1]
    last = list(ENT.finditer(raw1))[-1]
    raw1 = raw1[:last.end()] + ('.' if raw1[last.end():last.end() + 1] == '.' else '')
    # 13C runs until IR / LCMS / HRMS / 19F
    rest = c[m13.start():]
    e = re.search(r'(;?\s*IR \(|\s*IR \(Neat|\.?\s*LCMS|;?\s*19F NMR|\s*HRMS|;?\s*ESIHRMS)', rest)
    raw13 = rest[:e.start()].strip().rstrip(';').strip()
    n = re.search(r'\.\s+(Note|[A-Z][a-z])', raw13)
    if n:
        raw13 = raw13[:n.start() + 1]
    h = re.search(r'(ESI)?HRMS.*?found:?\s*[\d.]+(\s*found)?', c)
    hr = h.group(0)
    # P2 Br compounds have two HRMS calcd lines; keep the full sentence
    h2 = re.search(r'(ESI)?HRMS.*?found [\d.]+; m/z calcd.*?found [\d.]+', c)
    if h2:
        hr = h2.group(0)
    sol = m1.group(2).replace('DMSO-D6', 'DMSO-d6').strip()
    return dict(freq_1h=int(m1.group(1)), freq_13c=int(m13.group(1)), solvent=sol,
                raw_1h=raw1, raw_13c=raw13, hrms=hr.strip())


ENT = re.compile(r'(\.?\d+\.\d+)\s*(?:[–-]\s*(\d+\.\d+))?\s*\(((?:[^()]|\([^()]*\))*)\)')


def parse_1h(raw):
    body = re.sub(r'^1H NMR \([^)]*\):?\s*δ:?\s*', '', raw)
    out = []
    for m in ENT.finditer(body):
        a = float(m.group(1).lstrip('.')) if m.group(1).startswith('.') else float(m.group(1))
        inner = m.group(3)
        nh = re.findall(r'(\d+)\s*H\b', inner)
        if len(nh) != 1:
            raise ValueError(f'nH parse: {m.group(0)}')
        jm = re.search(r'J\s*=\s*([\d.,\s]+?)\s*Hz', inner)
        J = [float(x) for x in jm.group(1).replace(' ', '').split(',') if x] if jm else []
        mult = inner.split(',')[0].strip()
        e = dict(shift=None, range=None, mult=mult, J=J, nH=int(nh[0]), raw=m.group(0).strip())
        if m.group(2):
            b = float(m.group(2)); e['range'] = [min(a, b), max(a, b)]
        else:
            e['shift'] = a
        out.append(e)
    return out


C13 = re.compile(r'(-?\d+(?:\.\d+)?)\s*(\((?:[^()])*\))?')


def parse_13c(raw):
    body = re.sub(r'^13C NMR \([^)]*\):?\s*δ:?\s*', '', raw).rstrip('.').strip()
    out = []
    for m in C13.finditer(body):
        e = dict(shift=float(m.group(1)), raw=m.group(0).strip().rstrip(',').strip())
        if m.group(2):
            n = re.search(r'(\d+)C\b', m.group(2))
            if n:
                e['nC'] = int(n.group(1))
            if re.search(r'\b[dtq], J', m.group(2)):
                e['note'] = m.group(2)
        out.append(e)
    return out


def stereo_smiles(smi, want):
    """want: function(mol)->bool on CIP labels. Returns canonical SMILES of the unique match."""
    hits = []
    for iso in EnumerateStereoisomers(Chem.MolFromSmiles(smi)):
        rdCIPLabeler.AssignCIPLabels(iso)
        if want(iso):
            hits.append(Chem.MolToSmiles(iso))
    assert len(set(hits)) == 1, (smi, hits)
    return hits[0]


def spiro_labels(spiro_want, sub_want):
    def f(m):
        ri = m.GetRingInfo()
        lab = {a.GetIdx(): a.GetProp('_CIPCode') for a in m.GetAtoms() if a.HasProp('_CIPCode')}
        spiro = [i for i in lab if ri.NumAtomRings(i) == 2]
        sub = [i for i in lab if ri.NumAtomRings(i) == 1]
        return len(spiro) == 1 and len(sub) == 1 and lab[spiro[0]] == spiro_want and lab[sub[0]] == sub_want
    return f


def can(s):
    return Chem.MolToSmiles(Chem.MolFromSmiles(s))


# (id, class, si_label, header text in source, name, smiles, extra)
FWD = [
    ('F01', 'P1', '5a', '3-Chloro-6,7-dihydro-5H-pyrrolo[2,3-c]pyridazine (5a). Brown',
     can('Clc1cc2c(nn1)NCC2'), {}),
    ('F02', 'P1', '5b', '3-Chloro-6-methyl-6,7-dihydro-5H-pyrrolo[2,3-c]pyridazine (5b)',
     can('CC1Cc2cc(Cl)nnc2N1'), {'known_issues': ['c13_count'], 'notes': [
         'SI 1H line reads "δ .7.42"; transcribed as 7.42.',
         'SI 13C lists 8 lines (51.8 and 51.7 both given) for a 7-carbon compound; kept verbatim.']}),
    ('F03', 'P1', '5c', 'Methyl 3-chloro-6,7-dihydro-5H-pyrrolo[2,3-c]pyridazine-6-carboxylate (5c)',
     can('COC(=O)C1Cc2cc(Cl)nnc2N1'), {}),
    ('F04', 'P1', '5d', '3-Chloro-5,6,7,8-tetrahydropyrido[2,3-c]pyridazine (5d). Brown',
     can('Clc1cc2c(nn1)NCCC2'), {}),
    ('F05', 'P1', '5e', '3-Chloro-6,7,8,9-tetrahydro-5H-pyridazino[3,4-b]azepine (5e)',
     can('Clc1cc2c(nn1)NCCCC2'), {}),
    ('F06', 'P2', 'S1', '[N-tert-Butoxycarbonyl,N-(3-ethoxy-3-oxopropyl)]-4-bromophenylethynylamine S1',
     can('CCOC(=O)CCN(C#Cc1ccc(Br)cc1)C(=O)OC(C)(C)C'), {}),
    ('F07', 'P2', '15c', '[N-tert-Butoxycarbonyl,N-(3-ethoxy-3-oxopropyl)]-4-methylpent-1-yn-1-ylamine 15c',
     can('CCOC(=O)CCN(C#CCC(C)C)C(=O)OC(C)(C)C'), {}),
    ('F08', 'P2', '8aBoc', 'N-(tert-Butoxycarbonyl)-2-(p-tolyl)-3-phenylmaleimide 8aBoc. Prepared',
     can('Cc1ccc(cc1)C1=C(c2ccccc2)C(=O)N(C(=O)OC(C)(C)C)C1=O'), {}),
    ('F09', 'P2', '8bBoc', 'N-(tert-Butoxycarbonyl)-2,3-diphenylmaleimide 8bBoc. Prepared',
     can('O=C1C(c2ccccc2)=C(c2ccccc2)C(=O)N1C(=O)OC(C)(C)C'), {'known_issues': ['hrms_formula'], 'notes': [
         'SI HRMS formula "C21H23N2O3 [M+NH4]+" is a typo: the calcd m/z 367.1652 corresponds to C21H23N2O4 '
         '(C21H19NO4 + NH4). Neutral formula recorded as C21H19NO4.']}),
    ('F10', 'P2', '8gBoc', 'N-(tert-Butoxycarbonyl)-2-(p-fluorophenyl)-3-phenylmaleimide 8gBoc. Prepared',
     can('Fc1ccc(cc1)C1=C(c2ccccc2)C(=O)N(C(=O)OC(C)(C)C)C1=O'), {}),
    ('F11', 'P3', '8a', '(1R,5S)-1-(2-oxo-2-phenylethyl)spiro[4.5]decan-6-one (8a)',
     stereo_smiles('O=C1CCCCC12CCCC2CC(=O)c1ccccc1', spiro_labels('S', 'R')), {}),
    ('F12', 'P3', '8b', '(1R,5S)-1-(2-oxopropyl)spiro[4.5]decan-6-one (8b)',
     stereo_smiles('O=C1CCCCC12CCCC2CC(C)=O', spiro_labels('S', 'R')), {}),
    ('F13', 'P3', '8c', '(5R,6R)-6-(2-oxo-2-phenylethyl)spiro[4.4]nonan-1-one (8c)',
     stereo_smiles('O=C1CCCC12CCCC2CC(=O)c1ccccc1', spiro_labels('R', 'R')), {}),
    ('F14', 'P3', '8d', '(5R,6R)-6-(2-oxopropyl)spiro[4.4]nonan-1-one (8d)',
     stereo_smiles('O=C1CCCC12CCCC2CC(C)=O', spiro_labels('R', 'R')), {}),
    ('F15', 'P3', '8e', '(1R,5S)-1-(2-oxo-2-phenylethyl)spiro[4.6]undecan-6-one (8e)',
     stereo_smiles('O=C1CCCCCC12CCCC2CC(=O)c1ccccc1', spiro_labels('S', 'R')), {}),
    ('F16', 'P4', '2b', 'N-Benzyl-N-methyl-1-(triethylsilyl)methanesulfonamide (2b). Prepared',
     can('CC[Si](CC)(CC)CS(=O)(=O)N(C)Cc1ccccc1'), {'fix_nH': {'2.47 (s, 3H)': 2}, 'notes': [
         'SI reports 2.47 (s, 3H) for the SiCH2SO2 singlet; it is a 2H signal (cf. 2c 2.50 (s, 2H), 2d 2.30 (s, 2H)) '
         'and 3H would give 28 H for a C15H27 compound. nH stored as 2, nH_reported 3.']}),
    ('F17', 'P4', '2c', 'N-Benzyl-N-methyl-1-(triisopropylsilyl)methanesulfonamide (2c). Prepared',
     can('CC(C)[Si](C(C)C)(C(C)C)CS(=O)(=O)N(C)Cc1ccccc1'), {}),
    ('F18', 'P4', '2d', 'N-Benzyl-1-(benzyldimethylsilyl)-N-methylmethanesulfonamide (2d). Prepared',
     can('C[Si](C)(Cc1ccccc1)CS(=O)(=O)N(C)Cc1ccccc1'), {}),
    ('F19', 'P4', '3a', 'N-Benzyl-N-methyl-1,1-bis(trimethylsilyl)methanesulfonamide (3a). Prepared',
     can('C[Si](C)(C)C([Si](C)(C)C)S(=O)(=O)N(C)Cc1ccccc1'), {}),
    ('F20', 'P4', '3b', 'N-Benzyl-N-methyl-1,1-bis(triethylsilyl)methanesulfonamide (3b). Prepared',
     can('CC[Si](CC)(CC)C([Si](CC)(CC)CC)S(=O)(=O)N(C)Cc1ccccc1'), {}),
]

TETRAZINE = can('ClC1=NN=C(Cl)N=N1')
INV = [
    # id, class, label, header, smiles, success, condition, sm, extra
    ('Q6', 'P1', '5f', '3-Chloro-5,6,7,8,9,10-hexahydropyridazino[3,4-b]azocine (5f)',
     can('Clc1cc2c(nn1)NCCCCC2'), 3, 'with_sm', [TETRAZINE, can('C#CCCCCCN')],
     {'sm_note': 'SI: 3,6-dichloro-1,2,4,5-tetrazine (1) + hept-6-yn-1-amine, used as its hydrochloride (free base given).'}),
    ('Q7', 'P1', '5g', '3-Chloro-5,7,8,10,11,12-hexahydropyridazino[3,4-h][1,4,7]dioxazecine (5g)',
     can('Clc1cc2c(nn1)NCCOCCOC2'), 2, 'with_sm', [TETRAZINE, can('C#CCOCCOCCN')],
     {'sm_note': 'SI: tetrazine 1 + 2-[2-(prop-2-yn-1-yloxy)ethoxy]ethan-1-amine (hydrochloride; free base given). '
                 'Amine structure inferred from the product ring and Scheme 3 / Fig. 1 of the preprint; the SI does not name it.'}),
    ('Q10', 'P2', '8hBoc', 'N-(tert-Butoxycarbonyl)-2-(p-bromophenyl)-3-phenylmaleimide 8hBoc. Prepared',
     can('Brc1ccc(cc1)C1=C(c2ccccc2)C(=O)N(C(=O)OC(C)(C)C)C1=O'), 3, 'spectra_only', [], {}),
    ('Q11', 'P3', '8f', '(1R,5S)-1-(2-oxopropyl)spiro[4.6]undecan-6-one (8f)',
     stereo_smiles('O=C1CCCCCC12CCCC2CC(C)=O', spiro_labels('S', 'R')), 2, 'with_sm',
     [can('CC(C)=CCOC(=O)C1(CCC/C=C/C(C)=O)CCCCCC1=O')],
     {'sm_note': 'SI: from 7f, 3-methylbut-2-en-1-yl (E)-2-oxo-1-(6-oxohept-4-en-1-yl)cycloheptane-1-carboxylate.'}),
    ('Q12', 'P3', '8g', '(1R,5R)-7-benzoyl-1-(2-oxo-2-phenylethyl)-7-azaspiro[4.5]decan-6-one (8g)',
     stereo_smiles('O=C1N(C(=O)c3ccccc3)CCCC12CCCC2CC(=O)c1ccccc1', spiro_labels('R', 'R')), 3, 'with_sm',
     [can('CC(C)=CCOC(=O)C1(CCC/C=C/C(=O)c2ccccc2)CCCN(C(=O)c2ccccc2)C1=O')],
     {'sm_note': 'SI: from 7g, 3-methylbut-2-en-1-yl (E)-1-benzoyl-2-oxo-3-(6-oxo-6-phenylhex-4-en-1-yl)piperidine-3-carboxylate.'}),
    ('Q13', 'P4', '3d', 'N-Benzyl-1,1-bis(benzyldimethylsilyl)-N-methylmethanesulfonamide (3d). Prepared',
     can('C[Si](C)(Cc1ccccc1)C([Si](C)(C)Cc1ccccc1)S(=O)(=O)N(C)Cc1ccccc1'), 2, 'with_sm',
     [can('CN(Cc1ccccc1)S(C)(=O)=O')],
     {'sm_note': 'SI: from N-benzyl-N-methylmethanesulfonamide; silyl source BnMe2Si-NTf2 made in situ from '
                 'benzyldimethylsilane (SMILES C[SiH](C)Cc1ccccc1) + HNTf2. Whether the paper supplied the silane is unknown.'}),
    ('Q14', 'P4', '4', 'N-Benzyl-N-methyl-1-(triethylsilyl)ethane-1-sulfonamide (4). Prepared',
     can('CC([Si](CC)(CC)CC)S(=O)(=O)N(C)Cc1ccccc1'), 3, 'spectra_only', [], {}),
    ('Q15', 'P4', '5', 'N-Benzyl-N-methyl-1-phenyl-1-(triethylsilyl)methanesulfonamide (5). Prepared',
     can('CC[Si](CC)(CC)C(c1ccccc1)S(=O)(=O)N(C)Cc1ccccc1'), 3, 'with_sm',
     [can('CN(Cc1ccccc1)S(=O)(=O)Cc1ccccc1')],
     {'sm_note': 'SI: from N-benzyl-N-methyl-1-phenylmethanesulfonamide; silyl source Et3SiNTf2 (from triethylsilane + HNTf2).'}),
]
# Inverse targets not present in any of the four local preprints (structure from Figure 9 only)
MISSING = [
    ('Q1', can('Clc1ccnc(Nc2ccccc2)n1'), 3, 'spectra_only'),
    ('Q2', can('COc1ccccc1Nc1nccc(Cl)n1'), 3, 'spectra_only'),
    ('Q3', can('CC(C)c1ccccc1Nc1nccc(Cl)n1'), 3, 'spectra_only'),
    ('Q4', can('COc1ccc(Nc2nccc(Cl)n2)cc1'), 3, 'spectra_only'),
    ('Q5', can('Fc1ccc(Nc2nccc(Cl)n2)cc1'), 3, 'spectra_only'),
    ('Q8', can('CC1(C)OCCCN1C(=O)c1ccccc1I'), 3, 'with_sm'),
    ('Q9', can('O=C1OCCN1C(=O)c1ccccc1I'), 3, 'spectra_only'),
]

NEUTRAL_FORMULA_OVERRIDE = {'8bBoc': 'C21H19NO4', '7': 'C14H24O3SSi', '8': 'C14H24O2SSi'}


def name_of(header):
    # verbatim compound name = header text before the label
    return re.sub(r'\s*(\(\w+\)|\b(S1|15c|8[a-z]Boc|8aTs|8aAlk))\.?\s*(Prepared|Brown|Orange|$).*$', '', header).strip()


def make(cid, cls, lab, header, smi, extra):
    b = block(cls, header)
    s = split_sections(b)
    rec = dict(id=cid, **{'class': cls}, doi=DOI[cls], si_label=lab, name=name_of(header), smiles=smi)
    rec.update(solvent=s['solvent'], freq_1h=s['freq_1h'], freq_13c=s['freq_13c'])
    rec['hrms'] = s['hrms']
    h1 = parse_1h(s['raw_1h'])
    for e in h1:
        for k, v in extra.get('fix_nH', {}).items():
            if e['raw'] == k:
                e['nH_reported'] = e['nH']; e['nH'] = v
    rec['h1'] = h1
    rec['c13'] = parse_13c(s['raw_13c'])
    rec['raw_1h'] = s['raw_1h']
    rec['raw_13c'] = s['raw_13c']
    for k in ('known_issues', 'notes'):
        if k in extra:
            rec[k] = extra[k]
    return rec


from verify_formula import neutral_formula  # shared parser (copied into data/verify.py too)

fw = []
for cid, cls, lab, header, smi, extra in FWD:
    r = make(cid, cls, lab, header, smi, extra)
    r['formula'] = NEUTRAL_FORMULA_OVERRIDE.get(lab) or neutral_formula(r['hrms'])
    keys = ['id', 'class', 'doi', 'si_label', 'name', 'smiles', 'solvent', 'freq_1h', 'freq_13c', 'formula', 'hrms',
            'h1', 'c13', 'raw_1h', 'raw_13c']
    fw.append({k: r[k] for k in keys} | {k: r[k] for k in r if k not in keys})
inv = []
for cid, cls, lab, header, smi, succ, cond, sm, extra in INV:
    r = make(cid, cls, lab, header, smi, extra)
    r['formula'] = neutral_formula(r['hrms'])
    r.update(condition=cond, sm_smiles=sm, success_opus47=f'{succ}/3', source_found=True)
    if 'sm_note' in extra:
        r['sm_note'] = extra['sm_note']
    inv.append(r)
for cid, smi, succ, cond in MISSING:
    inv.append(dict(id=cid, **{'class': None}, doi=None, si_label=None, name=None, smiles=smi, solvent=None,
                    freq_1h=None, freq_13c=None, formula=None, hrms=None, h1=[], c13=[], raw_1h=None, raw_13c=None,
                    condition=cond, sm_smiles=[], success_opus47=f'{succ}/3', source_found=False,
                    notes=['Target not found in any of the four cited preprints/SIs available locally; SMILES transcribed '
                           'from Figure 9 drawing only. No NMR/HRMS data. Starting material unknown.' if cond == 'with_sm' else
                           'Target not found in any of the four cited preprints/SIs available locally; SMILES transcribed '
                           'from Figure 9 drawing only. No NMR/HRMS data.']))
order = {f'Q{i}': i for i in range(1, 16)}
inv.sort(key=lambda r: order[r['id']])
with open(OUT + 'forward.jsonl', 'w') as f:
    for r in fw:
        f.write(json.dumps(r, ensure_ascii=False) + '\n')
with open(OUT + 'inverse.jsonl', 'w') as f:
    for r in inv:
        f.write(json.dumps(r, ensure_ascii=False) + '\n')
print('wrote', len(fw), len(inv))

d1 = stereo_smiles('O=C1c3ccccc3CCC12CCCC2CC(=O)c1ccccc1', spiro_labels('R', 'R'))
_m = Chem.MolFromSmiles(d1)
for a in _m.GetAtoms():
    if a.GetChiralTag() != Chem.ChiralType.CHI_UNSPECIFIED and _m.GetRingInfo().NumAtomRings(a.GetIdx()) == 1:
        a.InvertChirality()
d2 = Chem.MolToSmiles(_m)
assert d2 != d1
DEV = [
    ('D01', 'P1', '5h', '3-Chloro-6-(trifluoromethyl)-6,7-dihydro-5H-pyrrolo[2,3-c]pyridazine (5h)',
     can('FC(F)(F)C1Cc2cc(Cl)nnc2N1'), {}),
    ('D02', 'P1', '5i', "3'-Chloro-6',7'-dihydrospiro[cyclopropane-1,5'-pyrrolo[2,3-c]pyridazine] (5i)",
     can('Clc1cc2c(nn1)NCC21CC1'), {}),
    ('D03', 'P1', '5j', '3-Chloro-5,7,8,9-tetrahydropyridazino[3,4-e][1,4]oxazepine (5j)',
     can('Clc1cc2c(nn1)NCCOC2'), {}),
    ('D04', 'P2', '8sBoc', 'N-(tert-Butoxycarbonyl)-2-(cyclopropylethynyl)-3-phenylmaleimide 8sBoc. Prepared',
     can('CC(C)(C)OC(=O)N1C(=O)C(C#CC2CC2)=C(c2ccccc2)C1=O'), {}),
    ('D05', 'P2', '8aTs', 'N-Tosyl-2-(p-tolyl)-3-phenylmaleimide 8aTs. To',
     can('Cc1ccc(cc1)C1=C(c2ccccc2)C(=O)N(S(=O)(=O)c2ccc(C)cc2)C1=O'), {}),
    ('D06', 'P2', '8aAlk', 'Ethyl 3-[2-phenyl-3-(p-tolyl)maleimidyl]propanoate 8aAlk. To',
     can('CCOC(=O)CCN1C(=O)C(c2ccccc2)=C(c2ccc(C)cc2)C1=O'), {}),
    ('D07', 'P3', '8h (d1)', '8h (d1):  \n', d1, {'name': "(1R,2R)-2-(2-oxo-2-phenylethyl)-3',4'-dihydro-1'H-spiro[cyclopentane-1,2'-naphthalen]-1'-one (8h, d1)"}),
    ('D08', 'P3', '8h (d2)', '8h (d2):  \n', d2, {'name': "2-(2-oxo-2-phenylethyl)-3',4'-dihydro-1'H-spiro[cyclopentane-1,2'-naphthalen]-1'-one (8h, d2; minor diastereomer of d1)",
     'known_issues': ['stereo'], 'notes': ['SI: relative configuration of d2 assigned by comparison to d1, absolute configuration not determined. '
     'SMILES is the C2 epimer of d1 with the spiro centre kept as in d1; the absolute sense is arbitrary.']}),
    ('D09', 'P3', '8i (d1)', '8i (d1):   \n', stereo_smiles('O=C(Oc1ccccc1)CC1CCCC12CCCCC2=O', spiro_labels('S', 'R')),
     {'name': 'phenyl 2-((1R,5S)-6-oxospiro[4.5]decan-1-yl)acetate (8i, d1)'}),
    ('D10', 'P4', '7', 'P-Tolyl (triethylsilyl)methanesulfonate (7). Prepared',
     can('Cc1ccc(OS(=O)(=O)C[Si](CC)(CC)CC)cc1'), {'known_issues': ['hrms_formula', 'hrms_mass'], 'notes': [
     'SI HRMS "[M+H]+ for [C14H23O3SSi]: 299.11317" does not fit the named structure (C14H24O3SSi, [M+H]+ 301.129). '
     '299.1137 = M - H (hydride loss), so the ion label/formula is wrong in the SI; NMR integrations fit the structure. Formula stored from the structure.']}),
    ('D11', 'P4', '8', 'Triethyl(1-(phenylsulfonyl)ethyl)silane (8). Prepared',
     can('CC(S(=O)(=O)c1ccccc1)[Si](CC)(CC)CC'), {'known_issues': ['hrms_formula', 'hrms_mass'], 'notes': [
     'SI HRMS "[M+H]+ for [C12H19O2SSi]: 255.08695" does not fit the named structure (C14H24O2SSi); 255.0875 = [M - Et]+, '
     'so the ion label is wrong in the SI. NMR integrations fit the structure. Formula stored from the structure.',
     'SI 13C header is broken across lines ("1 / 3CNMR"); normalised to "13C NMR" in raw_13c.']}),
    ('D12', 'P4', '9', '2,5-Bis(triethylsilyl)tetrahydrothiophene 1,1-dioxide (9). Prepared',
     can('CC[Si](CC)(CC)C1CCC(S1(=O)=O)[Si](CC)(CC)CC'), {'notes': [
     'SI does not state cis/trans; a single set of signals is reported. SMILES has no stereo.']}),
]
dv = []
for cid, cls, lab, header, smi, extra in DEV:
    r = make(cid, cls, lab, header, smi, extra)
    if 'name' in extra:
        r['name'] = extra['name']
    r['formula'] = NEUTRAL_FORMULA_OVERRIDE.get(lab) or neutral_formula(r['hrms'])
    keys = ['id', 'class', 'doi', 'si_label', 'name', 'smiles', 'solvent', 'freq_1h', 'freq_13c', 'formula', 'hrms',
            'h1', 'c13', 'raw_1h', 'raw_13c']
    dv.append({k: r[k] for k in keys} | {k: r[k] for k in r if k not in keys})
with open(OUT + 'dev.jsonl', 'w') as f:
    for r in dv:
        f.write(json.dumps(r, ensure_ascii=False) + '\n')
print('wrote dev', len(dv))
