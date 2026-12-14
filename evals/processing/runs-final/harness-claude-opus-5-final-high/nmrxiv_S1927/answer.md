## Processing

One pass in MestReNova was enough: Advised Processing → auto phase (ph0 0.7, ph1 0.5) → full-auto Whittaker baseline → solvent reference, then GSD peak picking and automatic multiplet analysis.

**Checks, both clean:**
- TMS singlet present at 0.000 ppm (S/N 38442); axis set on it (−0.004 ppm shift from the CD3OD reference).
- Solvent confirmed independently as CD3OD from the CHD2 quintet at 3.306 (J = 1.7 Hz) — header and spectrum agree.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-213433/spectrum.png`
Processed document: `.../1H-mnova-213433/processed.mnova`

Three of Mnova's ten "compound" multiplets are solvent/standard and I moved them out: 4.86 (HDO, 15.9 rel.), 3.31 (CD3OD residual), 0.00 (TMS). The remaining seven integrate to 7.68 relative units; scaling to 8H gives whole numbers within 3%, so I rounded to integers.

## Peak table

1H NMR (600 MHz, CD3OD)

| δ (ppm) | Range (ppm) | Mult. | J (Hz) | Integral |
|---|---|---|---|---|
| 6.40 | 6.42–6.37 | s | – | 2H |
| 5.92 | 5.93–5.89 | d | 2.3 | 1H |
| 5.86 | 5.87–5.83 | d | 2.3 | 1H |
| 4.52 | 4.54–4.50 | d | 7.1 | 1H |
| 3.96 | 3.99–3.93 | ddd (app. td) | 8.0, 7.6, 5.3 | 1H |
| 2.81 | 2.84–2.77 | dd | 16.2, 5.3 | 1H |
| 2.50 | 2.53–2.46 | dd | 16.1, 7.8 | 1H |

Edits to the automated output, for the record:
- 6.40: Mnova fitted J = 0.5 Hz, which is below resolution — report as a 2H singlet.
- 3.96: listed as "td 5.3, 7.6". It is the X of an ABX plus one more coupling (7.1 from the 4.52 d, 7.8 and 5.3 from the two 2.5/2.8 protons), i.e. a ddd that looks like a td.
- J reciprocity holds: 7.1 ↔ 7.6, 5.3 ↔ 5.3, 7.8 ↔ 7.8, geminal 16.1/16.2.

Structural read (inference, not verified against a standard): the pattern — 2H aromatic singlet at 6.40, meta-coupled pair at 5.92/5.86 (J = 2.3), CH at 4.52 (d, 7.1), CH at 3.96, diastereotopic CH2 at 2.81/2.50 with Jgem 16 — is a flavan-3-ol with a pyrogallol B-ring, and the 7.1 Hz H2/H3 coupling means 2,3-*trans*, i.e. gallocatechin rather than epigallocatechin (epi series shows H2 as a narrow singlet near 4.8). If you want that confirmed I can predict both diastereomers' shifts or run a DP5 comparison.

```json
{"peaks": [{"shift": 6.40, "range": [6.37, 6.42], "mult": "s", "J": [], "integral": 2.0}, {"shift": 5.92, "range": [5.89, 5.93], "mult": "d", "J": [2.3], "integral": 1.0}, {"shift": 5.86, "range": [5.83, 5.87], "mult": "d", "J": [2.3], "integral": 1.0}, {"shift": 4.52, "range": [4.50, 4.54], "mult": "d", "J": [7.1], "integral": 1.0}, {"shift": 3.96, "range": [3.93, 3.99], "mult": "ddd", "J": [8.0, 7.6, 5.3], "integral": 1.0}, {"shift": 2.81, "range": [2.77, 2.84], "mult": "dd", "J": [16.2, 5.3], "integral": 1.0}, {"shift": 2.50, "range": [2.46, 2.53], "mult": "dd", "J": [16.1, 7.8], "integral": 1.0}]}
```