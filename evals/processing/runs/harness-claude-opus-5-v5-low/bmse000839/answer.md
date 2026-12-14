**Spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-184028/spectrum.png` (processed doc alongside it).

Processing: Advised Processing (FT + window + zero-fill), automatic phase (ph0 −5.0, ph1 +2.2), full-auto Whittaker baseline, referenced on residual CHCl₃ at 7.260 ppm (confirmed by its ¹³C satellites, ±104.5 Hz). The sharp singlet at −0.011 ppm is TMS/grease; I left the solvent reference in place since the satellite-confirmed CDCl₃ line says the axis is already correct.

Notes on the table: no aromatic or olefinic CH is present — everything is 0.9–2.8 ppm, so this is a saturated/partly unsaturated aliphatic ketone-type compound. Integrals are relative (no structure given); they sum to ~16.5 arbitrary units, consistent with a 16–17 H aliphatic molecule. The 1.67 ppm entry Mnova skipped is the upfield edge of the 1.77 singlet-like methyl, so I merged them into one 3H methyl; the 1.90–2.05 region is an overlapped 4H envelope.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (rel. H) |
|---|---|---|---|---|
| 2.70 | 2.75–2.66 | dt | 15.4, 4.4 | 1 |
| 2.48 | 2.53–2.44 | ddd | 14.7, 3.8, 2.2 | 1 |
| 2.24 | 2.30–2.18 | dddd | 19.0, 13.6, 3.6, 1.8 | 1 |
| 1.97 | 2.05–1.90 | m | — | 4–5 (overlapped) |
| 1.86 | 1.90–1.81 | m | — | 1 |
| 1.74 | 1.79–1.66 | br s (allylic/vinyl CH₃) | ~1.4 (long-range) | 3 |
| 1.32 | 1.39–1.26 | dddd | 13.0, 12.0, 10.5, 4.7 | 1 |
| 0.99 | 1.03–0.95 | d | 6.2 | 3 |

```json
{"peaks": [{"shift": 2.70, "range": [2.66, 2.75], "mult": "dt", "J": [15.4, 4.4], "integral": 1.0}, {"shift": 2.48, "range": [2.44, 2.53], "mult": "ddd", "J": [14.7, 3.8, 2.2], "integral": 1.0}, {"shift": 2.24, "range": [2.18, 2.30], "mult": "dddd", "J": [19.0, 13.6, 3.6, 1.8], "integral": 1.0}, {"shift": 1.97, "range": [1.90, 2.05], "mult": "m", "J": [], "integral": 4.5}, {"shift": 1.86, "range": [1.81, 1.90], "mult": "m", "J": [], "integral": 1.0}, {"shift": 1.74, "range": [1.66, 1.79], "mult": "br s", "J": [1.4], "integral": 3.0}, {"shift": 1.32, "range": [1.26, 1.39], "mult": "dddd", "J": [13.0, 12.0, 10.5, 4.7], "integral": 1.0}, {"shift": 0.99, "range": [0.95, 1.03], "mult": "d", "J": [6.2], "integral": 3.0}]}
```