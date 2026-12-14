## Processing

| step | what I did |
|---|---|
| read | Bruker `fid` + `acqus`: TD = 32768 (16 384 complex), SW = 8012.8 Hz (16.03 ppm), SFO1 = 499.8424 MHz, solvent CD₃OD, NS = 8, `zgcppr` |
| digital filter | removed DQD group delay (GRPDLY = 67.98) |
| window | exponential, LB = 0.3 Hz (lines are ~1.5 Hz wide, so only light broadening) |
| zero-fill / FT | → 64 k points, 0.12 Hz/pt |
| phase | automated negative-area/entropy minimisation → **PHC0 = +257°, PHC1 = −174°** (the large PHC1 is the residual fractional group delay) |
| baseline | rolling 10th-percentile envelope, median+Gaussian smoothed, subtracted → residual offset 1.2×10⁴ vs. σ(noise) = 1.75×10⁴, i.e. flat to within the noise |
| reference | internal TMS apex set to 0.000 ppm (−0.018 ppm shift); cross-check: CD₃OD residual CHD₂ quintet lands at **3.312 ppm** (lit. 3.31) ✓ |

Spectrum written to **`spectrum.png`** (full 8.3 → −0.4 ppm trace + 5.7–7.8 ppm expansion with the integrated regions shaded and per-multiplet zooms). Inline preview:

```
  1H spectrum (sqrt intensity)   8.3 ppm  ->  -0.4 ppm
                                                            #    <- HDO 4.92
                                                            #
                                            #               #
                                            ##              #
                      #    #      ##        ##              #
            ##        #    #      ##        ##             ##
            ##        # #  #      ##        ##             ##          ##   <- CD3OD 3.31
            ##        # #  #      ##        ##             ##          ##            #  <- TMS
            ##        ###  ##     ##        ##             ###         ##            #
  ------------------------------------------------------------------------------------
       8          7          6          5          4          3     2     1        0
```

## Peak picking / multiplet analysis

Each multiplet was deconvoluted with Lorentzians (line widths 1.4–1.9 Hz) to get exact line positions; J from the fitted line spacings. Integrals are trapezoidal over the shaded windows, normalised so the six sample signals sum to 6 H (stable to <4 % when windows are widened 60 %).

| # | δ (ppm) | range (ppm) | mult. | J (Hz) | integral (H) |
|---|---------|-------------|-------|--------|--------------|
| 1 | 7.663 | 7.615–7.710 | d  | 15.9 | 1.01 |
| 2 | 7.103 | 7.088–7.118 | d  | 2.0 | 1.02 |
| 3 | 7.004 | 6.982–7.027 | dd | 8.2, 2.1 | 1.05 |
| 4 | 6.806 | 6.790–6.822 | d  | 8.2 | 0.93 |
| 5 | 6.383 | 6.352–6.415 | d  | 15.9 | 1.04 |
| 6 | 5.807 | 5.792–5.822 | s  | – | 0.95 |

Not from the analyte (excluded from the table/JSON): **HDO 4.925** (br s, 5.6 H-equiv.), **CD₃OD residual 3.312** (quintet, J ≈ 1.6 Hz), **TMS 0.000** (s). Only trace impurities (<1 % height) elsewhere, mainly 1.2–2.5 ppm.

**Reading the pattern:** δ 7.663/6.383 (AB, J = 15.9 Hz) is a *trans*-CH=CH; δ 7.103 (d, 2.0), 7.004 (dd, 8.2/2.1) and 6.806 (d, 8.2) are the classic 1,2,4-pattern of a 3,4-dioxygenated benzene ring — i.e. a caffeoyl / *trans*-cinnamoyl-type unit (6 H total, 1 H each), plus one isolated olefinic/methine singlet at 5.807. OH protons are invisible (CD₃OD exchange).

```json
{"peaks": [{"shift": 7.663, "range": [7.615, 7.710], "mult": "d", "J": [15.9], "integral": 1.01}, {"shift": 7.103, "range": [7.088, 7.118], "mult": "d", "J": [2.0], "integral": 1.02}, {"shift": 7.004, "range": [6.982, 7.027], "mult": "dd", "J": [8.2, 2.1], "integral": 1.05}, {"shift": 6.806, "range": [6.790, 6.822], "mult": "d", "J": [8.2], "integral": 0.93}, {"shift": 6.383, "range": [6.352, 6.415], "mult": "d", "J": [15.9], "integral": 1.04}, {"shift": 5.807, "range": [5.792, 5.822], "mult": "s", "J": [], "integral": 0.95}]}
```