## Processing

Raw Bruker 1D from `./bmse000494/1H` — 500 MHz (SFO1 = 499.8423 MHz), SW = 7002.80 Hz (14.01 ppm), TD = 32768 (16384 complex), D₂O, `zgpr` (water presat), NS = 4.

| step | what I did |
|---|---|
| digital‑filter / group delay | FID starts with a 70‑point filter pre‑ramp (points 0–13 are exactly 0, then an exponentially growing alternating ramp; echo top at pt 71). Dropping **70** points puts t = 0 at the first point — verified independently because it makes two peaks 6.6 ppm apart (δ 0.672 and the δ 7.306 spike) simultaneously absorptive. |
| window | exponential, LB = 0.3 Hz (natural FWHM ≈ 2.0 Hz, so almost no broadening) |
| zero‑fill / FT | 16 k → 64 k complex, FFT, reversed, first point × 0.5 |
| phase | fitted from the absorption condition on two widely separated lines → **p0 = +8.9°, p1 = −10.6°** (i.e. essentially already in phase once the group delay is right) |
| referencing | carrier (O1/BF1) = 4.701 ppm; no SR/internal standard in the dataset (see note) |
| baseline | iteratively‑reweighted Whittaker smoother (λ = 1e6) fitted to signal‑free points only. Residual baseline in blank windows: mean ≈ 20, σ = 756 vs tallest peak 8.4 × 10⁶ → S/N ≈ 11 000 |

**Figures written:** `spectrum.png` (full spectrum + 3 expansions, integrated regions shaded and labelled) and `zooms.png` (9 multiplet close‑ups).

```
  δ/ppm                                                        max intensity (×10⁶)
 5.63 |######                                                    |   0.96
 5.43 |######                                                    |   0.92
 5.23 |##########                                                |   1.46
 5.18 |####                                                      |   0.59
 3.68 |####                                                      |   0.61
 2.48 |####                                                      |   0.67
 2.33 |####                                                      |   0.64
 2.08 |#######                                                   |   1.08
 1.93 |##############                                            |   2.09
 1.73 |##########                                                |   1.60
 1.68 |#########                                                 |   1.31
 1.52 |########                                                  |   1.23
 1.32 |##########                                                |   1.49
 1.27 |#########                                                 |   1.35
 1.07 |################################                          |   4.73
 0.98 |######################################################    |   8.00
 0.88 |##########################################################|   8.44
 0.68 |######################################################### |   8.32
 0.03 |####                                                      |   0.71
```

Nothing above 5.65 ppm except a 0.5‑Hz‑wide **noise spike at 7.306 ppm** (asymmetric, negative lobe → instrumental, not a resonance).

## Peak table

Integrals are valley‑/foot‑to‑foot sums of the baseline‑corrected real spectrum, normalised so that the five clean one‑proton multiplets (2.325, 2.498, 3.675, 5.424, 5.609) average 1.00 H.

| δ (ppm) | range (ppm) | mult. | J (Hz) | ∫ (H) |
|---|---|---|---|---|
| 0.672 | 0.600–0.710 | s | – | 2.86 (3) |
| 0.873 | 0.790–0.930 | t‑like (2 coincident CH₃ d) | 7.1 | 6.59 (6) |
| 0.959 | 0.930–0.975 | d | 6.8 | 3.32 (3) |
| 0.987 | 0.975–1.045 | s | – | 2.75 (3) |
| 1.078 | 1.045–1.100 | d | 6.6 | 2.79 (3) |
| 1.17 | 1.100–1.245 | m | – | 0.54 |
| 1.33 | 1.245–1.465 | m | ~6 (unresolved) | 5.53 |
| 1.52 | 1.465–1.595 | m | ~6.5 | 2.15 |
| 1.70 | 1.595–1.840 | m | – | 6.22 |
| 1.92 | 1.840–1.990 | m | ~7 | 4.10 |
| 2.06 | 1.990–2.160 | m | – | 2.65 |
| 2.325 | 2.230–2.390 | t (app.) | 12.8 | 0.94 (1) |
| 2.498 | 2.420–2.550 | dt / ddd‑like | 9.6, 2.4, 2.4 | 0.95 (1) |
| 3.675 | 3.578–3.720 | m (ddd‑like) | 6.8, 4.2, 2.6 | 0.97 (1) |
| 5.235 | 5.120–5.300 | m (2 overlapping) | ~7.5 | 2.16 (2) |
| 5.424 | 5.350–5.445 | t (app.) | 2.8 | 1.07 (1) |
| 5.609 | 5.530–5.645 | m | 3.2, 2.2 | 1.06 (1) |

