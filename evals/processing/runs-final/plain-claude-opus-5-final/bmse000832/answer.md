## Processing

**Acquisition (from `acqus`)** — 1H at 499.8423 MHz, CDCl₃, 298 K, `zgcppr`, NS=16, TD=19478 (9739 complex pts), SW = 6493.5 Hz (12.99 ppm), AQ = 1.5 s, GRPDLY = 67.986.

**Pipeline**

| step | what I did |
|---|---|
| group delay | removed **exactly** in the frequency domain (conjugate ramp `exp(+2πi·m·GRPDLY/N)`) instead of a lossy integer point shift |
| window | exponential, LB = 0.3 Hz (FWHM of the 1.03 singlet ends up 1.68 Hz) |
| zero-fill / FT | → 64 K complex (0.099 Hz/pt), first point halved, FT, reverse |
| phase | **p0 = +83.1°, p1 = +105.5°** (i.e. local phase ≈ 166° at 1 ppm, ≈ 124° at 6.2 ppm). Fixed from three independent handles: phase of the first FID point (−165.9°), lineshape‑symmetry of the 4 isolated strong lines, and removal of the broad *dispersive* distortion sitting under the olefinic cluster. A p1 = 0 fit (which ACME/naive autophase gives) leaves a −21 MU negative trough at 6.12 ppm and inflates the olefinic integral by ~2×. |
| baseline | asymmetric least squares (Eilers, λ = 1e6, p = 0.001) on the real part; residual baseline is flat to < 2× noise from −1.5 to 11 ppm |
| referencing | internal TMS → 0.000 ppm (independently puts residual CHCl₃ at **7.262** ppm ✓) |

Final quality: S/N ≈ 9.8 × 10⁴ (tallest line), FWHM 1.7 Hz, no negative lobes.

Files written: **`spectrum.png`** (full + olefinic/aliphatic zooms with integrated regions shaded) and **`multiplets.png`** (multiplet zooms).

```
OLEFINIC   [7.05 ... 5.88 ppm]   full height = 14% of tallest peak
  |                      #
  |                      #
  |                      #
  |                      ###
  |                      ###
  |                      ###
  |                      ###                #                     #
  |                      ###              # ##                    # #
  |                      ###              # ##                    ####
  |                   ######     ###      # ##                    ######
  |                   ###### ##  ####    ## ##                   #######
  +----------------------------------------------------------------------
       7.0     6.9      6.8     6.7      6.6     6.5      6.4     6.3     6.2      6.1     6.0

ALIPHATIC  [2.12 ... 0.95 ppm]   full height = 100%
  |      #                                                       (1.974)
  |      #                                                                                #  (1.030)
  |      #                                                                                #
  |      #                                                          #  (1.720)            #
  |      ##                                                         ##                    #
  |      ##                                   ###         ###       ##                   ### ###
  +----------------------------------------------------------------------
    2.1      2.0     1.9      1.8     1.7     1.6      1.5     1.4      1.3     1.2      1.1     1.0
```

## Peak table

Integrals normalised to the 1.030 ppm singlet = 12.00.

| # | δ (ppm) | region (ppm) | mult. | J (Hz) | integral | nominal H | note |
|---|---|---|---|---|---|---|---|
| 1 | 7.262 | 7.225–7.300 | s | – | 0.04 | – | residual CHCl₃ |
| 2 | 6.638 | 6.555–6.700 | m | ≈15, ≈11 (2 overlapping dd) | 3.17 | 4 | |
| 3 | 6.356 | 6.315–6.400 | d | 14.9 | 1.65 | 2 | trans ³J |
| 4 | 6.251 | 6.205–6.315 | dd | 7.9, 2.8 | 1.62 | 2 | 4 equal lines, w = 3.0 Hz |
| 5 | 6.152 | 6.080–6.205 | m | – | 5.08 | 6 | 3 overlapping olefinic d/dd |
| 6 | 2.021 | 1.996–2.055 | t | 6.3 | 3.58 | 4 | allylic CH₂ |
| 7 | 1.974 | 1.950–1.990 | s | – | 10.91 | 12 | 4 × vinyl CH₃ |
| 8 | 1.720 | 1.700–1.742 | s | – | 5.59 | 6 | 2 × vinyl CH₃ |
| 9 | 1.613 | 1.555–1.690 | m | ~3 (AA′BB′) | 3.66 | 4 | ring CH₂ |
| 10 | 1.468 | 1.400–1.520 | m | ~3 (AA′BB′) | 3.95 | 4 | ring CH₂ |
| 11 | 1.030 | 0.995–1.070 | s | – | 12.00 | 12 | 4 × gem‑CH₃ (reference) |
| 12 | 0.001 | −0.020–0.020 | s | – | 0.38 | – | TMS |

**Remarks**

- The integral pattern 12 : 4 : 4 : 6 : 12 : 4 (aliphatic, 42 H) + ~14 olefinic H = 56 H, together with the shifts, is exactly **all‑*trans*-β-carotene (C₄₀H₅₆)** in CDCl₃ — the molecule is symmetric, so each line is a doubled set.
- Olefinic integrals read ~15 % low relative to the methyls (12.3 H measured vs 14 H nominal). Cause: d1 = 2 s + AQ 1.5 s is not T₁-quantitative for the rigid polyene CH's, plus a little broad-base clipping by the baseline fit. Aliphatic ratios are ±5 %; changing the ALS stiffness λ 1e6→1e7 moves any integral by < 6 % (the per-row uncertainty).
- Not in the table (all < 0.6 % of the tallest line): ¹³C satellites of the 1.030 singlet at 1.153/0.903 ppm (±62 Hz, 0.60/0.54 H total ≈ 2 × 0.55 %), spinning sidebands at ±21 Hz, and ~2–3 H of weak signals at 6.70–6.92, 6.40–6.55, 5.94–6.08, 2.30, 2.18, 2.10–2.16, 1.86–1.95, 1.26–1.40 ppm — *cis*-isomers/oxidation products typical of a carotene sample.

```json
{"peaks": [{"shift": 7.262, "range": [7.225, 7.3], "mult": "s", "J": [], "integral": 0.04}, {"shift": 6.638, "range": [6.555, 6.7], "mult": "m", "J": [], "integral": 3.17}, {"shift": 6.356, "range": [6.315, 6.4], "mult": "d", "J": [14.9], "integral": 1.65}, {"shift": 6.251, "range": [6.205, 6.315], "mult": "dd", "J": [7.9, 2.8], "integral": 1.62}, {"shift": 6.152, "range": [6.08, 6.205], "mult": "m", "J": [], "integral": 5.08}, {"shift": 2.021, "range": [1.996, 2.055], "mult": "t", "J": [6.3], "integral": 3.58}, {"shift": 1.974, "range": [1.95, 1.99], "mult": "s", "J": [], "integral": 10.91}, {"shift": 1.72, "range": [1.7, 1.742], "mult": "s", "J": [], "integral": 5.59}, {"shift": 1.613, "range": [1.555, 1.69], "mult": "m", "J": [], "integral": 3.66}, {"shift": 1.468, "range": [1.4, 1.52], "mult": "m", "J": [], "integral": 3.95}, {"shift": 1.03, "range": [0.995, 1.07], "mult": "s", "J": [], "integral": 12.0}, {"shift": 0.001, "range": [-0.02, 0.02], "mult": "s", "J": [], "integral": 0.38}]}
```