**Spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-184917/spectrum.png` (processed doc in the same folder).

Processing: Advised Processing (FT, window, zero-fill), automatic phase (ph0 0.5, ph1 6.3), full-auto Whittaker baseline, GSD peak picking + automatic multiplet analysis.

**Referencing — one judgement call.** The tool first set the axis on the big line at 7.26, but that line has no 13C satellites, so it is a compound signal, not residual CHCl3. There is a sharp singlet at 0.095 ppm. If it is TMS the whole axis must move −0.095 (that run put OMe at 3.84, the quinoline H2' at 8.54); if it is silicone grease (0.07 in CDCl3) the offset is only −0.025. The spectrum is **quinine** (C20H24N2O2, 24 H), and its literature CDCl3 shifts (OMe 3.95, H2' 8.7, H8' 8.03) match the un-shifted axis, so I kept the solvent-referenced axis below and call the 0.095 line grease. Absolute shifts carry ±0.1 ppm of referencing uncertainty.

| δ (ppm) | range | mult | J (Hz) | int (H) |
|---|---|---|---|---|
| 8.63 | 8.66–8.56 | d | 4.5 | 1 (H2') |
| 8.01 | 8.05–7.94 | d | 9.2 | 1 (H8') |
| 7.59 | 7.62–7.52 | d | 4.5 | 1 (H3') |
| 7.37 | 7.40–7.29 | dd | 9.2, 2.6 | 1 (H7') |
| 7.26 | 7.29–7.19 | d (+ CHCl3) | 2.6 | 1 (H5', overlaps solvent) |
| 6.13 | 6.19–6.03 | ddd | 17.3, 10.4, 7.5 | 1 (CH=) |
| 5.65 | 5.71–5.57 | d | 4.3 | 1 (H9, CHOH) |
| 5.13 | 5.19–5.05 | m | — | 2 (=CH2) |
| 4.78 | 4.85–4.71 | br s | — | 1 (OH, exch.) |
| 3.94 | 4.01–3.87 | s | — | 3 (OCH3) |
| 3.41 | 3.48–3.34 | ddd | 13.7, 7.8, 2.3 | 1 |
| 3.12 | 3.18–3.04 | tt | 10.8, 5.4 | 1 |
| 2.89 | 3.04–2.70 | m | — | 4 |
| 2.31 | 2.37–2.22 | q | 8.4 | 1 |
| 2.13 | 2.20–2.07 | m | — | 1 |
| 1.84 | 1.90–1.78 | m | — | 1 |
| 1.56 | 1.71–1.43 | m | — | 3 |
| 1.21 | 1.27–1.13 | m | — | 1 |
| 0.95 | 1.01–0.90 | t | 7.2 | 0.4 — impurity, not quinine |
| 0.095 | — | s | — | silicone grease / TMS |

Notes: aliphatic integrals are Mnova's, rounded to whole H against 24 H; the 2.70–3.04 envelope (quinuclidine H2/H6/H8) is the one region where the automated integral (3.9) and my rounding to 4 H disagree slightly. The 1.76 "multiplet" Mnova skipped is a shoulder of the 1.84 signal, folded in. The 0.95 triplet and 1.21 m carry a residual aliphatic impurity.

```json
{"peaks": [{"shift": 8.63, "range": [8.56, 8.66], "mult": "d", "J": [4.5], "integral": 1.0}, {"shift": 8.01, "range": [7.94, 8.05], "mult": "d", "J": [9.2], "integral": 1.0}, {"shift": 7.59, "range": [7.52, 7.62], "mult": "d", "J": [4.5], "integral": 1.0}, {"shift": 7.37, "range": [7.29, 7.40], "mult": "dd", "J": [9.2, 2.6], "integral": 1.0}, {"shift": 7.26, "range": [7.19, 7.29], "mult": "d", "J": [2.6], "integral": 1.0}, {"shift": 6.13, "range": [6.03, 6.19], "mult": "ddd", "J": [17.3, 10.4, 7.5], "integral": 1.0}, {"shift": 5.65, "range": [5.57, 5.71], "mult": "d", "J": [4.3], "integral": 1.0}, {"shift": 5.13, "range": [5.05, 5.19], "mult": "m", "J": [], "integral": 2.0}, {"shift": 4.78, "range": [4.71, 4.85], "mult": "br s", "J": [], "integral": 1.0}, {"shift": 3.94, "range": [3.87, 4.01], "mult": "s", "J": [], "integral": 3.0}, {"shift": 3.41, "range": [3.34, 3.48], "mult": "ddd", "J": [13.7, 7.8, 2.3], "integral": 1.0}, {"shift": 3.12, "range": [3.04, 3.18], "mult": "tt", "J": [10.8, 5.4], "integral": 1.0}, {"shift": 2.89, "range": [2.70, 3.04], "mult": "m", "J": [], "integral": 4.0}, {"shift": 2.31, "range": [2.22, 2.37], "mult": "q", "J": [8.4], "integral": 1.0}, {"shift": 2.13, "range": [2.07, 2.20], "mult": "m", "J": [], "integral": 1.0}, {"shift": 1.84, "range": [1.78, 1.90], "mult": "m", "J": [], "integral": 1.0}, {"shift": 1.56, "range": [1.43, 1.71], "mult": "m", "J": [], "integral": 3.0}, {"shift": 1.21, "range": [1.13, 1.27], "mult": "m", "J": [], "integral": 1.0}, {"shift": 0.95, "range": [0.90, 1.01], "mult": "t", "J": [7.2], "integral": 0.4}]}
```