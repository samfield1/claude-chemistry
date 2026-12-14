## Processing

**Acquisition (from `acqus`)** — 1H at 499.8424 MHz (11.7 T), DMSO‑*d*₆, TD = 32768 (16 384 complex), SW = 8012.8 Hz (16.03 ppm), O1 = 2374.12 Hz (centre 4.75 ppm), NS = 8, zgcppr, GRPDLY = 67.98.

**Pipeline**
1. Read FID, **remove Bruker digital‑filter group delay** (67.98 pts).
2. Exponential apodisation, LB = 0.5 Hz; first point ×0.5; zero‑fill 16 k → 64 k; FT, reverse.
3. **Phase**: optimised p0/p1 by minimising negative signal over a |S|‑mask, cross‑checked against the measured phase of isolated lines (TMS, 8.07, 3.40) → **p0 = +251.1°, p1 = −255.4°** (the big p1 is the leftover *fractional* group‑delay phase ramp). Residual negative intensity at peaks < 0.1 %.
4. **Baseline**: robust binned‑percentile anchors + reweighted smoothing spline (airPLS‑type). Empty regions are flat to ~1×10⁻⁴ of the tallest peak (noise σ = 4×10⁻⁵).
5. Referenced to **internal TMS = 0.000 ppm** (sanity check: DMSO‑*d*₅ quintet lands at 2.510 vs 2.50 lit.).

**Spectrum:** saved as `spectrum.png` (full 10 → −0.6 ppm trace plus zooms of the OH/NH₃⁺, aromatic, CH₂CH₂, H₂O, DMSO and TMS regions).

```
   OH NH3+                       d  d        H2O      CH2 CH2   DMSO       TMS
    |   |                        || ||        |        ||  ||     |         |
10  9   8   7   6   5   4   3   2   1   0  ppm   (all lines positive, flat baseline)
```

## Peak table

Integrals normalised so each aromatic CH = 1.00 H. Line positions were refined by Lorentzian fitting; *J* from fitted line separations (±0.1 Hz).

| δ (ppm) | range (ppm) | mult. | J (Hz) | integral (H) | assignment |
|---|---|---|---|---|---|
| 8.910 | 8.45–9.80 | br s (FWHM ≈ 66 Hz) | – | 2.00* | 2 × Ar‑O**H** |
| 8.071 | 7.20–8.45 | br s (FWHM ≈ 40 Hz) | – | 2.98* | N**H**₃⁺ |
| 6.685 | 6.655–6.715 | d | 7.95 | 0.99 | H‑5 |
| 6.633 | 6.605–6.655 | d | 2.08 | 0.98 | H‑2 |
| 6.476 | 6.440–6.520 | dd | 8.01, 2.13 | 1.00 | H‑6 |
| 3.403 | 3.33–3.48 | br s | – | 0.78 | H₂O (HDO) |
| 2.905 | 2.850–2.950 | t (app.) | 8.04 | 2.11 | C**H**₂N |
| 2.704 | 2.650–2.750 | t (app.) | 8.01 | 2.15 | ArC**H**₂ |
| 2.510 | 2.490–2.530 | quint | 1.70 | 0.28 | DMSO‑*d*₅ |
| 2.087 | 2.06–2.11 | s | – | 0.01 | acetone (trace) |
| 1.234 | 1.19–1.27 | s | – | 0.02 | impurity (trace) |
| 0.000 | −0.06–0.06 | s | – | 0.17 | TMS (reference) |

\* The two exchangeable signals have Lorentzian wings far wider than the integration window (and the baseline fit absorbs part of them), so their integrals are taken from a two‑Lorentzian deconvolution of the 6.9–10.2 ppm region (fit residual 0.26 % of max): 2.00 H and 2.98 H. Straight trapezoid integration over the quoted windows gives 1.59 H and 2.66 H.

**Notes**
- Sum of the compound resonances = 2 + 3 + 3 + 4 = **12 H**, and the pattern (d 8.0 / d 2.1 / dd 8.0, 2.1 on a 1,2,4‑trisubstituted ring, two phenol OH, ArCH₂CH₂NH₃⁺) identifies the sample as **dopamine hydrochloride** in DMSO‑*d*₆.
- The 2.905/2.704 pair is strictly the AA′BB′ pattern of the –CH₂CH₂– bridge (Δν/J ≈ 12.6). They read as triplets, *J* = 8.0 Hz, but are slightly second‑order: a weak extra inner line appears at 2.901 and the inner lines are displaced ~0.7 Hz from the first‑order positions. Report as "t (app.)" or "m" as you prefer.
- The NCH₂ lines are a little broader than the ArCH₂ lines (≈2.2–3.5 vs 2.5 Hz) from partially averaged ³J(NH₃⁺–CH₂) exchange.

```json
{"peaks": [{"shift": 8.910, "range": [8.45, 9.80], "mult": "br s", "J": [], "integral": 2.00}, {"shift": 8.071, "range": [7.20, 8.45], "mult": "br s", "J": [], "integral": 2.98}, {"shift": 6.685, "range": [6.655, 6.715], "mult": "d", "J": [7.95], "integral": 0.99}, {"shift": 6.633, "range": [6.605, 6.655], "mult": "d", "J": [2.08], "integral": 0.98}, {"shift": 6.476, "range": [6.440, 6.520], "mult": "dd", "J": [8.01, 2.13], "integral": 1.00}, {"shift": 3.403, "range": [3.33, 3.48], "mult": "br s", "J": [], "integral": 0.78}, {"shift": 2.905, "range": [2.850, 2.950], "mult": "t", "J": [8.04], "integral": 2.11}, {"shift": 2.704, "range": [2.650, 2.750], "mult": "t", "J": [8.01], "integral": 2.15}, {"shift": 2.510, "range": [2.490, 2.530], "mult": "quint", "J": [1.70], "integral": 0.28}, {"shift": 2.087, "range": [2.06, 2.11], "mult": "s", "J": [], "integral": 0.01}, {"shift": 1.234, "range": [1.19, 1.27], "mult": "s", "J": [], "integral": 0.02}, {"shift": 0.000, "range": [-0.06, 0.06], "mult": "s", "J": [], "integral": 0.17}]}
```