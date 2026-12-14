Processed in MestReNova (Advised Processing → autophase → Whittaker auto baseline → referenced on TMS at 0.00 ppm). Plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-184033/spectrum.png`

500 MHz, DMSO-d6. The 2.51 ppm line is residual DMSO and is excluded from the compound list. Integrals are relative (no structure given, so no absolute H scaling); I rounded them to the nearest sensible ratio where the automated numbers were clearly split across overlapping multiplets.

| δ (ppm) | range | mult | J (Hz) | integral (rel.) |
|---|---|---|---|---|
| 9.08 | 9.11–9.05 | t | 1.5 | 2 |
| 7.75 | 7.77–7.73 | d | 2.1 | 1 |
| 7.68 | 7.72–7.64 | m | — | 3 |
| 7.60 | 7.62–7.57 | d | 1.7 | 1 |
| 7.55 | 7.57–7.52 | dd | 8.4, 2.1 | 1.5 |
| 7.43 | 7.47–7.40 | m | — | 5 |
| 5.21 | 5.25–5.18 | dd | 7.8, 3.6 | 2 |
| 4.54 | 4.62–4.47 | m | — | 2.5 |
| 4.46 | 4.47–4.43 | s | — | 3 |

Notes: the 7.68 "dt" Mnova reported (1.7, 11.8 Hz) is an overlap artifact of two close aromatic signals, so I label it m; same for 7.43. The 4.54 m and 4.46 s partly overlap, so their individual integrals carry ±0.3 uncertainty.

```json
{"peaks": [{"shift": 9.075, "range": [9.05, 9.11], "mult": "t", "J": [1.5], "integral": 2.0}, {"shift": 7.751, "range": [7.73, 7.77], "mult": "d", "J": [2.1], "integral": 1.0}, {"shift": 7.676, "range": [7.64, 7.72], "mult": "m", "J": [], "integral": 3.0}, {"shift": 7.604, "range": [7.57, 7.62], "mult": "d", "J": [1.7], "integral": 1.0}, {"shift": 7.547, "range": [7.52, 7.57], "mult": "dd", "J": [8.4, 2.1], "integral": 1.5}, {"shift": 7.430, "range": [7.40, 7.47], "mult": "m", "J": [], "integral": 5.0}, {"shift": 5.211, "range": [5.18, 5.25], "mult": "dd", "J": [7.8, 3.6], "integral": 2.0}, {"shift": 4.541, "range": [4.47, 4.62], "mult": "m", "J": [], "integral": 2.5}, {"shift": 4.456, "range": [4.43, 4.47], "mult": "s", "J": [], "integral": 3.0}]}
```