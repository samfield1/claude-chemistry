## Spectrum

Processed in MestReNova: Advised Processing (FT with window + zero-fill), automatic phase (ph0 −1.3, ph1 +0.1), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis.

Plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-195701/spectrum.png`
Mnova document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-195701/processed.mnova`

Two things about the axis and the solvent, since they change the numbers:

- There is a sharp singlet (S/N ≈ 1090) that Mnova's solvent referencing left at 0.045 ppm. It is TMS, so I shifted the axis by −0.045 ppm. All shifts below are on the TMS scale.
- The header says D2O, but the HDO line at 4.79 is absent and the pattern (olefinic 7.0–5.8, gem-dimethyl 1.03) is not a water-soluble metabolite. The data are consistent with CDCl3 (residual CHCl3 was classified as solvent, not compound). Treat "D2O" in the header as wrong; I could not confirm CDCl3 from fine structure, only from the chemical shifts.

The 10 compound multiplets integrate to 27 H and match all-*trans*-retinoic acid (C20H28O2, 28 H, COOH too broad/exchanged to see). I scaled the integrals to that assignment; if you have a different structure in mind, the relative values are unchanged.

## Peak table

| δ (ppm) | Range (ppm) | Mult. | J (Hz) | Integral | Assignment (retinoic acid numbering) |
|---|---|---|---|---|---|
| 7.05 | 7.09–7.00 | dd | 15.1, 11.5 | 1H | H11 |
| 6.31 | 6.35–6.25 | two overlapping d | 15.6, 15.1 | 2H | H12 + H7 |
| 6.15 | 6.20–6.10 | m (overlapping d) | ~16, ~11.5 | 2H | H8 + H10 |
| 5.80 | 5.82–5.77 | s (br) | – | 1H | H14 |
| 2.37 | 2.39–2.31 | s (br, allylic fine coupling ~1) | – | 3H | C13–CH3 |
| 2.02 | 2.06–1.94 | m (s + t superimposed) | ~6 (CH2) | 5H | C9–CH3 (3H) + C4–H2 (2H) |
| 1.72 | 1.74–1.67 | s (br, allylic fine coupling ~1) | – | 3H | C5–CH3 |
| 1.62 | 1.66–1.57 | m (quint) | ~6 | 2H | C3–H2 |
| 1.47 | 1.51–1.43 | m (t) | ~6 | 2H | C2–H2 |
| 1.03 | 1.06–0.96 | s | – | 6H | C1(CH3)2 |

Changes I made to Mnova's automatic output: the 2.37 and 1.72 lines were listed as doublets on a 1.0–1.1 Hz long-range allylic coupling — those are broad singlets; the 6.31 "dd, 9.2/15.6" is two coincident trans doublets (2H), not one proton; and 0.00 ppm TMS plus the CHCl3 residual are excluded from the compound list. Not observed: the carboxylic acid OH.

```json
{"peaks": [
  {"shift": 7.05, "range": [7.09, 7.00], "mult": "dd", "J": [15.1, 11.5], "integral": 1.0},
  {"shift": 6.31, "range": [6.35, 6.25], "mult": "d+d", "J": [15.6, 15.1], "integral": 2.0},
  {"shift": 6.15, "range": [6.20, 6.10], "mult": "m", "J": [], "integral": 2.0},
  {"shift": 5.80, "range": [5.82, 5.77], "mult": "s", "J": [], "integral": 1.0},
  {"shift": 2.37, "range": [2.39, 2.31], "mult": "s", "J": [], "integral": 3.0},
  {"shift": 2.02, "range": [2.06, 1.94], "mult": "m", "J": [], "integral": 5.0},
  {"shift": 1.72, "range": [1.74, 1.67], "mult": "s", "J": [], "integral": 3.0},
  {"shift": 1.62, "range": [1.66, 1.57], "mult": "m", "J": [6.0], "integral": 2.0},
  {"shift": 1.47, "range": [1.51, 1.43], "mult": "m", "J": [6.0], "integral": 2.0},
  {"shift": 1.03, "range": [1.06, 0.96], "mult": "s", "J": [], "integral": 6.0}
]}
```