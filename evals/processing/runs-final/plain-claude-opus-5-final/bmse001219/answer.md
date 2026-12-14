## Processing

| step | what I did |
|---|---|
| read | Bruker `fid` + `acqus`: TD = 32768 (16 384 complex), SW = 8012.82 Hz (16.03 ppm), SFO1 = 499.8423 MHz, NS = 32, CDCl₃, AQ = 2.04 s |
| digital filter | GRPDLY = 67.98 → removed **post‑FT** (exact phase ramp, no point loss). FID is fully decayed (last points ≈ 2×10⁻⁴ of max) → no truncation artefacts |
| window | exponential, LB = 0.3 Hz (sharp lines come out at 1.2–1.5 Hz FWHM) |
| zero‑fill / FT | 16 384 → 65 536 points (0.122 Hz/pt), complex FT |
| phase | PH0 = +69.9°, PH1 = −162.8°. Found by making the two isolated singlets (CHCl₃, TMS) symmetric in lineshape — plain ACME autophase ran away to a false minimum (−290° slope) that left −2 % dispersive dips on every olefinic line, so I rejected it |
| baseline | 5th‑order polynomial with iterative signal masking, then a smoothing spline through signal‑free points (knots every ~0.12 ppm). Residual offset in blank regions ≤ 1.5 σ_noise |
| reference | TMS set to 0.000 ppm → residual CHCl₃ lands at **7.267 ppm** (expected 7.26) ✔ |
| S/N | ≈ 1600:1 on the tallest line |

**Spectrum: `spectrum.png`** — top panel = full 7.6 → −0.4 ppm, middle = olefinic/methine expansion (7.4–2.9), bottom = aliphatic expansion (2.9–0.6). Shaded orange bands are exactly the integration windows in the table.

## Peak table

Integrals normalised to the clean, isolated 6.371 doublet = 1.00 H. Integration used the global (spline) baseline; where a local straight baseline could also be used the two agree to ≈ 4 %.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral |
|---|---|---|---|---|
| 7.267 | 7.318–7.223 | s | – | 0.46 | residual CHCl₃ |
| 6.371 | 6.440–6.300 | d | 2.8 | 1.00 | lines 2.0 Hz wide vs 1.2 Hz for CHCl₃ → really a dd with ~1 Hz unresolved long‑range J |
| 6.113 | 6.160–6.080 | d | 3.2 | 0.04 | trace |
| 5.916 | 5.980–5.850 | d | 2.2 | 1.02 | geminal partner of 6.371 (=CH₂) |
| 5.462 | 5.500–5.405 | t | 10.2 | 0.07 | minor component |
| 5.345 | 5.405–5.260 | t (app.) | 9.8 | 0.74 | |
| 5.102 | 5.180–5.020 | d (br) | 9.4 | 0.60 | lines ~8 Hz wide |
| 4.112 | 4.210–3.970 | m | ~7.4 | 0.85 | t‑like core + 2 extra lines |
| 3.488 | 3.520–3.455 | br s | – | 0.03 | trace (OH?) |
| 3.047 | 3.110–2.990 | m | 3.2 | 0.92 | 8 lines, uniform 3.2 Hz spacing |
| 2.676 | 2.780–2.620 | m | ~6.2 | 2.11 | |
| 2.560 | 2.620–2.500 | m | – | 0.15 | |
| 2.334 | 2.410–2.280 | m | 6.2 | 1.25 | 6 lines, 6.2 Hz spacing |
| 2.252 | 2.280–2.155 | m | ~2.4 | 1.09 | |
| 2.130 | 2.155–2.110 | m | – | 0.35 | |
| **2.096** | 2.110–2.082 | s | – | 2.45 | sharp (FWHM 1.5 Hz) |
| 2.055 | 2.082–2.010 | m | – | 1.35 | |
| 1.940 | 2.010–1.875 | m | – | 0.41 | |
| **1.852** | 1.875–1.835 | s | – | 2.81 | sharp |
| 1.745 | 1.835–1.640 | m | – | 0.60 | |
| 1.567 | 1.640–1.500 | m | ~9 | 1.58 | |
| 1.456 | 1.500–1.412 | m | ~6.2 | 1.15 | |
| 1.379 | 1.412–1.325 | m | – | 0.61 | |
| **1.307** | 1.325–1.289 | s | – | 2.71 | sharp |
| 1.245 | 1.289–1.190 | m | – | 0.58 | |
| 1.080 | 1.190–0.970 | m | – | 0.47 | |
| 0.864 | 0.970–0.750 | m | – | 0.29 | |
| 0.000 | 0.020–(−0.020) | s | – | 0.63 | TMS |

