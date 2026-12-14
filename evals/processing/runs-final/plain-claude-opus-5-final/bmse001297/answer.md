I processed the FID end‑to‑end. Details and results below; the figure is saved as **`./spectrum.png`** (full spectrum + zoom panels on every multiplet).

## Processing

| step | what I did |
|---|---|
| acquisition | Bruker 1‑D, `zgcppr`, 499.8423 MHz (¹H), SW = 8012.8 Hz (16.03 ppm), TD = 32768 (16384 complex), AQ = 2.04 s, NS = 32, DMSO‑*d₆*, 298 K |
| digital filter | removed Bruker group delay (GRPDLY = 67.98) before FT |
| window / FT | exponential apodization LB = 0.3 Hz, zero‑fill to 64 k, complex FT (0.122 Hz/pt) |
| phase | linear fit of the measured phase at 9 isolated lines → **PH0 = −102.0°, PH1 = −168.5°**; after correction every peak top is ≥0.98 × its magnitude value (pure absorption, symmetric lines) |
| baseline | 7th‑order polynomial fitted to signal‑free points (max‑filter mask at 8σ, 78 % of points) and subtracted; residual baseline RMS ≈ noise (2.8 × 10⁵ vs 4.6 × 10⁹ tallest peak, S/N ≈ 2 × 10⁴) |
| referencing | TMS line set to 0.000 ppm (+0.0014 ppm shift); residual DMSO‑*d₅* quintet lands at 2.510, H₂O at 3.377 ✔ |
| J values | taken from a shared‑width Lorentzian deconvolution of each multiplet, cross‑checked against a resolution‑enhanced (Lorentz→Gauss, LB −1.5 Hz) transform. Line widths: 1.1 Hz (sharpest) to 2.8 Hz |
| integrals | numerical integration over the ranges below with a local linear baseline; normalized so that the seven 1‑proton signals average 1.00 (Lorentzian‑fit areas agree within 3 %) |

## Peak table

| δ (ppm) | range (ppm) | mult. | J (Hz) | integral (H) |
|---|---|---|---|---|
| 12.027 | 12.09 – 11.99 | s (sharp, fwhm 1.1 Hz) | – | 1.00 |
| 11.949 | 11.99 – 11.89 | s (sharp, fwhm 1.1 Hz) | – | 0.98 |
| 11.376 | 11.44 – 11.31 | s, br (fwhm 2.8 Hz) | – | 1.12 |
| 7.398 | 7.44 – 7.36 | d (lines broadened by a further ~1 Hz coupling) | 1.6 | 0.98 |
| 7.092 | 7.13 – 7.07 | dd | 1.7, 1.0 | 0.96 |
| 7.050 | 7.07 – 7.01 | d | 2.4 | 0.92 |
| 6.546 | 6.59 – 6.51 | d | 2.4 | 1.04 |
| 2.376 | 2.45 – 2.31 | s | – | 3.92 |

Notes
- 7.050/6.546 are a mutually coupled pair (J = 2.4 Hz, visible roof effect); 7.398/7.092 are a second pair (J = 1.7 Hz), with an extra ~1.0 Hz long‑range coupling resolved on 7.092.
- Integral pattern ≈ 7 × 1H + 1 × 4H (the 2.376 singlet is 3.9 H, i.e. 4 equivalent protons, not a CH₃ — checked both by direct integration and by Lorentzian area, which handles the wings).
- Not analyte: H₂O 3.377 (≈8.8 H), DMSO‑*d₅* 2.510 (quintet, J = 1.8 Hz), TMS 0.000. Minor impurities (<5 % each): 6.559, 3.790, 3.437, 2.245, 1.993, 1.177.

```json
{"peaks": [{"shift": 12.027, "range": [11.99, 12.09], "mult": "s", "J": [], "integral": 1.00}, {"shift": 11.949, "range": [11.89, 11.99], "mult": "s", "J": [], "integral": 0.98}, {"shift": 11.376, "range": [11.31, 11.44], "mult": "s", "J": [], "integral": 1.12}, {"shift": 7.398, "range": [7.36, 7.44], "mult": "d", "J": [1.6], "integral": 0.98}, {"shift": 7.092, "range": [7.07, 7.13], "mult": "dd", "J": [1.7, 1.0], "integral": 0.96}, {"shift": 7.050, "range": [7.01, 7.07], "mult": "d", "J": [2.4], "integral": 0.92}, {"shift": 6.546, "range": [6.51, 6.59], "mult": "d", "J": [2.4], "integral": 1.04}, {"shift": 2.376, "range": [2.31, 2.45], "mult": "s", "J": [], "integral": 3.92}]}
```