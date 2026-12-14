## Processing

From `acqus`: 500 MHz (SFO1 = 499.8424 MHz), SW = 8012.8 Hz (16.03 ppm), TD = 32768 (16384 complex), AQ = 2.04 s, `zgcppr` (presat at O1 → 4.750 ppm), NS = 8, GRPDLY = 67.98.

Pipeline actually applied:

| step | what I did |
|---|---|
| apodisation | exponential, LB = 0.3 Hz (lines are only ~1.0–1.5 Hz wide, so minimal broadening) |
| zero-fill / FT | 16 k → 64 k, complex FT |
| digital-filter | group-delay removed as a post-FT phase ramp (exp(2πi·GRPDLY·k/N)) — no points discarded |
| phasing | PH0 = −139.1°, PH1 = −181.1°. Not an auto-ACME guess: I fit a complex-Lorentzian (absorption+dispersion) to 6 isolated lines spanning 2.2–9.5 ppm and did a weighted linear fit of the extracted phase vs. frequency (residuals ±3.5°) |
| baseline | cubic smoothing spline (100 knots) through signal-free points (8σ mask, dilated); residual offsets in blank windows now ≤0.1 σ |
| axis | from SFO1/BF1/O1 (carrier = 4.750 ppm). **No TMS and no solvent line is present** (water was presaturated), so the axis is the instrument's, ±~0.01 ppm |

Quality: noise σ = 5.6×10³, tallest line 8.9×10⁸ → **S/N ≈ 1.6×10⁵**; linewidths 1.0–1.5 Hz (sharp set) and 2–4 Hz (broad set). Because the FID is only ~0.2 % decayed at 2 s, strong sharp lines carry ~0.3 % sinc wiggles (visible around 9.473) — harmless for integration.

**Plots:** `spectrum.png` (full spectrum + ×25 vertical zoom with the integral regions shaded/numbered) and `zooms.png` (12 expansions). The spectrum is almost entirely aromatic/olefinic: three very sharp 1:1:1 lines at 8.468 (d), 8.261 (d), 8.026 (s); four broader ~2-proton multiplet envelopes at 8.39, 8.07, 7.69, 7.44; 1-proton multiplets at 7.59, 7.038 (clean 8-line ddd), 6.074; sharp singlets at 9.473, 3.606, 2.195; nothing between 0–2.1 ppm or at 7.26 (no CHCl₃).

## Peak table

Integrals are **relative** (the 7.588 multiplet = 1.00); they do *not* reduce to one self-consistent set of small integers, so the sample looks like >1 component (a sharp 1:1:1 set at 8.468/8.261/8.026, plus a broader-line set giving ≈2:2:2:2:1:1:1:1). Σ = 23.1.

| # | δ (ppm) | range (ppm) | mult. | J (Hz) | integral |
|---|---|---|---|---|---|
| 1 | 9.4727 | 9.455–9.492 | s | – | 0.21 |
| 2 | 8.4683 | 8.452–8.488 | d | 5.9 | 3.13 |
| 3 | 8.391 | 8.326–8.436 | m (9 lines, main Δ 9.0) | – | 2.07 |
| 4 | 8.2614 | 8.240–8.284 | d | 7.3 | 3.13 |
| 5 | 8.117 | 8.106–8.132 | m (minor) | – | 0.11 |
| 6 | 8.065 | 8.034–8.106 | m (7-line comb, Δ ≈ 5–6) | – | 2.00 |
| 7 | 8.0256 | 7.999–8.034 | s (on an overlapping m) | – | 3.73 |
| 8 | 7.981 | 7.947–7.999 | m | – | 0.40 |
| 9 | 7.8138 | 7.805–7.825 | s (minor) | – | 0.04 |
| 10 | 7.694 | 7.655–7.736 | m (Δ ≈ 2.5–5) | – | 2.03 |
| 11 | 7.633 | 7.612–7.660 | m (minor) | – | 0.09 |
| 12 | 7.588 | 7.548–7.612 | m (Δ ≈ 3.5) | – | 1.00 |
| 13 | 7.441 | 7.380–7.504 | m (≥17 lines, Δ ≈ 3) | – | 2.13 |
| 14 | 7.0381 | 6.985–7.085 | ddd (all 8 lines resolved, equal) | 14.6, 13.0, 4.0 | 1.06 |
| 15 | 6.0739 | 6.030–6.115 | dt (app.; outer lines intensity-distorted) | 12.6, 7.2 | 0.91 |
| 16 | 3.6057 | 3.590–3.620 | s | – | 0.95 |
| 17 | 2.1953 | 2.185–2.205 | s | – | 0.10 |

Notes: (i) region 7 — deconvolution gives ≈3.35 for the sharp 8.0256 singlet and ≈0.38 for the multiplet underneath it; (ii) regions 3, 6, 10, 12, 13 are overlapping/second-order aromatic envelopes — the quoted spacings are apparent line spacings, not true J's; (iii) weak symmetric pairs (~0.3–0.6 % each) flank the sharp singlets (3.783/3.434 about 3.606; 2.407/1.989 about 2.195; 8.157/7.898 about 8.026) — satellite/sideband-type features, excluded from the table.

```json
{"peaks": [{"shift": 9.4727, "range": [9.455, 9.492], "mult": "s", "J": [], "integral": 0.21}, {"shift": 8.4683, "range": [8.452, 8.488], "mult": "d", "J": [5.9], "integral": 3.13}, {"shift": 8.391, "range": [8.326, 8.436], "mult": "m", "J": [], "integral": 2.07}, {"shift": 8.2614, "range": [8.240, 8.284], "mult": "d", "J": [7.3], "integral": 3.13}, {"shift": 8.117, "range": [8.106, 8.132], "mult": "m", "J": [], "integral": 0.11}, {"shift": 8.065, "range": [8.034, 8.106], "mult": "m", "J": [], "integral": 2.00}, {"shift": 8.0256, "range": [7.999, 8.034], "mult": "s", "J": [], "integral": 3.73}, {"shift": 7.981, "range": [7.947, 7.999], "mult": "m", "J": [], "integral": 0.40}, {"shift": 7.8138, "range": [7.805, 7.825], "mult": "s", "J": [], "integral": 0.04}, {"shift": 7.694, "range": [7.655, 7.736], "mult": "m", "J": [], "integral": 2.03}, {"shift": 7.633, "range": [7.612, 7.660], "mult": "m", "J": [], "integral": 0.09}, {"shift": 7.588, "range": [7.548, 7.612], "mult": "m", "J": [], "integral": 1.00}, {"shift": 7.441, "range": [7.380, 7.504], "mult": "m", "J": [], "integral": 2.13}, {"shift": 7.0381, "range": [6.985, 7.085], "mult": "ddd", "J": [14.6, 13.0, 4.0], "integral": 1.06}, {"shift": 6.0739, "range": [6.030, 6.115], "mult": "dt", "J": [12.6, 7.2], "integral": 0.91}, {"shift": 3.6057, "range": [3.590, 3.620], "mult": "s", "J": [], "integral": 0.95}, {"shift": 2.1953, "range": [2.185, 2.205], "mult": "s", "J": [], "integral": 0.10}]}
```