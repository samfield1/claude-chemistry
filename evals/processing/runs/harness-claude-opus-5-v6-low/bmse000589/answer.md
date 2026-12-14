**Spectrum** (processed, phased, baselined): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-185103/spectrum.png`

Processing: Advised Processing → autophase (ph0 −1.5, ph1 0.1) → Whittaker auto baseline → GSD peak pick + automatic multiplets. The header said D2O, but the spectrum shows the DMSO-d6 CHD2 quintet at 2.50 and HDO at 3.33, so I re-referenced on DMSO (TMS then sits at −0.003 ppm, consistent).

Integrals normalized to the trans-vinyl doublet = 1H.

| δ (ppm) | range | mult | J (Hz) | int (H) |
|---|---|---|---|---|
| 8.96 | 8.98–8.94 | s (br, OH, exch.) | – | ~0.6 |
| 7.56 | 7.60–7.53 | d | 15.9 | 1.0 |
| 7.03 | 7.05–7.01 | s | – | 2.2 |
| 6.54 | 6.57–6.50 | d | 15.9 | 1.0 |
| 3.80 | 3.82–3.77 | s | – | 6.3 |
| 3.70 | 3.73–3.68 | s | – | 2.9 |
| 3.33 | 3.35–3.31 | s | – | (HDO, solvent) |
| 2.50 | 2.53–2.48 | quint | 1.8 | (DMSO-d6) |

Reading, inferred not verified: a sinapate skeleton — two equivalent ArH (2H, s), two equivalent OMe (6H, 3.80), E-cinnamate (J = 15.9), phenol OH (8.96, partly exchanged), and a 3H singlet at 3.70 consistent with a methyl ester (methyl sinapate). If the sample is free sinapic acid, the 3.70 line is a methanol/ester impurity; a 13C or the missing COOH would settle it.

```json
{"peaks": [{"shift": 8.96, "range": [8.94, 8.98], "mult": "s", "J": [], "integral": 0.6}, {"shift": 7.56, "range": [7.53, 7.60], "mult": "d", "J": [15.9], "integral": 1.0}, {"shift": 7.03, "range": [7.01, 7.05], "mult": "s", "J": [], "integral": 2.2}, {"shift": 6.54, "range": [6.50, 6.57], "mult": "d", "J": [15.9], "integral": 1.0}, {"shift": 3.80, "range": [3.77, 3.82], "mult": "s", "J": [], "integral": 6.3}, {"shift": 3.70, "range": [3.68, 3.73], "mult": "s", "J": [], "integral": 2.9}]}
```