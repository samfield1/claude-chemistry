## Processing

One pass in MestReNova: Advised Processing (group delay, apodization, zero-fill, FT), automatic phase (ph0 0.7, ph1 0.2), full-auto Whittaker baseline, then referencing. 500 MHz, D₂O.

**Referencing — one correction made.** Mnova first referenced on the HDO line (4.631 → 4.790). The sample contains DSS (sharp 9H singlet at ~0 ppm, S/N 417, with its CH₂ lines at 2.91/1.75/0.63 confirming DSS rather than grease). HDO drifts with temperature and pH, so I re-referenced the DSS singlet to 0.000, which shifted the whole axis by −0.063 ppm. All numbers below are on the DSS scale.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-170155/spectrum.png` (processed document in the same folder).

## What the spectrum is

Inferred, not given: the pattern is gibberellic acid (GA₃). The constitutional InChIKey of the structure I drew from the data, `IXORZMNAPKEEDV-UHFFFAOYSA-N`, C₁₉H₂₂O₆, matches GA₃'s connectivity layer. Diagnostic: the cis ring-A alkene pair 6.47/5.93 (J = 9.3), the allylic carbinol H-3 at 4.16 (d, 3.7), the isolated H-5/H-6 AB pair at 3.09/2.57 (J = 10.6, mutual), the exocyclic =CH₂ at 5.16/5.02, and the C-18 methyl singlet at 1.22. GA₃ has 19 non-exchangeable H (3 OH/COOH exchange in D₂O); the compound integrals sum to 19.6, consistent.

## Peak table

Integrals scaled to the C-18 methyl singlet = 3H.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 6.47 | 6.50–6.44 | dd | 9.3, 1.0 | 1 |
| 5.93 | 5.96–5.89 | dd | 9.3, 3.7 | 1 |
| 5.16 | 5.18–5.13 | br s (app t, 2.5) | 2.5 | 1 |
| 5.02 | 5.08–5.00 | br s (d, 2.2) | 2.2 | 1 |
| 4.16 | 4.19–4.14 | dd | 3.7, 1.0 | 1 |
| 3.09 | 3.12–3.07 | d | 10.6 | 1 |
| 2.57 | 2.60–2.54 | d | 10.6 | 1 |
| 2.28 | 2.33–2.23 | m | — | 2 |
| 2.08 | 2.12–2.04 | dd | 9.7, 7.3 | 1 |
| 1.98 | 2.04–1.89 | m | — | 2 |
| 1.78 | 1.87–1.67 | m | — | 4.6 (see note) |
| 1.22 | 1.25–1.20 | s | — | 3 |

Changes I made to Mnova's automatic output:
- **Removed from the compound list:** 4.73 (s, 0.21) = residual HDO; the DSS standard at 0.00 (9H), 2.91, 1.75, 0.63; and 1.14 (0.24), a minor impurity/multiplet tail that Mnova itself flagged as unanalyzed.
- **1.78 (m) reads high.** The DSS CH₂ at 1.75 falls inside this window, so the 4.6H is the compound (~3–4H) plus standard. This is the one integral I would not quote in an SI without an expansion or a DSS-free spectrum.
- **2.28** was labelled "t, J = 2.7" for 2H; it is two overlapping one-proton signals, so "m" is the honest label.
- **5.16 / 5.02** are the exocyclic methylene; the "t, 2.5" and "d, 2.2" are geminal/allylic fine structure, better written br s.
- **J reciprocity enforced:** 9.3 shared by 6.47/5.93; 3.7 shared by 5.93/4.16; 1.0 shared by 6.47/4.16 (long-range H-1/H-3); 10.6 shared by 3.09/2.57.

```json
{"peaks": [
  {"shift": 6.47, "range": [6.50, 6.44], "mult": "dd", "J": [9.3, 1.0], "integral": 1.0},
  {"shift": 5.93, "range": [5.96, 5.89], "mult": "dd", "J": [9.3, 3.7], "integral": 1.0},
  {"shift": 5.16, "range": [5.18, 5.13], "mult": "br s", "J": [2.5], "integral": 1.0},
  {"shift": 5.02, "range": [5.08, 5.00], "mult": "br s", "J": [2.2], "integral": 1.0},
  {"shift": 4.16, "range": [4.19, 4.14], "mult": "dd", "J": [3.7, 1.0], "integral": 1.0},
  {"shift": 3.09, "range": [3.12, 3.07], "mult": "d", "J": [10.6], "integral": 1.0},
  {"shift": 2.57, "range": [2.60, 2.54], "mult": "d", "J": [10.6], "integral": 1.0},
  {"shift": 2.28, "range": [2.33, 2.23], "mult": "m", "J": [], "integral": 2.0},
  {"shift": 2.08, "range": [2.12, 2.04], "mult": "dd", "J": [9.7, 7.3], "integral": 1.0},
  {"shift": 1.98, "range": [2.04, 1.89], "mult": "m", "J": [], "integral": 2.0},
  {"shift": 1.78, "range": [1.87, 1.67], "mult": "m", "J": [], "integral": 4.6},
  {"shift": 1.22, "range": [1.25, 1.20], "mult": "s", "J": [], "integral": 3.0}
]}
```