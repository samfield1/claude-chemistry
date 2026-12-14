## Processing

One pass in MestReNova on `./bmse001249/1H`: Advised Processing (FT with the acqus parameters, window, zero-fill), automatic phase (ph0 −5.5°, ph1 +3.0°), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis.

- Solvent/reference: residual CHCl₃ confirmed by its ¹³C satellites (±104.5 Hz, J = 209 Hz) and set to 7.260 ppm. Reference kept there.
- There is a sharp singlet at −0.017 ppm (S/N 14584). Read as TMS it implies a −0.017 ppm offset, read as silicone grease (0.07) a −0.087 ppm offset; the satellite-confirmed CDCl₃ line says the axis is already correct. I did **not** re-reference — a 0.017 ppm shim-quality discrepancy on a satellite-anchored solvent peak is not worth chasing, and the compound peaks land at sensible positions as they are. The singlet is excluded from the compound table.
- Plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-211231/spectrum.png`; processed document in the same folder.

Integrals: no structure was given, so Mnova's values are relative. Scaling the 1.19 doublet (clearly a CH₃ on a CH, J = 7.3 Hz) to 3H makes every other region fall within 0.09 H of an integer and totals 22 H, so I report whole-H integrals on that basis. If the true formula has fewer than 22 H, the scaling changes but the ratios do not.

## Peak table

1H NMR (500 MHz, CDCl₃)

| δ (ppm) | range (ppm) | mult | J (Hz) | integral |
|---|---|---|---|---|
| 5.85 | 5.87–5.83 | s (br) | – | 1H |
| 3.38 | 3.45–3.34 | qd | 7.3, 5.3 | 1H |
| 2.42 | 2.50–2.37 | ddd | 14.5, 13.0, 3.9 | 1H |
| 2.01 | 2.10–1.94 | m | – | 2H |
| 1.87 | 1.92–1.82 | m | – | 1H |
| 1.76 | 1.82–1.70 | m | – | 2H |
| 1.42 | 1.55–1.31 | m | – | 6H |
| 1.19 | 1.23–1.17 | d | 7.3 | 3H |
| 1.05 | 1.14–0.96 | m | – | 5H |

Not compound: 7.26 (CDCl₃), −0.02 (TMS/grease).

Notes on the labels I changed from the automatic output: the 3.38 multiplet is a genuine quartet-of-doublets (CH₃ 7.3 Hz, one vicinal H 5.3 Hz) and I put the J values in descending order to match the multiplicity string; likewise for the 2.42 ddd, whose 14.5/13.0 Hz pair is a geminal plus one axial–axial coupling (a ring CH₂ proton α to something anisotropic). The broad 1.42 and 1.05 envelopes are overlapped methylene multiplets and stay as "m" — they are not resolvable into first-order patterns at 500 MHz here.

```json
{"peaks": [{"shift": 5.85, "range": [5.87, 5.83], "mult": "s", "J": [], "integral": 1.0}, {"shift": 3.38, "range": [3.45, 3.34], "mult": "qd", "J": [7.3, 5.3], "integral": 1.0}, {"shift": 2.42, "range": [2.50, 2.37], "mult": "ddd", "J": [14.5, 13.0, 3.9], "integral": 1.0}, {"shift": 2.01, "range": [2.10, 1.94], "mult": "m", "J": [], "integral": 2.0}, {"shift": 1.87, "range": [1.92, 1.82], "mult": "m", "J": [], "integral": 1.0}, {"shift": 1.76, "range": [1.82, 1.70], "mult": "m", "J": [], "integral": 2.0}, {"shift": 1.42, "range": [1.55, 1.31], "mult": "m", "J": [], "integral": 6.0}, {"shift": 1.19, "range": [1.23, 1.17], "mult": "d", "J": [7.3], "integral": 3.0}, {"shift": 1.05, "range": [1.14, 0.96], "mult": "m", "J": [], "integral": 5.0}]}
```