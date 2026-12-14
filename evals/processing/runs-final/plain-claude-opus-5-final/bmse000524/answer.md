## Processing

**Acquisition (from `acqus`)**: 499.84 MHz ¹H, `zgpr` (water presaturation), D₂O, 300 K, TD = 32768 (16384 complex), SW = 7002.80 Hz (14.01 ppm), O1 = 2349.75 Hz (centre 4.701 ppm), NS = 4, D1 = 1 s.

**Pipeline**

| step | what I did |
|---|---|
| digital filter | group delay = 70.167 pts (DECIM 24 / DSPFVS 12) removed as an exact first‑order phase **after** FT (no points thrown away) |
| window | exponential, LB = 0.3 Hz |
| zero‑fill / FT | 16 k → 64 k complex, FT, reverse |
| phase | PH0 = **−138.5°**, PH1 = **0°**. Found by minimising the antisymmetric part of 7 isolated lines (0.07 → 7.87 ppm); all gave −138 ± 2°, so no first‑order term is needed |
| baseline | automatic signal‑free‑point detection (local σ < 2.5 × noise) + cubic smoothing‑spline subtraction; residual baseline is flat to ±1 × noise everywhere |
| referencing | the sharp TMS‑type singlet (DSS‑d₆ internal standard) set to 0.000 ppm → axis shifted by −0.075 ppm (SR = +37.3 Hz). Raw/uncalibrated shifts are 0.075 ppm higher |

Quality: noise rms ≈ 0.7 (a.u. ×10³), S/N of the 3.895 line ≈ 3700; FWHM = 3.5–3.7 Hz (analyte), 1.4 Hz (DSS).

**Spectrum → `spectrum.png`** (full 8.6 → −0.6 ppm trace with the integrated regions shaded in orange, plus zoom panels of each multiplet).

## Peaks

Integrals are areas over the shaded windows, normalised so one aromatic H = 1.00.

| δ (ppm) | range (ppm) | mult. | J (Hz) | integral |
|---|---|---|---|---|
| 7.786 | 7.751–7.820 | d (unresolved dd) | 7.50 (+ ~1) | 1.03 (1H) |
| 7.539 | 7.504–7.573 | d (unresolved dd) | 7.39 (+ ~1) | 0.95 (1H) |
| 7.370 | 7.334–7.415 | t | 7.2 (6.98 / 7.38) | 0.95 (1H) |
| 7.296 | 7.255–7.334 | td | 7.39, 1.00 | 1.06 (1H) |
| 3.895 | 3.845–3.945 | s | – | 1.55 (→ 2H, see note) |
| *7.234* | 7.225–7.243 | s (impurity) | – | 0.10 |
| *7.735* | 7.725–7.747 | m (impurity) | – | 0.05 |
| *3.044* | 3.020–3.067 | t (impurity) | 7.06 | 0.04 |
| *2.129* | 2.093–2.165 | quint (impurity) | 7.31 | 0.02 |
| *1.514* | 1.500–1.527 | s (impurity) | – | 0.11 |
| *1.251* | 1.240–1.263 | s (impurity) | – | 0.02 |
| *0.000* | −0.020–0.020 | s (DSS‑d₆ ref) | – | 0.08 |

**Notes**

- The four aromatic signals (d, d, t, t, all J ≈ 7.4 Hz, 1:1:1:1) are one 4‑spin **ortho‑disubstituted benzene**: the two triplets are clearly mutually coupled (strong "roofing", J/Δν ≈ 0.2, which is also why their line spacings are unequal, 6.98 vs 7.38 Hz). The ~1 Hz meta coupling is only resolved in the 7.296 multiplet; elsewhere it is buried in the 3.5 Hz linewidth.
- The 3.895 singlet integrates to **1.55**, not 2.00. Its area is the most reliable number in the set (isolated, huge S/N), so this is almost certainly **partial saturation by the water presaturation pulse** (it is only 365 Hz from the irradiated HDO line); chemically it should be a 2H CH₂ singlet. Don't read the 1.55 as a real proton count.
- Minor lines (3–10 %) are impurities/reference; the 1.51 and 7.23 singlets are much narrower (1.4–1.6 Hz) than the analyte lines, i.e. a different species.

```json
{"peaks": [{"shift": 7.786, "range": [7.751, 7.820], "mult": "d", "J": [7.50], "integral": 1.03}, {"shift": 7.539, "range": [7.504, 7.573], "mult": "d", "J": [7.39], "integral": 0.95}, {"shift": 7.370, "range": [7.334, 7.415], "mult": "t", "J": [7.2], "integral": 0.95}, {"shift": 7.296, "range": [7.255, 7.334], "mult": "td", "J": [7.39, 1.00], "integral": 1.06}, {"shift": 3.895, "range": [3.845, 3.945], "mult": "s", "J": [], "integral": 1.55}, {"shift": 7.234, "range": [7.225, 7.243], "mult": "s", "J": [], "integral": 0.10}, {"shift": 7.735, "range": [7.725, 7.747], "mult": "m", "J": [], "integral": 0.05}, {"shift": 3.044, "range": [3.020, 3.067], "mult": "t", "J": [7.06], "integral": 0.04}, {"shift": 2.129, "range": [2.093, 2.165], "mult": "quint", "J": [7.31], "integral": 0.02}, {"shift": 1.514, "range": [1.500, 1.527], "mult": "s", "J": [], "integral": 0.11}, {"shift": 1.251, "range": [1.240, 1.263], "mult": "s", "J": [], "integral": 0.02}, {"shift": 0.000, "range": [-0.020, 0.020], "mult": "s", "J": [], "integral": 0.08}]}
```