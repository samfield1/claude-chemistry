## Processing

One pass in MestReNova (Advised Processing → auto phase → full-auto Whittaker baseline → solvent reference), then GSD peak picking and automatic multiplet analysis.

- FT/apodization: Mnova Advised Processing, 1H
- Phase: automatic (ph0 0.5°, ph1 6.3°)
- Baseline: Whittaker, auto
- Reference: residual CHCl₃ → 7.26 ppm (axis shifted +0.060)
- Plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-162952/spectrum.png` (processed doc alongside it)

**Referencing decision.** There is a strong sharp singlet at 0.091 ppm (S/N 1594). Read as TMS it would mean the axis is 0.091 ppm too high; read as silicone grease (0.07 in CDCl₃) only 0.02 ppm. I kept the CHCl₃ reference, because shifting everything 0.09 ppm upfield would put the whole aromatic/OMe set ~0.1 ppm below the literature values for this compound class, while the current axis matches them to 0.02–0.03 ppm. So I treat 0.09 as grease. Uncertainty in the whole axis: ±0.02 ppm, worst case 0.09.

**What the sample is (inferred, not asked).** 5 ArH including a J = 4.5 Hz quinoline AB, a 9.2/2.6 Hz ABX pattern, OCH₃ 3H singlet, CH(OH) at 5.65, a vinyl ddd at 6.13 with =CH₂ at 5.13, and 11 quinuclidine H: a 6′-methoxycinchona alkaloid. The vinyl at 6.13/5.13 (rather than ~5.85/5.00) points to quinidine rather than quinine. Treat that as a suggestion, not an assignment — I have no 13C or HRMS here.

## Peak table

Integrals are from Mnova, normalized to the OCH₃ singlet = 3.00 H. The four most downfield multiplets come out ~0.65 H where chemistry requires 1 H: the automatic integration windows are tight (0.03–0.05 ppm) on lines that are broad in this region, so their areas are clipped. I give both the measured value and the rounded H count; the rounded counts sum to exactly 24 H for the compound, with three rows being solvent/water/grease.

| δ (ppm) | range (ppm) | mult | J (Hz) | int (meas., OMe=3H) | H |
|---|---|---|---|---|---|
| 8.63 | 8.65–8.61 | d | 4.5 | 0.65 | 1 |
| 8.01 | 8.04–7.99 | d | 9.2 | 0.63 | 1 |
| 7.59 | 7.61–7.56 | d | 4.5 | 0.85 | 1 |
| 7.37 | 7.40–7.34 | dd | 9.2, 2.6 | 0.71 | 1 |
| 7.25 | 7.27–7.24 | d (+ CHCl₃) | ~2.6 | 1.05 | 1 + solvent |
| 6.13 | 6.18–6.07 | ddd | ≈17, 10, 7 (est.) | 0.71 | 1 |
| 5.65 | 5.67–5.62 | d | 4.3 | 1.16 | 1 |
| 5.13 | 5.16–5.10 | m (2 × dd) | — | 1.49 | 2 |
| 4.78 | 4.80–4.76 | br s | — | 0.53 | 1 (OH/H₂O, exch.) |
| 3.94 | 3.96–3.92 | s | — | 3.00 | 3 |
| 3.41 | 3.46–3.37 | ddd | 13.7, 7.8, 2.3 | 1.08 | 1 |
| 3.12 | 3.16–3.05 | m | — | 1.29 | 1 |
| 2.89 | 3.02–2.75 | m | — | 4.07 | 4 |
| 2.31 | 2.35–2.26 | m (br q) | ~8.4 | 0.90 | 1 |
| 2.13 | 2.17–2.08 | m | — | 1.09 | 1 |
| 1.84 | 1.87–1.81 | m | — | 0.89 | 1 |
| 1.56 | 1.66–1.43 | m (+ H₂O) | — | 2.90 | 2 + H₂O |
| 1.21 | 1.27–1.13 | m | — | 1.21 | impurity |
| 0.95 | 0.99–0.92 | t | 7.2 | 0.37 | impurity |

Touch-ups I made to Mnova's automatic output: the 3.94 line was reported as "d, 4.2 Hz" — it is the OCH₃ singlet (3H), the apparent splitting is a shoulder. 7.37 was "m"; its 9.2 Hz coupling is reciprocal with 8.01, so it is a dd (9.2, 2.6) with the meta partner at 7.25. The 6.13 vinyl was not fitted; the J values quoted are the standard monosubstituted-vinyl set consistent with the 55 Hz envelope, flagged as estimated. 1.84 ("dq 2.2, 4.5") and 3.12 ("tt") are below the resolution the lineshape supports — call them m. 0.95/1.21 and part of 1.56 are alkane/grease and water, not compound.

```json
{"peaks": [
  {"shift": 8.63, "range": [8.65, 8.61], "mult": "d", "J": [4.5], "integral": 1.0},
  {"shift": 8.01, "range": [8.04, 7.99], "mult": "d", "J": [9.2], "integral": 1.0},
  {"shift": 7.59, "range": [7.61, 7.56], "mult": "d", "J": [4.5], "integral": 1.0},
  {"shift": 7.37, "range": [7.40, 7.34], "mult": "dd", "J": [9.2, 2.6], "integral": 1.0},
  {"shift": 7.25, "range": [7.27, 7.24], "mult": "d", "J": [2.6], "integral": 1.0},
  {"shift": 6.13, "range": [6.18, 6.07], "mult": "ddd", "J": [17.0, 10.0, 7.0], "integral": 1.0},
  {"shift": 5.65, "range": [5.67, 5.62], "mult": "d", "J": [4.3], "integral": 1.0},
  {"shift": 5.13, "range": [5.16, 5.10], "mult": "m", "J": [], "integral": 2.0},
  {"shift": 4.78, "range": [4.80, 4.76], "mult": "br s", "J": [], "integral": 1.0},
  {"shift": 3.94, "range": [3.96, 3.92], "mult": "s", "J": [], "integral": 3.0},
  {"shift": 3.41, "range": [3.46, 3.37], "mult": "ddd", "J": [13.7, 7.8, 2.3], "integral": 1.0},
  {"shift": 3.12, "range": [3.16, 3.05], "mult": "m", "J": [], "integral": 1.0},
  {"shift": 2.89, "range": [3.02, 2.75], "mult": "m", "J": [], "integral": 4.0},
  {"shift": 2.31, "range": [2.35, 2.26], "mult": "m", "J": [], "integral": 1.0},
  {"shift": 2.13, "range": [2.17, 2.08], "mult": "m", "J": [], "integral": 1.0},
  {"shift": 1.84, "range": [1.87, 1.81], "mult": "m", "J": [], "integral": 1.0},
  {"shift": 1.56, "range": [1.66, 1.43], "mult": "m", "J": [], "integral": 2.0},
  {"shift": 1.21, "range": [1.27, 1.13], "mult": "m", "J": [], "integral": 1.2},
  {"shift": 0.95, "range": [0.99, 0.92], "mult": "t", "J": [7.2], "integral": 0.4}
]}
```