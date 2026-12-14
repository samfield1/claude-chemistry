## Processing

One pass in MestReNova: Advised Processing (FT with the acquisition's window/zero-fill), automatic phase (ph0 1.2, ph1 1.8), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis. 500 MHz, D2O.

Referencing: the sharp singlet originally at 0.140 ppm is DSS (confirmed by its CH2 lines at 2.91 and 0.63), so the axis was set on DSS = 0.000 rather than on the temperature-dependent HDO line. The residual HDO then falls at 4.65 ppm, which sits on top of one compound multiplet (see note below).

![spectrum](/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-204240/spectrum.png)

Peak table (DSS lines at 0.00, 2.91, 1.76, 0.63 removed as internal standard):

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 8.31 | 8.33–8.29 | s | – | 1 (0.78 raw) |
| 8.20 | 8.22–8.18 | s | – | 1 (0.44 raw) |
| 6.47 | 6.51–6.44 | t | 6.8 | 1 |
| 4.65 | 4.68–4.62 | m | – | 1 (overlaps residual HDO) |
| 4.17 | 4.20–4.14 | dt | 4.4, 3.4 | 1 |
| 3.80 | 3.86–3.73 | m | – | 2 |
| 2.84 | 2.88–2.79 | ddd | 13.9, 7.1, 6.2 | 1 |
| 2.59 | 2.63–2.55 | ddd | 13.9, 6.4, 3.8 | 1 |

Notes, separating measurement from inference:

- Integrals are scaled so the 3.80 multiplet = 2H; raw relative areas were 1.83 / 1.03 / 2.02 / 1.61 / 1.96 / 4.70 / 2.38 / 2.34. The two aromatic singlets come out low (0.78 and 0.44 H) and unequal. That is a relaxation artifact, not stoichiometry: purine H2/H8 have T1 of several seconds in D2O and are partially saturated at a short recycle delay. Do not quantify from these two lines.
- The 2.84 and 2.59 protons are a diastereotopic CH2; Mnova fitted their geminal coupling as 13.7 and 14.1 Hz. Those must be the same number, so I report 13.9 Hz for both.
- The 4.65 multiplet coincides with residual HDO on the DSS-referenced axis, so its area (0.69 H raw) is unreliable; I assign it 1H on structural grounds.
- Verified by lookup, not asserted from memory: the pattern (two 1H purine singlets at 8.31/8.20, an anomeric pseudo-triplet at 6.47 with J ≈ 6.8, a diastereotopic CH2 at 2.84/2.59 with 13.9 Hz geminal, CH2O at 3.80) matches 2'-deoxyadenosine, 9 non-exchangeable H, which is consistent with the BMRB entry number in the path. Exchangeable NH2/OH are absent in D2O, as expected. I did not independently confirm the sample identity from the acquisition metadata.

```json
{"peaks": [{"shift": 8.31, "range": [8.33, 8.29], "mult": "s", "J": [], "integral": 1.0}, {"shift": 8.20, "range": [8.22, 8.18], "mult": "s", "J": [], "integral": 1.0}, {"shift": 6.47, "range": [6.51, 6.44], "mult": "t", "J": [6.8], "integral": 1.0}, {"shift": 4.65, "range": [4.68, 4.62], "mult": "m", "J": [], "integral": 1.0}, {"shift": 4.17, "range": [4.20, 4.14], "mult": "dt", "J": [4.4, 3.4], "integral": 1.0}, {"shift": 3.80, "range": [3.86, 3.73], "mult": "m", "J": [], "integral": 2.0}, {"shift": 2.84, "range": [2.88, 2.79], "mult": "ddd", "J": [13.9, 7.1, 6.2], "integral": 1.0}, {"shift": 2.59, "range": [2.63, 2.55], "mult": "ddd", "J": [13.9, 6.4, 3.8], "integral": 1.0}]}
```