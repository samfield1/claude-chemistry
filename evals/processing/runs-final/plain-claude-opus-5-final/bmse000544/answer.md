I've processed it. Here's the workflow and the result.

## Processing

**Acquisition (from `acqus`)** — Bruker, 500 MHz (SFO1 = 499.84235 MHz), `zgpr` (water presaturation), D₂O, TD = 32768 (16384 complex), SW = 7002.80 Hz (14.01 ppm), O1 = 2349.75 Hz (centre 4.70 ppm), NS = 4, DECIM 24 / DSPFVS 12, BYTORDA = 1.

| step | what I did |
|---|---|
| read | `nmrglue.bruker.read`, big-endian from BYTORDA |
| group delay | digital-filter group delay removed (72 complex points; FID max is exactly at pt 72) |
| apodize | exponential, LB = 0.3 Hz |
| zero-fill | 16312 → 65536 (0.107 Hz/pt), first point ×0.5 |
| FT | complex FT + fftshift + reverse |
| **phase** | **p0 = −80.1°, p1 = −48.3°** |
| **baseline** | Whittaker (2nd-derivative-penalised) fit through signal-free points only |
| reference | DSS singlet found at +0.0427 ppm → axis shifted so **DSS = 0.000 ppm** |

Notes on the two tricky bits:

* **Phase.** Automatic ACME/entropy routines failed badly here because the spectrum sits on a rolling baseline of the same magnitude as the small peaks (so "minimise negative area" is degenerate). Diagnosing by hand showed the *imaginary* channel was clean absorption and the *real* channel pure dispersion → ≈ −90° zero-order error. I then fitted complex Lorentzians (amplitude, position, width, shared phase, polynomial baseline) to three well-isolated lines spread across the spectrum — 7.26, 5.37 and 0.00 ppm — giving correction phases −95.9°, −100.9°, −120.4° at fractional positions x = 0.313/0.449/0.832. These are linear in x to <1.5° → p0 = −80.1°, p1 = −48.3°. Fit residuals were 0.24–0.27 % of peak height.
* **Baseline.** There is a very large, broad rolling distortion (presat + filter roll-off) reaching ~1 % of the tallest peak, i.e. *bigger than most real peaks*. I masked all signal regions (plus the HDO/presat hole at 4.44–4.95 and the filter roll-off edges) and fitted a stiff baseline only through the remaining points; afterwards the residual baseline is at the noise level (σ = 667, vs. tallest peak S/N ≈ 58 000).

## Spectrum

Full figure written to **`spectrum_final.png`** (full view, zoomed aliphatic region with integration windows shaded, plus 12 expansion panels). Text version of the overview:

```
 sqrt-intensity,  8.0 ppm (left) -> -0.6 ppm (right)
                                                                                              *
                                                                                              |
                                                                                              |
                                                                                              |
                                                                                              |
                                                                                              |
                                                                                              |
                                                                                              |
                                                                                              |
                                                                                              |  *
                                                                                              |  |    *
                                                                                              |  | *  |
                                                                                              |  | |* |
                                                                                              |  | || |
                                                                                             *|  | || |
                                                                                *            ||  | || |
                                                                               *|     *  *   ||**| || |
                                                                               ||     |  |** |||||*|| |
                                     **                                        ||   * |  |||*|||||||| |
            *                        ||                                        ||  *|*|* |||||||||||| |
            |                        ||                                        ||* ||||| |||||||||||| |        *
           *|                        ||         **                            *|||*|||||*||||||||||||*|**      |
  *********||************************||*********||****************************|||||||||||||||||||||||||||******|********
  8-------------7------------6-------------5-------------4-------------3------------2-------------1-------------0-------
```

All real intensity is in **0.5–2.6 ppm** (≈ 76 H), plus a trace singlet at 7.26, a small olefinic doublet at 5.37, residual HDO at ~4.6, and the DSS reference at 0.00. There is **nothing** between 2.6 and 4.4 ppm (max 9σ) — no CH–O/CH–N protons at all.

## Peak table

Integrals normalised so the cleanly resolved CH₃ doublet at 0.916 ppm = 3.00 H (1 H = 28 767 area units). Multiplicity/J from measured line spacings (digital resolution 0.107 Hz/pt).

| # | δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) | note |
|---|---|---|---|---|---|---|
| 1 | 7.263 | 7.239 – 7.287 | s | – | 0.10 | impurity, FWHM 1.7 Hz |
| 2 | 5.371 | 5.327 – 5.439 | d | 4.4 | 0.90 | olefinic; lines 5.366/5.375 |
| 3 | 2.542 | 2.512 – 2.562 | m | – | 0.01 | trace |
| 4 | 2.313 | 2.290 – 2.377 | t (overlapped) | 7.2 | 1.94 | upfield line buried under #5 |
| 5 | 2.263 | 2.212 – 2.290 | t | 7.5 | 2.07 | 2.248/2.264/2.279, ~1:2:1 |
| 6 | 2.125 | 2.105 – 2.142 | m | – | 0.02 | trace |
| 7 | 1.986 | 1.912 – 2.059 | m | – | 1.99 | lines 1.949/1.988/1.996/2.015/2.021 |
| 8 | 1.842 | 1.766 – 1.912 | m | – | 3.08 | |
| 9 | 1.713 | 1.669 – 1.766 | m (broad) | – | 0.26 | |
| 10 | 1.535 | 1.401 – 1.669 | m | – | 9.72 | dense, unresolvable envelope |
| 11 | 1.346 | 1.312 – 1.401 | m | – | 3.99 | |
| 12 | 1.253 | 1.208 – 1.312 | br s | – | 25.21 | bulk (CH₂)ₙ, FWHM 4.1 Hz |
| 13 | 1.124 | 1.040 – 1.208 | m | – | 7.22 | |
| 14 | 1.003 | 0.937 – 1.040 | m (+ sharp line 1.019) | – | 5.88 | |
| 15 | 0.916 | 0.900 – 0.937 | d | 6.5 | 3.01 | 0.908/0.921 |
| 16 | 0.866 | 0.760 – 0.900 | 3 overlapping d | 6.5, 6.6, 6.7 | 8.02 | centres 0.862 / 0.866 / 0.886 |
| 17 | 0.677 | 0.593 – 0.760 | s | – | 2.86 | CH₃ singlet, FWHM 2.6 Hz |
| 18 | 0.539 | 0.513 – 0.563 | m | – | 0.03 | trace |
| 19 | 0.000 | −0.030 – 0.019 | s | – | 0.07 | DSS reference (9 H, dilute) |

Excluded: 4.48–4.66 ppm residual HDO (partly saturated by the presat pulse — its integral, 0.16 on this scale, is not quantitative).

Structural read-out, for what it's worth: four CH₃ doublets (J ≈ 6.5–6.7 Hz) at 0.86–0.92, a CH₃ singlet at 0.677, a ~25 H bulk-methylene envelope at 1.25, and two 2 H α-carbonyl triplets (J ≈ 7.5, 7.2) at 2.26/2.31 — i.e. a branched long-chain carboxylate (~76 H total), with trace aromatic/olefinic impurities.

```json
{"peaks": [{"shift": 7.263, "range": [7.239, 7.287], "mult": "s", "J": [], "integral": 0.10}, {"shift": 5.371, "range": [5.327, 5.439], "mult": "d", "J": [4.4], "integral": 0.90}, {"shift": 2.542, "range": [2.512, 2.562], "mult": "m", "J": [], "integral": 0.01}, {"shift": 2.313, "range": [2.290, 2.377], "mult": "t", "J": [7.2], "integral": 1.94}, {"shift": 2.263, "range": [2.212, 2.290], "mult": "t", "J": [7.5], "integral": 2.07}, {"shift": 2.125, "range": [2.105, 2.142], "mult": "m", "J": [], "integral": 0.02}, {"shift": 1.986, "range": [1.912, 2.059], "mult": "m", "J": [], "integral": 1.99}, {"shift": 1.842, "range": [1.766, 1.912], "mult": "m", "J": [], "integral": 3.08}, {"shift": 1.713, "range": [1.669, 1.766], "mult": "m", "J": [], "integral": 0.26}, {"shift": 1.535, "range": [1.401, 1.669], "mult": "m", "J": [], "integral": 9.72}, {"shift": 1.346, "range": [1.312, 1.401], "mult": "m", "J": [], "integral": 3.99}, {"shift": 1.253, "range": [1.208, 1.312], "mult": "br s", "J": [], "integral": 25.21}, {"shift": 1.124, "range": [1.040, 1.208], "mult": "m", "J": [], "integral": 7.22}, {"shift": 1.003, "range": [0.937, 1.040], "mult": "m", "J": [], "integral": 5.88}, {"shift": 0.916, "range": [0.900, 0.937], "mult": "d", "J": [6.5], "integral": 3.01}, {"shift": 0.866, "range": [0.760, 0.900], "mult": "m", "J": [6.5, 6.6, 6.7], "integral": 8.02}, {"shift": 0.677, "range": [0.593, 0.760], "mult": "s", "J": [], "integral": 2.86}, {"shift": 0.539, "range": [0.513, 0.563], "mult": "m", "J": [], "integral": 0.03}, {"shift": 0.000, "range": [-0.030, 0.019], "mult": "s", "J": [], "integral": 0.07}]}
```