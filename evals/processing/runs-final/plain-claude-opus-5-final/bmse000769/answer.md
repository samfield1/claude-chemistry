## Processing

| step | what I did |
|---|---|
| read | Bruker `fid`, TD = 19478 → 9739 complex pts, SW = 6493.5 Hz (12.99 ppm), SFO1 = 499.8423 MHz, NS = 16, MeOD, 298 K, `zgcppr` |
| digital filter | DSP group delay GRPDLY = 67.986 removed **exactly** in the frequency domain (exp(+2πikg/N)) rather than by integer point-shifting – this was the key, otherwise the spectrum needs a ~250° first-order phase and nothing phases properly |
| window / ZF | 0.3 Hz exponential, zero-fill to 64 k (0.099 Hz/pt), first point halved |
| FT | complex FT, Bruker axis convention |
| phase | automatic, but ACME was unstable (huge water line). I optimised peak-top absorption fraction Re/\|S\| over 69 picked lines + water → **PHC0 = 38°, PHC1 = 185°**. Peak tops now give Re/\|S\| = 0.98–1.00 |
| baseline | airPLS failed (it rides through the crowded 1.4–1.8 region). Used a PCHIP spline through 99 nodes in 10 verified signal-free windows. Residual offset ≤ 0.1 × noise everywhere |
| reference | residual CD₃OD set to δ 3.31 (+0.009 ppm) |

Line widths after processing: 2–3 Hz (methanol's 6.5 Hz "width" is just its unresolved CHD₂ quintet).

**Spectrum:** `spectrum.png` — top panel full range (9.5→0 ppm, water clipped, integrated regions shaded orange), bottom six panels are the expansions 3.70–3.00, 2.55–2.08, 1.95–1.80, 1.80–1.55, 1.55–1.38 and 1.42–1.24 ppm with the integral values printed.

All signal is aliphatic (1.25–3.62 ppm); the 5.5–9.5 ppm region is flat (no aromatic/olefinic/amide signals). Multiplets were deconvolved into Lorentzians to get line positions, spacings and areas.

## Peak table

Integrals normalised so that the mean of the five clean one-proton multiplets (3.58, 3.18, 3.10, 2.46, 1.89) = 1.00.

| # | δ (ppm) | range (ppm) | mult. | J (Hz) | integral | note |
|---|---|---|---|---|---|---|
| 1 | 3.577 | 3.531–3.617 | m (app. quint) | 6.9 | 1.01 | 5 lines, Δ 6.5/7.5/7.2/6.4 |
| 2 | 3.173 | 3.137–3.213 | m (app. quint) | 5.9 | 0.82 | 5 lines |
| 3 | 3.100 | 3.043–3.137 | m | 7.0, 4.0 | 0.95 | 6 lines, unequal |
| 4 | 2.463 | 2.414–2.510 | sext (app.) | 6.3 | 1.10 | 6 evenly spaced lines |
| 5 | 2.215 | 2.170–2.246 | t | 7.5 | 2.51 | clean 3-line triplet |
| 6 | 2.152 | 2.112–2.170 | m | ~9 | 0.52 | weak, partly under #5 |
| 7 | 1.892 | 1.838–1.938 | sext (app.) | 6.7 | 1.12 | 6 evenly spaced lines |
| 8 | 1.728 | 1.697–1.782 | m | ~6.0 | 1.07 | |
| 9 | 1.643 | 1.566–1.697 | m | — | 3.75 | ≥2 overlapping multiplets |
| 10 | 1.473 | 1.414–1.545 | m (app. quint) | 7.9 | 2.41 | |
| 11 | ~1.29 | 1.250–1.414 | m | — | 0.11 | trace |
| – | 3.308 | 3.283–3.330 | s (br) | – | (0.70) | **residual CD₃OD** – excluded |
| – | 4.89 | 4.35–5.45 | s (br) | – | (9.1) | **HDO/H₂O** – excluded, not phaseable (radiation damping) |

Total exchange-free intensity ≈ 15.4 "protons". Note that #5 (2.51) + #6 (0.52) ≈ 3.0 and #11 are not integral multiples of the 1 H unit, so the sample is almost certainly not a single pure compound (trace impurity under 2.15/2.22 and at 1.29); integrals in the congested 1.41–1.78 ppm block are the least reliable (±10 %).

```json
{"peaks": [{"shift": 3.577, "range": [3.531, 3.617], "mult": "m", "J": [6.9], "integral": 1.01}, {"shift": 3.173, "range": [3.137, 3.213], "mult": "m", "J": [5.9], "integral": 0.82}, {"shift": 3.100, "range": [3.043, 3.137], "mult": "m", "J": [7.0, 4.0], "integral": 0.95}, {"shift": 2.463, "range": [2.414, 2.510], "mult": "sext", "J": [6.3], "integral": 1.10}, {"shift": 2.215, "range": [2.170, 2.246], "mult": "t", "J": [7.5], "integral": 2.51}, {"shift": 2.152, "range": [2.112, 2.170], "mult": "m", "J": [9.0], "integral": 0.52}, {"shift": 1.892, "range": [1.838, 1.938], "mult": "sext", "J": [6.7], "integral": 1.12}, {"shift": 1.728, "range": [1.697, 1.782], "mult": "m", "J": [6.0], "integral": 1.07}, {"shift": 1.643, "range": [1.566, 1.697], "mult": "m", "J": [], "integral": 3.75}, {"shift": 1.473, "range": [1.414, 1.545], "mult": "m", "J": [7.9], "integral": 2.41}, {"shift": 1.290, "range": [1.250, 1.414], "mult": "m", "J": [], "integral": 0.11}, {"shift": 3.308, "range": [3.283, 3.330], "mult": "s", "J": [], "integral": 0.70}, {"shift": 4.894, "range": [4.35, 5.45], "mult": "s", "J": [], "integral": 9.12}]}
```