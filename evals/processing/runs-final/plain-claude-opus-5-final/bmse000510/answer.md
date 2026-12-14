## Processing

**Acquisition (from `acqus`)**: 500 MHz (SFO1 = 499.8423 MHz), `zgpr` (presaturation at O1 = 4.70 ppm), TD = 32768 (16 384 complex), SW = 7002.8 Hz (14.01 ppm), NS = 4, DECIM 24 / DSPFVS 12.

**Pipeline**
1. **Digital-filter group delay** (70.167 pts) removed by a *fractional circular shift* of the FID (frequency-domain interpolation) instead of truncating points — this leaves essentially no residual first-order phase (naïve truncation of 72 points would have left ≈ −660° of PH1).
2. **Apodization** EM, lb = 0.3 Hz → **zero-fill** to 64 k → **FT** (reversed to Bruker convention).
3. **Phasing** PH0 = −99°, PH1 = +7°, obtained from absorption-mode symmetry of isolated singlets (0.00, 0.55, 7.26 ppm) cross-checked against entropy/negative-area minimisation.
4. **Baseline**: iteratively reweighted cubic B-spline (60 knots) fitted only to peak-free points. Afterwards every peak-free window has mean ≈ 0 (e.g. 9–11 ppm: 15; 3.1–3.8: 167; 0.1–0.35: −78) vs noise σ ≈ 2.2·10³ and tallest peak 1.24·10⁷.
5. **Referencing**: TMS set to 0.000 ppm; the solvent line then falls at 7.265 ppm (CHCl₃ ✓), so the solvent is CDCl₃ (the `SOLVENT= D2O` entry is stale).
6. Resolution: FWHM 1.5 Hz (TMS), 2.0 Hz (0.553 s). S/N > 5000.

**Spectrum** → saved as `spectrum.png` (full spectrum with shaded/labelled integral regions + expansions of the 6.0–6.3, 4.8–5.3, 3.95, 2.2–2.9 and 0.4–1.1 ppm regions). Text overview (0.1 ppm bins, peak height relative to tallest line):

```
 7.25 #####                (CHCl3)      1.95 #######
 6.25 #######   d          1.85 #####
 6.05 ######    d          1.75 #####
 5.25 #########           1.65 ###########
 5.15 ###############  m  1.55 ###
 5.05 #########           1.45 #######
 4.85 ######              1.35 #########
 4.75 .  <- presat hole   1.25 ######
 3.95 #####     tt        1.15 #
 2.85 ###       dd        1.05 ################################  d
 2.55 ####      dd        0.95 ######################################  d
 2.45 ##                  0.85 #######################################################  2d
 2.35 ####      ddd       0.75 #
 2.25 ####      dd        0.65 #
 2.15 ####      m         0.55 ############################################################  s
 2.05 #####               0.05 ####  (TMS)
```

Integrals are normalised so that the mean of the six well-isolated one-proton multiplets (6.23, 6.03, 3.95, 2.82, 2.57, 2.40) = 1.00 H. For the methyls, which sit on the tails of the aliphatic envelope, a straight local baseline was used inside the integral window.

## Peak table

| δ (ppm) | range (ppm) | mult. | J (Hz) | integral (H) | note |
|---|---|---|---|---|---|
| 7.265 | 7.290–7.240 | s | – | 0.17 | CHCl₃ (solvent) |
| 6.233 | 6.275–6.195 | d | 11.2 | 1.00 | |
| 6.031 | 6.085–5.990 | d | 11.2 | 1.01 | |
| 5.191 | 5.290–5.110 | m (2 × dd, AB) | 15.3; 7.4 / 6.8 | 2.06 | dd 5.213 (15.3, 6.8) + dd 5.169 (15.3, 7.4), 2nd-order roofing |
| 5.042 | 5.080–5.000 | br s | ≈2.4 (fine) | 0.95 | |
| 4.814 | 4.860–4.770 | br s | ≈2.4 (fine) | 0.70 | partly saturated (presat at 4.70) |
| 3.947 | 4.000–3.900 | tt | 7.5, 3.6 | 0.96 | clean 1:2:3:4:3:2:1, fit rms 0.8 % |
| 2.825 | 2.880–2.770 | dd | 13.0, 4.0 | 1.03 | |
| 2.571 | 2.620–2.520 | dd | 13.1, 3.4 | 1.02 | |
| 2.396 | 2.450–2.345 | ddd | 13.5, 7.8, 5.0 | 0.98 | |
| 2.284 | 2.343–2.225 | dd | 13.0, 7.6 | 1.00 | |
| 2.17 | 2.225–2.099 | m | – | 1.21 | |
| 1.95 | 2.099–1.801 | m | – | 5.67 | overlapped envelope |
| 1.70 | 1.801–1.610 | m | – | 4.54 | |
| 1.50 | 1.610–1.383 | m | – | 4.56 | |
| 1.28 | 1.383–1.169 | m | – | 3.63 | |
| 1.12 | 1.169–1.070 | m | – | 0.39 | |
| 1.016 | 1.070–0.967 | d | 6.6 | 3.15 | CH₃ |
| 0.914 | 0.967–0.877 | d | 6.8 | 3.21 | CH₃ |
| 0.828 | 0.877–0.737 | 2 × d (1:2:1) | 7.3 | 6.55 | two CH₃ d (0.835 + 0.821) with coincident inner lines |
| 0.68 | 0.737–0.631 | m | – | 0.20 | |
| 0.553 | 0.631–0.401 | s | – | 3.15 | CH₃ (angular) |
| 0.000 | 0.020–−0.020 | s | – | 0.15 | TMS (reference) |

