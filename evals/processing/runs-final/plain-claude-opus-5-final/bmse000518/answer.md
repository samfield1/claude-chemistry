## Processing

| step | what I did |
|---|---|
| read | Bruker `fid` + `acqus`: 1H, 500 MHz (SFO1 = 499.84235 MHz), SW = 7002.8 Hz (14.01 ppm), TD = 32768 (16384 complex), D₂O, `zgpr` (water presat at 4.70 ppm), NS = 4 |
| digital filter | DSPFVS 12 / DECIM 24 → GRPDLY = 70.167 pts removed (leaves only a 0.17‑pt residual, i.e. ≈ −60° of p1) |
| window / zero-fill / FT | exponential LB = 0.3 Hz, 16384 → 65536, complex FT, spectrum reversed |
| phase | fitted complex Lorentzians to 6 isolated lines, got the local phase of each, then a linear fit φ(ν) → **p0 = −67.6°, p1 = −49.1°** (fit residuals < 1.4°, so no dispersive wings left) |
| baseline | peak-masked (4σ, dilated) window-median control points + cubic spline. Blank-region mean is now 0 ± 30 counts, noise σ = 663 (peak/noise = 15 900) |
| reference | sharp internal reference singlet set to 0.000 ppm (−0.0415 ppm applied) |

Plots written: **`spectrum_overview.png`** (FID, full spectrum with shaded integral regions, 4 zoom panels) and **`spectrum_zoom.png`** (full scale + ×35 vertical zoom). Text preview:

```
  sqrt-intensity scale
                                                                          |
                                                                          |      (2.589)
                                                                          |
         |    ||                                                          |
         |    ||                                                          |
         |    || |                                                        |           |
         |    || |                                                       ||           |          |
        ||    || |                                                      ||||          |   |      |
       ||| |||||||                                                      |||| |        |   |    | ||
  ______________________________________________________________________________________________________
        ^           ^           ^           ^            ^           ^           ^           ^           ^
        8           7           6           5            4           3           2           1           0   ppm
```

## Peak table

| # | δ (ppm) | region (ppm) | mult | J (Hz) | integral (H) | FWHM |
|---|---|---|---|---|---|---|
| 1 | 7.895 | 7.840–7.945 | d (AA′ of AA′BB′) | 8.5 | 2.00 (ref) | 2.2 Hz |
| 2 | 7.438 | 7.385–7.490 | d (BB′) | 8.5 | 1.90 | 2.2 Hz |
| 3 | 7.263 | 7.243–7.283 | s | – | 0.24 | 1.7 Hz |
| 4 | 2.589 | 2.549–2.629 | s | – | 3.52 | 1.7 Hz |
| 5 | 1.590 | 1.555–1.625 | s | – | 0.26 | 1.8 Hz |
| 6 | 1.255 | 1.230–1.280 | s (br) | – | 0.04 | 4.1 Hz |
| 7 | 0.000 | −0.025–0.025 | s | – | 0.17 | 1.8 Hz (chem-shift reference) |

Notes
- Peaks 1/2 + 4 are the major component: a *para*-disubstituted ring (2H + 2H, apparent doublets of an AA′BB′, J = 8.55 Hz) plus an acetyl/aryl-CH₃-type singlet at 2.589. Expected 2:2:3; the CH₃ measures 3.5 H because the relaxation delay is short (D1 = 1 s, AQ = 2.3 s) so the aromatic CH's are partially saturated — integrals are therefore only semi-quantitative.
- The "humps" at 8.06/7.74, 7.60/7.28 and 2.71/2.46 are **¹³C satellites** (0.55 % each; ¹J_CH = 163 Hz aromatic, 126 Hz methyl), deliberately left outside the integration windows. One of them (7.275) partly overlaps peak 3, so 0.24 H is a slight over-estimate.
- Peaks 3, 5, 6 (and traces at 2.34, 0.88 < 0.02 H) are minor impurities. Residual HDO at 4.70 is presaturated.

```json
{"peaks": [{"shift": 7.895, "range": [7.840, 7.945], "mult": "d", "J": [8.5], "integral": 2.00}, {"shift": 7.438, "range": [7.385, 7.490], "mult": "d", "J": [8.5], "integral": 1.90}, {"shift": 7.263, "range": [7.243, 7.283], "mult": "s", "J": [], "integral": 0.24}, {"shift": 2.589, "range": [2.549, 2.629], "mult": "s", "J": [], "integral": 3.52}, {"shift": 1.590, "range": [1.555, 1.625], "mult": "s", "J": [], "integral": 0.26}, {"shift": 1.255, "range": [1.230, 1.280], "mult": "s", "J": [], "integral": 0.04}, {"shift": 0.000, "range": [-0.025, 0.025], "mult": "s", "J": [], "integral": 0.17}]}
```