Total excluding solvent/TMS ≈ 25.2 H‑equivalents.

**Caveats worth flagging:**
- 6.371 (d, 2.8) / 5.916 (d, 2.2) are an obvious geminal pair — an exocyclic/1,1‑disubstituted **=CH₂** (true J_gem ≈ 2.5–2.9 Hz; the two apparent spacings differ because each line carries unresolved allylic coupling).
- The integrals are **not a clean set of integers** (0.60, 0.74, 0.85, 0.92 …) and the three sharp singlets at 2.096/1.852/1.307 come out at ~2.5 H each rather than 3.0 H. Combined with the dense, partly broad 0.75–2.45 envelope (18 H of overlapping multiplets with no true baseline between multiplets), this points to a **multi‑component sample** (major compound + impurities/minor isomer), not to an integration error. Treat everything from 2.41 to 0.75 ppm as block integrals of overlapping multiplets — the boundaries there were put at the deepest valleys and are the dominant source of uncertainty (±10–15 %).
- A 2D (COSY/HSQC) or a resolution‑enhanced (Gaussian) re‑transform would be needed to pull real J values out of the 3.05, 2.68, 2.33 and 2.25 ppm multiplets; the numbers quoted are measured line spacings, not fitted couplings.

```json
{"peaks": [{"shift": 7.267, "range": [7.223, 7.318], "mult": "s", "J": [], "integral": 0.46}, {"shift": 6.371, "range": [6.3, 6.44], "mult": "d", "J": [2.8], "integral": 1.0}, {"shift": 6.113, "range": [6.08, 6.16], "mult": "d", "J": [3.2], "integral": 0.04}, {"shift": 5.916, "range": [5.85, 5.98], "mult": "d", "J": [2.2], "integral": 1.02}, {"shift": 5.462, "range": [5.405, 5.5], "mult": "t", "J": [10.2], "integral": 0.07}, {"shift": 5.345, "range": [5.26, 5.405], "mult": "t", "J": [9.8], "integral": 0.74}, {"shift": 5.102, "range": [5.02, 5.18], "mult": "d", "J": [9.4], "integral": 0.6}, {"shift": 4.112, "range": [3.97, 4.21], "mult": "m", "J": [7.4], "integral": 0.85}, {"shift": 3.488, "range": [3.455, 3.52], "mult": "br s", "J": [], "integral": 0.03}, {"shift": 3.047, "range": [2.99, 3.11], "mult": "m", "J": [3.2], "integral": 0.92}, {"shift": 2.676, "range": [2.62, 2.78], "mult": "m", "J": [6.2], "integral": 2.11}, {"shift": 2.56, "range": [2.5, 2.62], "mult": "m", "J": [], "integral": 0.15}, {"shift": 2.334, "range": [2.28, 2.41], "mult": "m", "J": [6.2], "integral": 1.25}, {"shift": 2.252, "range": [2.155, 2.28], "mult": "m", "J": [2.4], "integral": 1.09}, {"shift": 2.13, "range": [2.11, 2.155], "mult": "m", "J": [], "integral": 0.35}, {"shift": 2.096, "range": [2.082, 2.11], "mult": "s", "J": [], "integral": 2.45}, {"shift": 2.055, "range": [2.01, 2.082], "mult": "m", "J": [], "integral": 1.35}, {"shift": 1.94, "range": [1.875, 2.01], "mult": "m", "J": [], "integral": 0.41}, {"shift": 1.852, "range": [1.835, 1.875], "mult": "s", "J": [], "integral": 2.81}, {"shift": 1.745, "range": [1.64, 1.835], "mult": "m", "J": [], "integral": 0.6}, {"shift": 1.567, "range": [1.5, 1.64], "mult": "m", "J": [9.0], "integral": 1.58}, {"shift": 1.456, "range": [1.412, 1.5], "mult": "m", "J": [6.2], "integral": 1.15}, {"shift": 1.379, "range": [1.325, 1.412], "mult": "m", "J": [], "integral": 0.61}, {"shift": 1.307, "range": [1.289, 1.325], "mult": "s", "J": [], "integral": 2.71}, {"shift": 1.245, "range": [1.19, 1.289], "mult": "m", "J": [], "integral": 0.58}, {"shift": 1.08, "range": [0.97, 1.19], "mult": "m", "J": [], "integral": 0.47}, {"shift": 0.864, "range": [0.75, 0.97], "mult": "m", "J": [], "integral": 0.29}, {"shift": 0.0, "range": [-0.02, 0.02], "mult": "s", "J": [], "integral": 0.63}]}
```