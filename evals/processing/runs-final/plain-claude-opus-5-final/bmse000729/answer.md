## Processing

**Acquisition (from `acqus`)**: Bruker zg, 499.84 MHz ¹H, CD₃OD, 298 K, TD = 19478 (9739 complex pts), SW = 6493.5 Hz (12.99 ppm), AQ = 1.50 s, NS = 16, DIGMOD digital, GRPDLY = 67.99.

**Pipeline**

| step | what I did |
|---|---|
| read | `nmrglue.bruker.read`, truncate to TD/2 = 9739 complex points |
| digital filter | `remove_digital_filter` (group delay 67.99 pts) |
| window | exponential, LB = 0.5 Hz (lines end up 1.3 Hz FWHM, so J ≥ ~1.5 Hz still resolved) |
| zero-fill / FT | 9739 → 65536, complex FT, reverse |
| phase | per‑peak phase regression on 7 isolated lines (0.00, 1.29, 2.15, 3.31, 4.68, 4.91, 7.14 ppm) → **PH0 = +98.3°, PH1 = −306.4°**; residual phase per line ±7°. (ACME auto‑phase over‑rotated, so I used the regression values.) |
| baseline | airPLS (λ = 5·10⁷) on the real part + constant offset re-zeroing; residual baseline ≈ 1·10³ vs noise σ = 1.5·10³ over 8.3–10.8 and −1.4…−0.3 ppm |
| referencing | TMS singlet set to 0.000 ppm (sanity check: CD₃OD residual quintet then falls at 3.307 ppm, lit. 3.31 ✓) |

**Spectrum → `spectrum.png`** (FID, full spectrum with integral regions shaded, plus six zoom panels).

Sanity checks built in: TMS ¹³C satellites found at ±59.1 Hz (¹J = 118 Hz, 0.55 % each ✓), and the 4.680 singlet has a symmetric satellite pair at 4.534/4.822 ppm → **¹J(C,H) = 144 Hz**, confirming it is a real C–H resonance and not water.

## Peak table

Integrals normalised to the 7.247 ppm multiplet = 1.00.

| δ (ppm) | region (ppm) | mult. | J (Hz) | integral | comment |
|---|---|---|---|---|---|
| 7.247 | 7.300–7.205 | t (app.) | 7.0 | 1.00 | ArH; lines 3.4–5.1 Hz wide → unresolved fine structure (2nd-order) |
| 7.146 | 7.205–7.060 | m | – | 2.06 | ArH, strongly coupled 2nd-order envelope (≥2 sites, 10 lines over 39 Hz); its ¹³C satellites are the 1–2 % humps at 7.34/7.03 |
| 4.908 | 4.990–4.840 | s (br) | – | 3.03 | HDO (2.4 Hz, no ¹³C satellites) |
| 4.680 | 4.750–4.615 | s | – | 3.22 | single Lorentzian, 2.9 Hz; ¹J(CH) = 144 Hz ⇒ O–CH/O–CH₂ type |
| 4.220 | 4.250–4.190 | m | ~1.3, ~4.4 | 0.03 | trace impurity |
| 3.901 | 3.955–3.845 | m | 1.7, 8.2 | 0.07 | trace impurity |
| 3.687 | 3.720–3.655 | m | – | 0.03 | trace impurity |
| 3.408 | 3.428–3.390 | s | – | 0.05 | trace (CH₃OH?) |
| 3.307 | 3.345–3.275 | quint | 1.6 | 0.57 | CD₂H–OD solvent (J_HD) |
| 2.152 | 2.180–2.125 | s | – | 0.04 | trace (acetone?) |
| 1.294 | 1.315–1.265 | s | – | 0.02 | trace |
| 0.000 | 0.045–(−0.045) | s | – | 0.16 | TMS reference |

Notes / caveats
- The two big singlets (4.908, 4.680) carry no resolvable J; 4.908 is exchangeable (HDO), 4.680 is a genuine carbon-bound proton.
- Aromatic region is second-order (Δδ ≈ J), so the "7.0 Hz" is an **apparent** ortho spacing (fitted line spacings 6.5 and 7.6 Hz); individual J's cannot be read off directly without a full spin simulation.
- Aromatic total ≈ 3.07 and the 4.680 singlet ≈ 3.22, i.e. the two are equal within ~5 % (the 4.68 value is slightly inflated by the upfield foot of the water line). Integrals of the <0.1 unit peaks are ±20 % at best.
- Each strong line has a 1–4 % asymmetric foot on its upfield side (shimming), which is what the extra small maxima at 4.66/4.64, 2.140, 1.281 and −0.018 ppm are — I did not list them as separate signals.

```json
{"peaks": [{"shift": 7.247, "range": [7.205, 7.3], "mult": "t", "J": [7.0], "integral": 1.0}, {"shift": 7.146, "range": [7.06, 7.205], "mult": "m", "J": [], "integral": 2.06}, {"shift": 4.908, "range": [4.84, 4.99], "mult": "s", "J": [], "integral": 3.03}, {"shift": 4.68, "range": [4.615, 4.75], "mult": "s", "J": [], "integral": 3.22}, {"shift": 4.22, "range": [4.19, 4.25], "mult": "m", "J": [], "integral": 0.03}, {"shift": 3.901, "range": [3.845, 3.955], "mult": "m", "J": [], "integral": 0.07}, {"shift": 3.687, "range": [3.655, 3.72], "mult": "m", "J": [], "integral": 0.03}, {"shift": 3.408, "range": [3.39, 3.428], "mult": "s", "J": [], "integral": 0.05}, {"shift": 3.307, "range": [3.275, 3.345], "mult": "quint", "J": [1.6], "integral": 0.57}, {"shift": 2.152, "range": [2.125, 2.18], "mult": "s", "J": [], "integral": 0.04}, {"shift": 1.294, "range": [1.265, 1.315], "mult": "s", "J": [], "integral": 0.02}, {"shift": 0.0, "range": [-0.045, 0.045], "mult": "s", "J": [], "integral": 0.16}]}
```