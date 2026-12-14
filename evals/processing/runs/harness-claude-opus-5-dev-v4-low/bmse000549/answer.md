Processed (one pass, no correction needed): FT via Advised Processing, autophase (ph0 −0.9, ph1 0.1), full-auto Whittaker baseline, referenced to 0.000 ppm. 500 MHz, header solvent D2O.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-170253/spectrum.png` (document `processed.mnova`).

One caveat I verified from the checks: the D2O residual HDO line at 4.79 is absent, so the header solvent is not confirmed by the data. Integrals are therefore relative (no structure given to scale to an H count), and the aromatic/aliphatic ratio suggests more than one component.

| δ (ppm) | range | mult | J (Hz) | integral (rel.) |
|---|---|---|---|---|
| 7.97 | 7.99–7.95 | s | – | 0.5 |
| 7.12 | 7.15–7.09 | dd | 8.5, 1.1 | 0.9 |
| 6.62 | 6.65–6.59 | dd | 8.4, 2.7 | 0.7 |
| 6.56 | 6.58–6.54 | t | 1.8 | 0.7 |
| 2.83 | 2.90–2.76 | m | – | 3.4 |
| 2.41 | 2.50–2.33 | m | – | 2.0 |
| 2.22 | 2.26–2.18 | t | 10.6 | 0.9 |
| 2.05 | 2.14–1.97 | m | – | 10.4 |
| 1.84 | 1.88–1.80 | m | – | 0.9 |
| 1.60 | 1.73–1.49 | m | – | 2.9 |
| 1.42 | 1.48–1.35 | m | – | 2.7 |
| 0.91 | 0.93–0.89 | s | – | 2.8 |

Notes on the automated table that I changed or flag:
- Mnova's two fragments at 1.49 (0.23) and 1.31 (0.07) are shoulders of the 1.60 and 1.42 envelopes; I merged them rather than listing them as multiplets.
- The 2.05 region (10.4) is almost certainly dominated by an acetate/acetone-type singlet or residual solvent on top of compound CH2; treat its integral as unusable.
- The 7.97 singlet with no coupling partner is consistent with a formate/formyl or exchangeable-adjacent CH impurity.
- 2.22 "t, 10.6" is more likely an unresolved dd; J is from the automatic fit.

```json
{"peaks": [{"shift": 7.966, "range": [7.95, 7.99], "mult": "s", "J": [], "integral": 0.5}, {"shift": 7.119, "range": [7.09, 7.15], "mult": "dd", "J": [8.5, 1.1], "integral": 0.9}, {"shift": 6.620, "range": [6.59, 6.65], "mult": "dd", "J": [8.4, 2.7], "integral": 0.7}, {"shift": 6.562, "range": [6.54, 6.58], "mult": "t", "J": [1.8], "integral": 0.7}, {"shift": 2.832, "range": [2.76, 2.90], "mult": "m", "J": [], "integral": 3.4}, {"shift": 2.414, "range": [2.33, 2.50], "mult": "m", "J": [], "integral": 2.0}, {"shift": 2.218, "range": [2.18, 2.26], "mult": "t", "J": [10.6], "integral": 0.9}, {"shift": 2.053, "range": [1.97, 2.14], "mult": "m", "J": [], "integral": 10.4}, {"shift": 1.844, "range": [1.80, 1.88], "mult": "m", "J": [], "integral": 0.9}, {"shift": 1.603, "range": [1.49, 1.73], "mult": "m", "J": [], "integral": 2.9}, {"shift": 1.419, "range": [1.35, 1.48], "mult": "m", "J": [], "integral": 2.7}, {"shift": 0.909, "range": [0.89, 0.93], "mult": "s", "J": [], "integral": 2.8}]}
```