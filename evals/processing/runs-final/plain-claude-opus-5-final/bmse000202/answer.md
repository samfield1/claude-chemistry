## Processing

| step | what I did |
|---|---|
| read | Bruker `fid` + `acqus`: TD 19478 (9739 complex), SW 6493.5 Hz (12.99 ppm), SFO1 499.8423 MHz, NS 16, `zgcppr` (water presat), D₂O, 298 K, DIGMOD digital, GRPDLY 67.99 |
| group delay | `remove_digital_filter` (first 69 pts of the oversampled FID) |
| apodize / zero-fill | exponential LB = 0.3 Hz (DSS line ends up 1.5 Hz FWHM), zero-fill 9739 → 65536 |
| FT | complex FT + reverse (Bruker convention) |
| phase | entropy/negative-area minimisation (grid + Nelder–Mead): **PH0 = −8.5°, PH1 = −307.7°** (the big PH1 is the residual of the oversampling group delay) |
| baseline | peak-masked node baseline (robust median nodes on signal-free windows, spline/smoothed) → signal-free regions flat at 0 ± 5.2 × 10³ (= noise σ); max analyte peak ≈ 1.5 × 10⁸ → S/N ≈ 3 × 10⁴ |
| calibration | the sharp singlet far upfield (internal TMS-type standard, DSS) set to **0.000 ppm** (axis shifted +0.130 ppm). Residual HDO then falls at 4.83 ppm (it sits exactly on the presat carrier, which the operator had defined as 4.70) |

**Spectrum: saved as `spectrum.png`** — top panel = full spectrum (10.2 → −0.9 ppm) with the integrated regions shaded; bottom panels = zooms on 2.74–3.26, 3.80–3.90, 0.00 (standard), 1.6–2.0, 0.58 and the HDO region. Everything real is in two windows: a 4-multiplet cluster at 2.76–3.20 ppm and a clean triplet at 3.85 ppm; nothing above 4 ppm except presaturated HDO, no aromatics.

## Peaks, multiplicities, J, integrals

Integrals are normalised to the isolated 3.852 triplet = 2.00 (same arbitrary scale used for the standard row).

| δ (ppm) | range (ppm) | mult | J (Hz) | integral | notes |
|---|---|---|---|---|---|
| 3.852 | 3.820–3.880 | t | 5.55 | 2.00 | clean 1:2:1, lines 3.8408/3.8521/3.8630; ¹³C satellites at 3.705/3.994 (¹J_CH = 142 Hz) |
| 3.151 | 3.115–3.195 | m | – (16.0 Hz wide; apparent spacings 5.2, 2.6, 3.6, 4.6) | 3.18 | mirror-image partner of the 2.936 multiplet (centres 109 Hz apart) → strongly-coupled AB/AA′BB′-type pattern; sits on the broad component, so integral is inflated |
| 3.056 | 2.975–3.115 | t (on a broad base) | 5.57 | 2.70 | lines 3.0450/3.0560/3.0672; ~0.5 of the integral is the underlying broad hump |
| 2.936 | 2.895–2.975 | m | – (15.98 Hz wide; apparent 5.1, 1.4, 1.3, 3.5, 4.7) | 2.15 | mirror half of the 3.151 multiplet |
| 2.843 | 2.765–2.895 | br s | – | 1.77 | genuinely broad (FWHM ≈ 25–35 Hz), unresolved/exchange-broadened |
| 1.888 | 1.860–1.920 | m | ≈2.2 | 0.007 | impurity |
| 1.714 | 1.690–1.740 | s | – | 0.005 | impurity |
| 0.583 | 0.550–0.620 | m | – | 0.003 | impurity |
| 0.000 | −0.300–0.160 | s | – | 1.43 | internal standard (9H, TMS/DSS-type), reference |
| 4.832 | 4.70–4.96 | – | – | 0.02 | residual HDO, presaturated (not quantitative) |

Reading of the pattern: one isolated CH₂/CH triplet at 3.852 paired with the 3.056 triplet (same J = 5.55–5.57 Hz, equal deconvoluted areas), plus a mirror-symmetric pair of 16-Hz-wide multiplets at 2.936/3.151 (second-order, so I only quote apparent spacings, not true J's), all sitting on a broad ~1.8-unit component centred near 2.84/3.10. Lorentzian deconvolution of 2.60–3.20 ppm gives equal sharp areas for the 2.936, 3.056 and 3.852 multiplets, with ~33 % of that region belonging to the broad component — that is why the raw 3.056/3.151 integrals come out high.

```json
{"peaks": [{"shift": 3.852, "range": [3.820, 3.880], "mult": "t", "J": [5.55], "integral": 2.00}, {"shift": 3.151, "range": [3.115, 3.195], "mult": "m", "J": [], "integral": 3.18}, {"shift": 3.056, "range": [2.975, 3.115], "mult": "t", "J": [5.57], "integral": 2.70}, {"shift": 2.936, "range": [2.895, 2.975], "mult": "m", "J": [], "integral": 2.15}, {"shift": 2.843, "range": [2.765, 2.895], "mult": "br s", "J": [], "integral": 1.77}, {"shift": 1.888, "range": [1.860, 1.920], "mult": "m", "J": [], "integral": 0.007}, {"shift": 1.714, "range": [1.690, 1.740], "mult": "s", "J": [], "integral": 0.005}, {"shift": 0.583, "range": [0.550, 0.620], "mult": "m", "J": [], "integral": 0.003}, {"shift": 0.000, "range": [-0.300, 0.160], "mult": "s", "J": [], "integral": 1.43}, {"shift": 4.832, "range": [4.700, 4.960], "mult": "br s", "J": [], "integral": 0.02}]}
```