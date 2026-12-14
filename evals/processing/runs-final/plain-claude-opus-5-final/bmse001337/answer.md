## Processing

**Acquisition** (`acqus`): 499.84 MHz ¹H, `zgcppr` (1D + presaturation), SOLVENT = DMSO, TD 32768 (16384 complex), SW 8012.8 Hz (16.03 ppm), AQ 2.04 s, NS 32, GRPDLY 67.98, carrier O1/SFO1 = 4.700 ppm.

Pipeline:
1. **Group delay** — dropped the first 67 points of the DQD filter ramp; the fractional remainder was applied as a frequency-domain phase ramp.
2. **Apodization / FT** — exponential LB = 1.0 Hz for integration (LB = 0.3 Hz copy for peak picking, plus a Lorentz→Gauss resolution-enhanced copy for *J*), zero-fill to 128 K, FT, reverse.
3. **Phase** — automatic ACME/min-negative-area gave an ambiguous, flat landscape, so I fitted **complex Lorentzians** (real + imaginary channels) to 5 isolated lines. The required phases lie on a clean straight line vs. frequency (residuals ≤ 4° over a 190° ramp) → **p0 = −115.5°, p1 = −165.5°** (i.e. the true residual group delay was ~0.5 pt, not 0). Checks: wings of the sharp lines now symmetric to <0.5 %, negative/positive area dropped 13 % → 0.005 %.
4. **Baseline** — airPLS (asymmetric least squares, λ = 1e4 on a 32× decimated grid, interpolated back). A knot/spline baseline was rejected because it overshot in crowded regions and produced a spurious −36e6 hole at 2.47 ppm. Residual offsets in signal-free windows are now ≲ 0.1e6 (noise σ ≈ 5.4e3).
5. **Referencing** — TMS line found at +0.005 ppm on the O1-derived axis; axis shifted by −0.005 ppm, which puts **TMS = 0.0000** and the residual **DMSO-d₅ quintet at 2.5036** (lit. 2.50) — self-consistent.

**Spectrum:** `spectrum.png` (full view, ×12 vertical zoom with integration regions shaded, and 9 expansion panels). ASCII overview:

```
 5.53 |###############      3.37 |######################################################################  (H2O)
 5.48 |######               3.32 |####################
 3.91 |#########            2.51 |##########   (DMSO-d5)
 3.86 |#####################################
 2.42 |###############      2.20 |#########################
 2.38 |################     2.11 |#################
 2.06 |###################  2.02 |###################
 1.93 |##############       1.88 |#############
 1.70 |##############       1.57 |################   1.52 |################
 1.21 |##########           1.16 |##########
 0.80 |##############################   0.76 |############################################
 0.89/0.67 |###  (13C satellites of the 0.777 s, 1J = 128 Hz)       -0.01 |#  (TMS)
```

## Peak table

Integrals normalised to the 5.520 signal = 1.00 H (intensity weighted; `quint`/`dd` *J* from the resolution-enhanced spectrum).

| δ (ppm) | range (ppm) | mult | J (Hz) | integral | note |
|---|---|---|---|---|---|
| 5.520 | 5.485–5.556 | m (br) | – (unresolved ≈2.3) | 1.00 | FWHM 10.6 Hz, olefinic |
| 3.866 | 3.805–3.907 | m | – | 4.03 | ≥2 overlapping protons |
| 3.351 | 3.283–3.381 | s (br) | – | 5.64 | **H₂O** in DMSO-d₆ |
| 2.504 | 2.485–2.523 | quint | 1.8 | 0.30 | **DMSO-d₅** (CD₂H, ²J_HD) |
| 2.383 | 2.353–2.455 | m | – | 1.99 | apparent spacings 8/10.7/7.9 |
| 2.187 | 2.160–2.248 | br s | – | 2.09 | single line, FWHM 6.7 Hz |
| 2.082 | 2.050–2.160 | m | – | 3.87 | apparent ≈9.3 spacing |
| 2.037 | 1.970–2.050 | m | – | 2.76 | |
| 1.910 | 1.830–1.970 | m | – | 1.98 | |
| 1.685 | 1.595–1.743 | m | – | 2.01 | regular ≈6.4 spacings |
| 1.546 | 1.457–1.595 | m | – | 1.96 | |
| 1.175 | 1.147–1.247 | dd | 12.5, 5.1 | 0.96 | + overlapping dd (≈12.8, 7.6) at 1.213 |
| 0.777 | 0.735–0.813 | s | – | 2.90 | CH₃; ¹³C satellites ±64 Hz (¹J = 128 Hz) |
| 0.000 | −0.017–0.015 | s | – | 0.00 | **TMS** reference |

Notes/caveats:
- Non-solvent integrals sum to **25.6 ≈ 26 H**, and individually they are close to integers (1, 4, 2, 2, 4, ~3, 2, 2, 2, 1, 3) — good evidence the phase/baseline are right.
- The 1.45–2.25 ppm block is one continuous envelope of broad (4–8 Hz) overlapping multiplets; the region boundaries were placed at local minima, so those integrals are the least reliable (±5–10 %) and multiplicities there can only be given as "m".
- Signals at 3.28–3.33 are folded into the water row (they are mostly its broad exchange-broadened foot). Tiny extra lines at 4.875, 4.02, 3.72 and 0.90/0.65 (satellites) are <0.05 H each and omitted.
- No signals outside 0–5.6 ppm (no aromatic/aldehyde/exchangeable region); presaturation was at 4.70 ppm, where nothing is observed.

```json
{"peaks": [{"shift": 5.52, "range": [5.485, 5.556], "mult": "m", "J": [], "integral": 1.0}, {"shift": 3.866, "range": [3.805, 3.907], "mult": "m", "J": [], "integral": 4.03}, {"shift": 3.351, "range": [3.283, 3.381], "mult": "s", "J": [], "integral": 5.64}, {"shift": 2.504, "range": [2.485, 2.523], "mult": "quint", "J": [1.8], "integral": 0.3}, {"shift": 2.383, "range": [2.353, 2.455], "mult": "m", "J": [], "integral": 1.99}, {"shift": 2.187, "range": [2.16, 2.248], "mult": "br s", "J": [], "integral": 2.09}, {"shift": 2.082, "range": [2.05, 2.16], "mult": "m", "J": [], "integral": 3.87}, {"shift": 2.037, "range": [1.97, 2.05], "mult": "m", "J": [], "integral": 2.76}, {"shift": 1.91, "range": [1.83, 1.97], "mult": "m", "J": [], "integral": 1.98}, {"shift": 1.685, "range": [1.595, 1.743], "mult": "m", "J": [], "integral": 2.01}, {"shift": 1.546, "range": [1.457, 1.595], "mult": "m", "J": [], "integral": 1.96}, {"shift": 1.175, "range": [1.147, 1.247], "mult": "dd", "J": [12.5, 5.1], "integral": 0.96}, {"shift": 0.777, "range": [0.735, 0.813], "mult": "s", "J": [], "integral": 2.9}, {"shift": 0.0, "range": [-0.017, 0.015], "mult": "s", "J": [], "integral": 0.0}]}
```