## Processing

| step | what I did |
|---|---|
| read | Bruker `fid` + `acqus`: 1H, 800 MHz (SFO1 = 799.8938), SW = 20.03 ppm (16025.6 Hz), TD = 49152 (24576 complex), NS = 96, MeOD, 298 K |
| digital filter | removed Bruker DSP group delay (GRPDLY = 76) |
| window / ZF | exponential, LB = 0.3 Hz; zero-fill to 64 k |
| FT | complex FT, referenced via O1/BF1 → carrier at 4.699 ppm (checks out: H₂O 4.87, CD₃OD 3.33) |
| phase | automatic (entropy/neg-area minimisation, confirmed on the isolated H₂O line): **PHC0 = –146.9°, PHC1 = –9.4°** |
| baseline | signal mask from the smoothed 1st derivative, then Whittaker (2nd-difference) smoother fitted to signal-free points only. This matters here: the huge H₂O line leaves broad feet that fake "peaks" at 5.1–5.3 and 5.6–5.8 ppm — they integrate to ~0 after proper baseline (I checked integral stability vs. the smoothing parameter) |
| reference | integrals normalised to the sharp 9H *tert*-butyl-type singlet at 1.455 ppm = 9.00 H |

Plot written to `spectrum.png` (full + ×35 vertical zoom + region insets). Text rendering (peak height, √-scaled, H₂O/CD₃OD clipped):

```
 7.38 |#############            3.68 |############################
 7.32 |#############            3.63 |##############
 7.28 |#########                3.58 |###
 5.88 |##                       3.53 |##############
 5.83 |######                   3.43 |####
 5.58 |#####                    3.38 |##########
 5.53 |###################      3.33 |############ CD3OD (clipped)
 5.38 |####                     3.28 |##########
 5.33 |##                       3.23 |#############
 4.93 |##########               3.08 |#######
 4.88 |###### H2O (clipped)     3.03 |######
 4.83 |############             2.93 |#######
 4.22 |###                      2.88 |###########
 4.18 |#############            2.63 |####
 4.12 |######                   2.58 |#####
 3.98 |########                 2.48 |#####
 3.93 |###                      2.43 |######
 3.78 |##                       2.38 |####
 3.73 |####                     2.03 |######
                                1.53 |###########################
                                1.48 |##############################
                                1.43 |#############
                                1.23 |##################
                                1.18 |##################
                                1.13 |##################
```

## Peak table

δ (ppm) | range (ppm) | mult. | J (Hz) | integral (H)
---|---|---|---|---
7.364 | 7.382–7.330 | app t | 7.6 | 1.99
7.30 | 7.330–7.230 | m | – | 2.95
5.832 | 5.855–5.790 | dd | 15.3, 10.4 | 0.91
5.534 | 5.558–5.514 | m | – | 0.81
5.510 | 5.514–5.505 | s (sharp, 1.2 Hz) | – | 0.79
5.365 | 5.397–5.340 | m | – | 0.78
4.191 | 4.215–4.172 | s | – | 1.04
4.149 | 4.172–4.124 | d | 16.6 | 0.84
3.975 | 4.000–3.955 | d | 16.6 | 0.87
3.945 | 3.955–3.926 | m | – | 0.09
3.69 | 3.790–3.600 | m (crowded) | – | 12.98
3.53 | 3.600–3.493 | m | – | 3.21
3.39 | 3.425–3.360 | m | – | 1.39
3.285 | 3.295–3.275 | m | – | 0.64
3.23 | 3.275–3.185 | m | – | 3.90
3.060 | 3.082–3.040 | dd | 13.2, 6.2 | 0.88
2.903 | 2.926–2.876 | dd | 13.3, 8.9 | 1.81
2.592 | 2.620–2.566 | t | 10.2 | 0.76
2.476 | 2.490–2.460 | m | – | 0.29
2.415 | 2.445–2.385 | m | – | 0.86
2.305 | 2.327–2.283 | m | – | 0.17
2.211 | 2.226–2.197 | m | – | 0.18
2.014 | 2.045–1.993 | dd | 11.9, 6.3 | 0.96
1.808 | 1.830–1.792 | dd | 11.8, 6.1 | 0.29
1.65 | 1.700–1.560 | m | – | 1.03
1.539 | 1.560–1.512 | s | – | 3.07
1.491 | 1.512–1.475 | s | – | 3.69
1.455 | 1.475–1.425 | s | – | 9.00 (ref)
1.38 | 1.425–1.330 | m | – | 0.77
1.311 | 1.330–1.295 | m | – | 0.74
1.26 | 1.295–1.228 | m | – | 0.40
1.207 | 1.228–1.185 | s (br) | – | 2.85
1.174 | 1.185–1.162 | d | 5.5 | 0.82
1.151 | 1.162–1.121 | d | 6.6 | 2.77
0.96 | 1.050–0.900 | m | – | 0.28
0.75 | 0.900–0.600 | m | – | 0.25
0.12 | 0.140–0.080 | s | – | 0.13

Not listed (solvent): **4.87** (H₂O, ~188 H-equiv) and **3.329** (CD₃OD residual CHD₂OD, quintet J ≈ 1.7 Hz, ~24 H-equiv); its ¹³C satellites (±68 Hz) sit at 3.414 and 3.242 and contribute ~0.13 H each to the 3.36–3.43 and 3.19–3.28 windows.

