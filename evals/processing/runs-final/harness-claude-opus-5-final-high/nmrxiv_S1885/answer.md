## Processing

One pass in MestReNova was enough: Advised Processing (FT + window), automatic phase (ph0 −2.5, ph1 +0.5), full-auto Whittaker baseline, then referencing.

Checks came back clean and self-consistent, so I made no corrective call:
- TMS present at −0.001 ppm (S/N 22000) — the axis is sitting on it.
- DMSO-d6 confirmed from the CHD₂ quintet at 2.500 (J = 1.9 Hz), i.e. the header solvent agrees with the fine structure.

600 MHz, DMSO-d6.

Spectrum (plot): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-213400/spectrum.png`
Processed document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-213400/processed.mnova`

## Peak table

Mnova's integrals were relative; one-proton lines all landed at 4.5 units, so I normalised by 4.52 and rounded. The compound integrals then sum to 14.0 H.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 9.16 | 9.17–9.14 | s (OH) | – | 1.0 |
| 8.92 | 8.95–8.90 | s (OH) | – | 1.0 |
| 8.85 | 8.86–8.83 | s (OH) | – | 1.0 |
| 8.80 | 8.82–8.77 | s (OH) | – | 1.0 |
| 6.70 | 6.73–6.66 | m (two overlapping d, ~8.1 and ~2.0) | – | 2.0 |
| 6.59 | 6.61–6.56 | dd | 8.2, 2.1 | 1.0 |
| 5.88 | 5.90–5.87 | d | 2.2 | 1.0 |
| 5.68 | 5.70–5.66 | d | 2.3 | 1.0 |
| 4.85 | 4.87–4.83 | d (OH) | 5.2 | 1.0 |
| 4.47 | 4.49–4.45 | d | 7.4 | 1.0 |
| 3.81 | 3.84–3.77 | ddd ("tt" by Mnova) | 7.9, 7.4, 5.2 | 1.0 |
| 2.65 | 2.69–2.62 | dd | 16.0, 5.3 | 1.0 |
| 2.35 | 2.38–2.31 | dd | 16.0, 8.1 | 1.0 |

Removed from the compound list, with reasons:
- 2.500 (int 55) — DMSO-d6 residual quintet.
- 3.33 (int 1.7) — HDO/water in DMSO-d6.
- 1.24 (int 0.19) — aliphatic grease/impurity, sub-stoichiometric.
- −0.001 (int 3.4) — TMS.
- The 8.944, 2.612 and 2.384 fragments Mnova listed separately (int 0.18–0.23) are shoulders/edges of the 8.92 singlet and the two dd's; I merged them into those multiplets rather than keeping them as peaks.

Changes I made to the automated labels: Mnova called the four phenol resonances and the 6.70 envelope by shape only; the 3.81 signal is a ddd (5.2 to H-4, 7.4 to the adjacent CH, 7.9 to H-4'), not a true tt, and I wrote the two 16.0 Hz geminal couplings first in the dd's.

## Inferred (not verified by me against a supplied structure)

The pattern reads as a flavan-3-ol, most likely catechin: a meta-coupled A-ring pair (5.88/5.68, J ≈ 2.2), a 1,2,4-trisubstituted catechol B-ring (6.70 ×2 + 6.59 dd, J = 8.2, 2.1), H-2 as a d (7.4), H-3 as a ddd at 3.81 carrying an exchangeable OH doublet at 4.85 (J = 5.2, reciprocal with H-3), and a diastereotopic H-4 pair at 2.65/2.35 with J_gem = 16.0. That is 14 H, consistent with C15H14O6. You gave no structure, so treat this as a reading of the spectrum, not an assignment — send me the SMILES if you want it confirmed and the integrals scaled against the formula.

```json
{"peaks": [{"shift": 9.16, "range": [9.17, 9.14], "mult": "s", "J": [], "integral": 1.0}, {"shift": 8.92, "range": [8.95, 8.90], "mult": "s", "J": [], "integral": 1.0}, {"shift": 8.85, "range": [8.86, 8.83], "mult": "s", "J": [], "integral": 1.0}, {"shift": 8.80, "range": [8.82, 8.77], "mult": "s", "J": [], "integral": 1.0}, {"shift": 6.70, "range": [6.73, 6.66], "mult": "m", "J": [], "integral": 2.0}, {"shift": 6.59, "range": [6.61, 6.56], "mult": "dd", "J": [8.2, 2.1], "integral": 1.0}, {"shift": 5.88, "range": [5.90, 5.87], "mult": "d", "J": [2.2], "integral": 1.0}, {"shift": 5.68, "range": [5.70, 5.66], "mult": "d", "J": [2.3], "integral": 1.0}, {"shift": 4.85, "range": [4.87, 4.83], "mult": "d", "J": [5.2], "integral": 1.0}, {"shift": 4.47, "range": [4.49, 4.45], "mult": "d", "J": [7.4], "integral": 1.0}, {"shift": 3.81, "range": [3.84, 3.77], "mult": "ddd", "J": [7.9, 7.4, 5.2], "integral": 1.0}, {"shift": 2.65, "range": [2.69, 2.62], "mult": "dd", "J": [16.0, 5.3], "integral": 1.0}, {"shift": 2.35, "range": [2.38, 2.31], "mult": "dd", "J": [16.0, 8.1], "integral": 1.0}]}
```