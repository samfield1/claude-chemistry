## Processing

One pass in MestReNova: Advised Processing (apodization, zero-fill, FT), automatic phase (ph0 −0.6°, ph1 0.2°), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis.

Referencing: the header solvent (D₂O) is confirmed by the strong HDO line at 4.87 ppm. Because HDO drifts with temperature, the axis was set on the sharp internal-standard singlet (DSS/TSP, S/N 124) at 0.000 ppm; this moved the axis +0.078 ppm relative to the HDO-based reference.

Spectrum plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-183314/spectrum.png`
Processed document: `.../1H-mnova-183314/processed.mnova`

## Peak table

Integrals normalized to the 9 non-exchangeable protons (NH, NH₂/NH₃⁺ are exchanged in D₂O, so a 12 H scaling is not meaningful here — the raw relative integrals come out 1:1:2:1:2:2).

| δ (ppm) | range (ppm) | mult | J (Hz) | integral |
|---|---|---|---|---|
| 7.71 | 7.74–7.67 | d (fine meta coupling) | 7.9, 1.0 | 1H |
| 7.58 | 7.61–7.54 | d | 8.2, 1.1 | 1H |
| 7.31 | 7.36–7.26 | m (two overlapping signals) | — | 2H |
| 7.23 | 7.26–7.19 | ddd (t-like) | 8.1, 7.0, 1.1 | 1H |
| 3.33 | 3.37–3.29 | t | 7.0 | 2H |
| 3.18 | 3.22–3.13 | t | 7.0 | 2H |

Not compound peaks: HDO at 4.87 (the 4.99–4.76 "m", 7.2 H apparent) and the reference singlet at 0.00.

Touch-ups I made to Mnova's automatic output: the 7.71 "dt" is a d (J = 7.9) carrying unresolved meta/para coupling, likewise 7.58; the 7.23 ddd is what a chemist would write as td, J ≈ 7.6, 1.1; integrals rounded to whole H.

Consistent with tryptamine (BMRB bmse000207 is a tryptamine 1H set): δ 7.71 = H-4, 7.58 = H-7, the 2H multiplet at 7.31 = H-2 plus one benzo CH, 7.23 = the remaining benzo CH, 3.33 = CH₂N, 3.18 = ArCH₂. The 7.31 multiplet is the one signal that is not resolved into its two components at 400 MHz; everything else is accounted for.

```json
{"peaks": [{"shift": 7.71, "range": [7.74, 7.67], "mult": "d", "J": [7.9, 1.0], "integral": 1.0}, {"shift": 7.58, "range": [7.61, 7.54], "mult": "d", "J": [8.2, 1.1], "integral": 1.0}, {"shift": 7.31, "range": [7.36, 7.26], "mult": "m", "J": [], "integral": 2.0}, {"shift": 7.23, "range": [7.26, 7.19], "mult": "td", "J": [7.6, 1.1], "integral": 1.0}, {"shift": 3.33, "range": [3.37, 3.29], "mult": "t", "J": [7.0], "integral": 2.0}, {"shift": 3.18, "range": [3.22, 3.13], "mult": "t", "J": [7.0], "integral": 2.0}]}
```