Notes / caveats
- Total ≈ 65 H excluding solvent, so this is a large molecule (and/or a mix). Clear structural fragments: a 9H *t*Bu/Boc singlet (1.455), a mono-substituted phenyl (2H + 3H, 7.23–7.38), a *trans*-disubstituted olefinic CH (5.832, dd, J = 15.3/10.4), an isolated AB methylene (4.149/3.975, d each, J_gem = 16.6 — roof effect confirms they're partners), a diastereotopic CH₂ at 3.060/2.903 sharing J_gem = 13.2 Hz, and two CH₃ doublets (1.151, J = 6.6; 1.174, J = 5.5).
- The 3.60–3.79 envelope (≈13 H) and 1.12–1.70 envelope are heavily overlapped; "m" there is an envelope integral, not a resolvable multiplet. 3.665 is a dominant sharp singlet (~3 H, OMe-like) inside the 3.60–3.79 window.
- J values were obtained by least-squares fitting the picked line positions to first-order patterns (residuals ≤ 0.3 Hz); digital resolution 0.24 Hz/pt, linewidths 1.2–4.6 Hz.
- Integrals near "0.8" vs "1.0" (e.g. 4.149, 3.975, 2.592) reflect overlap/baseline, not sub-stoichiometry.

```json
{"peaks": [{"shift": 7.364, "range": [7.33, 7.382], "mult": "t", "J": [7.6], "integral": 1.99}, {"shift": 7.3, "range": [7.23, 7.33], "mult": "m", "J": [], "integral": 2.95}, {"shift": 5.832, "range": [5.79, 5.855], "mult": "dd", "J": [15.3, 10.4], "integral": 0.91}, {"shift": 5.534, "range": [5.5145, 5.558], "mult": "m", "J": [], "integral": 0.81}, {"shift": 5.51, "range": [5.5055, 5.5145], "mult": "s", "J": [], "integral": 0.79}, {"shift": 5.365, "range": [5.34, 5.397], "mult": "m", "J": [], "integral": 0.78}, {"shift": 4.191, "range": [4.172, 4.215], "mult": "s", "J": [], "integral": 1.04}, {"shift": 4.149, "range": [4.124, 4.172], "mult": "d", "J": [16.6], "integral": 0.84}, {"shift": 3.975, "range": [3.955, 4.0], "mult": "d", "J": [16.6], "integral": 0.87}, {"shift": 3.945, "range": [3.926, 3.955], "mult": "m", "J": [], "integral": 0.09}, {"shift": 3.69, "range": [3.6, 3.79], "mult": "m", "J": [], "integral": 12.98}, {"shift": 3.53, "range": [3.493, 3.6], "mult": "m", "J": [], "integral": 3.21}, {"shift": 3.39, "range": [3.36, 3.425], "mult": "m", "J": [], "integral": 1.39}, {"shift": 3.285, "range": [3.275, 3.295], "mult": "m", "J": [], "integral": 0.64}, {"shift": 3.23, "range": [3.185, 3.275], "mult": "m", "J": [], "integral": 3.9}, {"shift": 3.06, "range": [3.04, 3.082], "mult": "dd", "J": [13.2, 6.2], "integral": 0.88}, {"shift": 2.903, "range": [2.876, 2.926], "mult": "dd", "J": [13.3, 8.9], "integral": 1.81}, {"shift": 2.592, "range": [2.566, 2.62], "mult": "t", "J": [10.2], "integral": 0.76}, {"shift": 2.476, "range": [2.46, 2.49], "mult": "m", "J": [], "integral": 0.29}, {"shift": 2.415, "range": [2.385, 2.445], "mult": "m", "J": [], "integral": 0.86}, {"shift": 2.305, "range": [2.283, 2.327], "mult": "m", "J": [], "integral": 0.17}, {"shift": 2.211, "range": [2.197, 2.226], "mult": "m", "J": [], "integral": 0.18}, {"shift": 2.014, "range": [1.993, 2.045], "mult": "dd", "J": [11.9, 6.3], "integral": 0.96}, {"shift": 1.808, "range": [1.792, 1.83], "mult": "dd", "J": [11.8, 6.1], "integral": 0.29}, {"shift": 1.65, "range": [1.56, 1.7], "mult": "m", "J": [], "integral": 1.03}, {"shift": 1.539, "range": [1.512, 1.56], "mult": "s", "J": [], "integral": 3.07}, {"shift": 1.491, "range": [1.475, 1.512], "mult": "s", "J": [], "integral": 3.69}, {"shift": 1.455, "range": [1.425, 1.475], "mult": "s", "J": [], "integral": 9.0}, {"shift": 1.38, "range": [1.33, 1.425], "mult": "m", "J": [], "integral": 0.77}, {"shift": 1.311, "range": [1.295, 1.33], "mult": "m", "J": [], "integral": 0.74}, {"shift": 1.26, "range": [1.228, 1.295], "mult": "m", "J": [], "integral": 0.4}, {"shift": 1.207, "range": [1.185, 1.228], "mult": "s", "J": [], "integral": 2.85}, {"shift": 1.174, "range": [1.162, 1.185], "mult": "d", "J": [5.5], "integral": 0.82}, {"shift": 1.151, "range": [1.121, 1.162], "mult": "d", "J": [6.6], "integral": 2.77}, {"shift": 0.96, "range": [0.9, 1.05], "mult": "m", "J": [], "integral": 0.28}, {"shift": 0.75, "range": [0.6, 0.9], "mult": "m", "J": [], "integral": 0.25}, {"shift": 0.12, "range": [0.08, 0.14], "mult": "s", "J": [], "integral": 0.13}]}
```