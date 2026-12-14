**Processed spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-184912/spectrum.png` (500 MHz, CDCl3; Advised Processing → autophase → Whittaker auto baseline; referenced on the CDCl3 singlet at 7.260 ppm, confirmed by its 13C satellites, ±104.5 Hz). A sharp singlet at −0.014 ppm is TMS/grease; I left the reference on the solvent line, so the TMS line sits 14 ppb low — within referencing error, not worth moving.

The pattern (olefinic 1H at 6.74, isopropenyl =CH2 at 4.80/4.74, 5H between 2.2 and 2.7, two vinyl methyls at 1.75/1.78) is carvone, C10H14O, 14 H — consistent with the BMRB entry. Integrals scaled to 14 H; I merged Mnova's two methyl slices and rounded.

| δ (ppm) | range | mult | J (Hz) | H |
|---|---|---|---|---|
| 6.74 | 6.77–6.69 | m (br, allylic-coupled) | ~5.7, 2.9, 1.5 | 1 |
| 4.80 | 4.83–4.76 | m (quint-like) | 1.6 | 1 |
| 4.74 | 4.76–4.72 | m | — | 1 |
| 2.67 | 2.73–2.61 | ddt | 14.4, 10.7, 4.1 | 1 |
| 2.57 | 2.61–2.51 | dd | 16.0, 3.7 | 1 |
| 2.43 | 2.48–2.38 | m | 18.3, 6.0, 4.5, 1.5 | 1 |
| 2.29 | 2.38–2.21 | m | — | 2 |
| 1.76 | 1.81–1.69 | 2 × br s (CH3) | — | 6 |

Note: Mnova's automatic regions for the two =CH2 lines are narrow and under-integrate (0.63 + 0.34 of 14 H); widening them to the ranges above gives the expected 1 H each. The 2.2–2.4 region is overlapped and the J list there is from GSD deconvolution, not a hand fit.

```json
{"peaks": [{"shift": 6.74, "range": [6.77, 6.69], "mult": "m", "J": [5.7, 2.9, 1.5], "integral": 1.0}, {"shift": 4.80, "range": [4.83, 4.76], "mult": "m", "J": [1.6], "integral": 1.0}, {"shift": 4.74, "range": [4.76, 4.72], "mult": "m", "J": [], "integral": 1.0}, {"shift": 2.67, "range": [2.73, 2.61], "mult": "ddt", "J": [14.4, 10.7, 4.1], "integral": 1.0}, {"shift": 2.57, "range": [2.61, 2.51], "mult": "dd", "J": [16.0, 3.7], "integral": 1.0}, {"shift": 2.43, "range": [2.48, 2.38], "mult": "m", "J": [18.3, 6.0, 4.5, 1.5], "integral": 1.0}, {"shift": 2.29, "range": [2.38, 2.21], "mult": "m", "J": [], "integral": 2.0}, {"shift": 1.76, "range": [1.81, 1.69], "mult": "s", "J": [], "integral": 6.0}]}
```