**Remarks**
- Sum over the sample resonances ≈ 47 H. The pattern (4 CH₃: 3 × d + 1 s; AB pair d/d J = 11.2 at 6.23/6.03; 2 narrow br s at 5.04/4.81; 2 H trans-olefin AB, J = 15.3 at 5.19; CH-O tt at 3.95; three isolated dd/ddd at 2.8–2.3) is that of a **9,10-seco-steroid, i.e. ergocalciferol / vitamin D₂** (expected 44 H). The ~3 H excess sits in the crowded 1.2–2.1 ppm envelope and is most likely an aliphatic impurity plus unavoidable tail overlap; integrals in that window carry ±10 % uncertainty.
- The 4.81 ppm line reads only 0.70 H because it lies within ~50 Hz of the presaturation frequency (4.70 ppm); there is a visible saturation hole at 4.70–4.76 ppm. Don't trust integrals in 4.6–4.9 ppm quantitatively.

```json
{"peaks": [{"shift": 7.265, "range": [7.240, 7.290], "mult": "s", "J": [], "integral": 0.17}, {"shift": 6.233, "range": [6.195, 6.275], "mult": "d", "J": [11.2], "integral": 1.00}, {"shift": 6.031, "range": [5.990, 6.085], "mult": "d", "J": [11.2], "integral": 1.01}, {"shift": 5.191, "range": [5.110, 5.290], "mult": "m", "J": [15.3, 7.4, 6.8], "integral": 2.06}, {"shift": 5.042, "range": [5.000, 5.080], "mult": "br s", "J": [2.4], "integral": 0.95}, {"shift": 4.814, "range": [4.770, 4.860], "mult": "br s", "J": [2.4], "integral": 0.70}, {"shift": 3.947, "range": [3.900, 4.000], "mult": "tt", "J": [7.5, 3.6], "integral": 0.96}, {"shift": 2.825, "range": [2.770, 2.880], "mult": "dd", "J": [13.0, 4.0], "integral": 1.03}, {"shift": 2.571, "range": [2.520, 2.620], "mult": "dd", "J": [13.1, 3.4], "integral": 1.02}, {"shift": 2.396, "range": [2.345, 2.450], "mult": "ddd", "J": [13.5, 7.8, 5.0], "integral": 0.98}, {"shift": 2.284, "range": [2.225, 2.343], "mult": "dd", "J": [13.0, 7.6], "integral": 1.00}, {"shift": 2.17, "range": [2.099, 2.225], "mult": "m", "J": [], "integral": 1.21}, {"shift": 1.95, "range": [1.801, 2.099], "mult": "m", "J": [], "integral": 5.67}, {"shift": 1.70, "range": [1.610, 1.801], "mult": "m", "J": [], "integral": 4.54}, {"shift": 1.50, "range": [1.383, 1.610], "mult": "m", "J": [], "integral": 4.56}, {"shift": 1.28, "range": [1.169, 1.383], "mult": "m", "J": [], "integral": 3.63}, {"shift": 1.12, "range": [1.070, 1.169], "mult": "m", "J": [], "integral": 0.39}, {"shift": 1.016, "range": [0.967, 1.070], "mult": "d", "J": [6.6], "integral": 3.15}, {"shift": 0.914, "range": [0.877, 0.967], "mult": "d", "J": [6.8], "integral": 3.21}, {"shift": 0.828, "range": [0.737, 0.877], "mult": "2d", "J": [7.3], "integral": 6.55}, {"shift": 0.68, "range": [0.631, 0.737], "mult": "m", "J": [], "integral": 0.20}, {"shift": 0.553, "range": [0.401, 0.631], "mult": "s", "J": [], "integral": 3.15}, {"shift": 0.000, "range": [-0.020, 0.020], "mult": "s", "J": [], "integral": 0.15}]}
```