Σ ≈ 46.6 H. Pattern = **6 CH₃ (two singlets + four doublets, 18 H)**, 4 low‑field H (5.2–5.6), one CH at 3.68, ~20 H of CH/CH₂ between 1.1 and 2.2 — i.e. a polymethylated (terpenoid‑like) skeleton.

Caveats worth knowing:
- **Lineshape**: every line has a sharp 2.0–2.4 Hz core but a long one‑sided foot to high field (shim/lineshape problem in the original acquisition). Windows were chosen to give each multiplet a comparable share of its own foot (+~0.07 ppm), which is why the integrals come out so close to integers; absolute accuracy is still ±5–10 %, and more in the crowded 1.1–2.2 ppm block where multiplets interpenetrate.
- Small sharp singlets at **0.041** (~0.2 H) and 0.112 ppm, and the 7.306 ppm spike, are reference impurity/artefacts and are excluded from the table. There is no usable internal standard in the data, so shifts rest on the carrier frequency; if the 0.041 ppm singlet is a TMS‑type reference, subtract 0.04 ppm from every value.
- Minor lines at 0.545/0.585 and 0.748 ppm are the ¹³C satellites of the 0.672/0.873 methyls.

```json
{"peaks": [{"shift": 0.672, "range": [0.600, 0.710], "mult": "s", "J": [], "integral": 2.86}, {"shift": 0.873, "range": [0.790, 0.930], "mult": "t", "J": [7.1], "integral": 6.59}, {"shift": 0.959, "range": [0.930, 0.975], "mult": "d", "J": [6.8], "integral": 3.32}, {"shift": 0.987, "range": [0.975, 1.045], "mult": "s", "J": [], "integral": 2.75}, {"shift": 1.078, "range": [1.045, 1.100], "mult": "d", "J": [6.6], "integral": 2.79}, {"shift": 1.17, "range": [1.100, 1.245], "mult": "m", "J": [], "integral": 0.54}, {"shift": 1.33, "range": [1.245, 1.465], "mult": "m", "J": [], "integral": 5.53}, {"shift": 1.52, "range": [1.465, 1.595], "mult": "m", "J": [], "integral": 2.15}, {"shift": 1.70, "range": [1.595, 1.840], "mult": "m", "J": [], "integral": 6.22}, {"shift": 1.92, "range": [1.840, 1.990], "mult": "m", "J": [], "integral": 4.10}, {"shift": 2.06, "range": [1.990, 2.160], "mult": "m", "J": [], "integral": 2.65}, {"shift": 2.325, "range": [2.230, 2.390], "mult": "t", "J": [12.8], "integral": 0.94}, {"shift": 2.498, "range": [2.420, 2.550], "mult": "dt", "J": [9.6, 2.4], "integral": 0.95}, {"shift": 3.675, "range": [3.578, 3.720], "mult": "ddd", "J": [6.8, 4.2, 2.6], "integral": 0.97}, {"shift": 5.235, "range": [5.120, 5.300], "mult": "m", "J": [7.5], "integral": 2.16}, {"shift": 5.424, "range": [5.350, 5.445], "mult": "t", "J": [2.8], "integral": 1.07}, {"shift": 5.609, "range": [5.530, 5.645], "mult": "m", "J": [3.2, 2.2], "integral": 1.06}]}
```