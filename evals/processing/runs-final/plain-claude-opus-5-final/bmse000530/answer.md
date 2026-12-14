## Processing

| step | what I did |
|---|---|
| read | Bruker `fid`/`acqus`: TD 32768 (16 384 complex), SW 7002.80 Hz (14.01 ppm), SFO1 499.84235 MHz, BF1 499.84 MHz, `zgpr` (water presat), D2O, 300 K, NS 4, D1 = 1 s, AQ = 2.33 s |
| group delay | DSPFVS 12 / DECIM 24 → removed the 72-point digital-filter delay |
| window / ZF / FT | exponential, LB = 0.5 Hz; zero-fill 16k → 64k; complex FT, reversed to Bruker ppm convention |
| phase | `acme` autophase failed (left dispersive tails on every line). Instead I fitted complex Lorentzians to 7 isolated narrow singlets and regressed their phases vs. frequency → **p0 = −86.4°, p1 = −51.9°** (residual phase ≤ 2° across the whole spectrum; DSS line now symmetric: 4749 vs 4771 at ±1 pt) |
| baseline | signal mask (4σ, dilated) + water region excluded → piecewise medians → smoothed → subtracted. Residual offsets ≤ 0.5σ in all signal-free windows (8–9, 5.5–6, 3.5–4.5 ppm) |
| referencing | DSS methyl singlet → **0.000 ppm** (it is genuinely a Si–CH₃: its ¹³C satellites sit at ±59.1 Hz, ¹J_CH = 118 Hz). The presat/carrier then lands at 4.63 ppm |
| quality | linewidth 1.9 Hz (DSS), noise σ = 2.6e3, best S/N ≈ 8600:1, water fully suppressed (flat 4.3–5.0 ppm) |

Plot written to **`spectrum_bmse000530.png`** (full spectrum + ×8 vertical zoom of 0.9–2.1 ppm + three insets of the major multiplets). Text preview:

```
full spectrum (peak-max binned, linear scale)
                                                                                           -
                                                                                           |
                                                                                           |
                                                                                           |
                                                                                           |
                                                                                           |
                                                                                           |
                                                                                           |
                                                                                           |
                                                                                           |
                                                                                           |
                                                                                           |
                                                                                           |
                                                                                           |
                                                            -          -                   |
                                                            |          |                   |
            -                                               |          |                   |
            |                                               |          |                   |
            |                                               |          |                   |
------------|-----------------------------------------------|----------|-------------------|----
  ^          ^          ^          ^          ^          ^          ^           ^          ^
  8          7          6          5          4          3          2           1         -0   ppm
```
Three dominant multiplets: **7.07 / 2.77 / 1.79 ppm**, plus the DSS reference at 0.00. Nothing at all between 3.0 and 5.0 ppm.

## Peak table

Integrals are normalised to the 7.07 ppm multiplet = 1.00 (raw areas, **not** T1-corrected).

| δ (ppm) | region (ppm) | mult. | J (Hz) | integral |
|---|---|---|---|---|
| 7.065 | 7.105–6.995 | m (AA′BB′, 6 lines, 2nd order) | app. 4.3 / 5.0 / 4.1 | 1.00 |
| 7.685 | 7.700–7.670 | s | – | 0.005 |
| 7.412 | 7.436–7.388 | d | 7.9 | 0.007 |
| 7.233 | 7.252–7.212 | s | – | 0.034 |
| 7.205 | 7.212–7.185 | m | – | 0.012 |
| 6.972 | 6.995–6.950 | m | – | 0.016 |
| 2.766 | 2.815–2.725 | m (5 lines, ≈1:2:3:2:1) | app. 3.1 | 1.49 |
| 2.672 | 2.725–2.600 | m | – | 0.072 |
| 1.908 | 2.000–1.835 | m | – | 0.040 |
| 1.794 | 1.835–1.755 | m (5 lines, ≈1:2:3:2:1) | app. 3.2 | 1.42 |
| 1.664 | 1.735–1.600 | m | – | 0.060 |
| 1.517 | 1.535–1.500 | s | – | 0.039 |
| 1.256 | 1.345–1.215 | m | – | 0.047 |
| 0.000 | 0.025–(−0.025) | s (DSS internal ref., 9H) | – | 1.46 |

Notes on the multiplicities / integrals:

- **7.065**: deconvolution (common-width Lorentzians) gives lines at 3542.8, 3538.5, 3533.5, 3529.4, 3524.4, 3519.9 Hz (rel. 0.10 : 0.27 : 1.00 : 0.98 : 0.35 : 0.18), symmetric about 3531.4 Hz. That is a near-degenerate **AA′BB′** pattern — the quoted spacings are *apparent*, not true ortho couplings.
- **2.766 / 1.794**: both deconvolve into 5 symmetric lines with 3.1–3.2 Hz spacing and ~1:2:3:2:1 intensities, intrinsic linewidth 3.2–3.9 Hz (vs 1.9 Hz for DSS). These are second-order (A₂B₂-type) multiplets, so 3.2 Hz is a line spacing, not a first-order J.
- The three major signals come in the ratio **1.00 : 1.49 : 1.42**. Since D1 was only 1 s (TR = 3.3 s), the aromatic signal is partly saturated; T1-corrected this is consistent with **4H : 4H : 4H** of a benzo-fused cyclohexane (tetralin-type) framework — i.e. don't read the 1.00 as a true proton count.
- Everything with integral ≲ 0.07 is minor-component/impurity signal (the 1.22–1.35 and 1.60–1.74 humps look like an aliphatic-chain contaminant).

```json
{"peaks": [{"shift": 7.065, "range": [7.105, 6.995], "mult": "m", "J": [4.3, 5.0, 4.1], "integral": 1.0}, {"shift": 7.685, "range": [7.7, 7.67], "mult": "s", "J": [], "integral": 0.005}, {"shift": 7.412, "range": [7.436, 7.388], "mult": "d", "J": [7.9], "integral": 0.007}, {"shift": 7.233, "range": [7.252, 7.212], "mult": "s", "J": [], "integral": 0.034}, {"shift": 7.205, "range": [7.212, 7.185], "mult": "m", "J": [], "integral": 0.012}, {"shift": 6.972, "range": [6.995, 6.95], "mult": "m", "J": [], "integral": 0.016}, {"shift": 2.766, "range": [2.815, 2.725], "mult": "m", "J": [3.1], "integral": 1.488}, {"shift": 2.672, "range": [2.725, 2.6], "mult": "m", "J": [], "integral": 0.072}, {"shift": 1.908, "range": [2.0, 1.835], "mult": "m", "J": [], "integral": 0.04}, {"shift": 1.794, "range": [1.835, 1.755], "mult": "m", "J": [3.2], "integral": 1.415}, {"shift": 1.664, "range": [1.735, 1.6], "mult": "m", "J": [], "integral": 0.06}, {"shift": 1.517, "range": [1.535, 1.5], "mult": "s", "J": [], "integral": 0.039}, {"shift": 1.256, "range": [1.345, 1.215], "mult": "m", "J": [], "integral": 0.047}, {"shift": 0.0, "range": [0.025, -0.025], "mult": "s", "J": [], "integral": 1.455}]}
```