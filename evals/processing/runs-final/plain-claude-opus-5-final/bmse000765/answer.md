## Processing

| step | what I did |
|---|---|
| read | `TD` 19478 → 9739 complex pts, SW 6493.5 Hz (12.99 ppm), SFO1 499.8423 MHz, AQ 1.49 s, NS 16, **RG 4**, CDCl₃ |
| digital filter | removed Bruker group delay (`GRPDLY` 67.99), dropped the trailing zero-pad (file is block-padded to 9856) |
| window / FT | EM, LB = 0.5 Hz (natural FWHM 1.5 Hz → 2.1 Hz), zero-fill to 128 k, FT |
| phase | P0 = **+144.9°**, P1 = **−359.3°**. The ≈−360° is the residual *fractional* group-delay point (0.99 pt) left after the integer shift — it has to be there. P0/P1 were refined by nulling the dispersive tail of the dominant line in 9 signal-free windows (that tail is an extremely sensitive phase meter here) |
| baseline | MAD-based signal mask → piecewise median nodes → PCHIP interpolation; residual baseline flat to ±1.3×10³ = noise level |
| referencing | sharp line at 0.0235 ppm (raw) set to **TMS = 0.000**; independent check: CHCl₃ then lands at **7.2616** (lit. 7.26 ✓) |
| sanity checks | ¹³C satellites integrate to 0.57 % / 0.56 % of their parents (theory 0.55 %) and give ¹J(CH) = 209 Hz for CHCl₃ — axis and integration verified |

**Spectrum:** `spectrum.png` (full spectrum + ×100 trace, plus zooms on the 0-ppm region, CHCl₃ with its satellites, H₂O, and the trace region).

## What's actually in the tube

This is not a normal small-molecule spectrum. It is dominated by **one enormous methyl–silicon singlet at 0.095 ppm** (≈200 proton-equivalents vs. 1 H of residual CHCl₃; ¹³C satellites at ±58 Hz, ¹J ≈ 117 Hz → Si–CH₃, i.e. silicone oil/siloxane), plus TMS, H₂O (1.565), hydrocarbon grease (0.85/1.26) and residual CHCl₃. `RG = 4` (extremely low gain) was clearly set to accommodate that line, so everything else sits near the digitiser noise. **No analyte multiplet structure exists in this FID — every genuine line is a singlet and no ¹H–¹H couplings are resolvable.** The only measurable J values are the ¹³C-satellite splittings. The very broad feet of the 0.095 line (±0.3 ppm, non-Lorentzian) are the lineshape of that huge line, not baseline — they carry a further ≈60 H-equivalents.

Integrals are normalised to residual **CHCl₃ = 1.00 H** (there is no analyte to normalise against).

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) | assignment |
|---|---|---|---|---|---|
| 7.468 | 7.42–7.51 | s (¹³C sat.) | 209.2 | 0.009 | CHCl₃, ¹³C satellite |
| 7.261 | 7.20–7.40 | s | – | **1.00** (ref) | residual CHCl₃ |
| 7.050 | 7.01–7.09 | s (¹³C sat.) | 209.2 | 0.003 | CHCl₃, ¹³C satellite |
| 5.165 | 5.145–5.185 | s | – | 0.007 | trace (S/N ≈ 8) |
| 3.958 | 3.92–4.00 | s | – | 0.005 | trace |
| 3.763 | 3.72–3.81 | s | – | 0.008 | trace |
| 2.902 | 2.86–2.94 | s | – | 0.015 | trace |
| 2.768 | 2.73–2.81 | s | – | 0.021 | trace |
| 2.350 | 2.31–2.40 | m (unresolved) | – | 0.031 | trace |
| 2.103 | 2.07–2.14 | s | – | 0.008 | trace |
| 1.565 | 1.49–1.62 | s (br) | – | 1.06 | H₂O |
| 1.26 | 1.15–1.35 | br m | – | 0.27 | aliphatic / grease |
| 0.85 | 0.75–0.95 | br m | – | 0.25 | aliphatic / grease |
| 0.211 | 0.195–0.228 | s (¹³C sat.) | 117 | 0.67 | satellite of 0.095 |
| 0.095 | 0.082–0.108 | s | – | 119 | **Si–CH₃ (main component)**; 166 over 0.03–0.30, 207 for the whole 0-ppm cluster incl. broad feet |
| 0.000 | −0.014–0.014 | s | – | 14.2 | TMS |
| −0.120 | −0.133–−0.107 | s (¹³C sat.) | 120 | 0.08 | TMS, ¹³C satellite |

```json
{"peaks": [{"shift": 7.468, "range": [7.42, 7.51], "mult": "s (13C sat)", "J": [209.2], "integral": 0.009}, {"shift": 7.261, "range": [7.20, 7.40], "mult": "s", "J": [], "integral": 1.0}, {"shift": 7.05, "range": [7.01, 7.09], "mult": "s (13C sat)", "J": [209.2], "integral": 0.003}, {"shift": 5.165, "range": [5.145, 5.185], "mult": "s", "J": [], "integral": 0.007}, {"shift": 3.958, "range": [3.92, 4.00], "mult": "s", "J": [], "integral": 0.005}, {"shift": 3.763, "range": [3.72, 3.81], "mult": "s", "J": [], "integral": 0.008}, {"shift": 2.902, "range": [2.86, 2.94], "mult": "s", "J": [], "integral": 0.015}, {"shift": 2.768, "range": [2.73, 2.81], "mult": "s", "J": [], "integral": 0.021}, {"shift": 2.35, "range": [2.31, 2.40], "mult": "m", "J": [], "integral": 0.031}, {"shift": 2.103, "range": [2.07, 2.14], "mult": "s", "J": [], "integral": 0.008}, {"shift": 1.565, "range": [1.49, 1.62], "mult": "br s", "J": [], "integral": 1.06}, {"shift": 1.26, "range": [1.15, 1.35], "mult": "br m", "J": [], "integral": 0.27}, {"shift": 0.85, "range": [0.75, 0.95], "mult": "br m", "J": [], "integral": 0.25}, {"shift": 0.211, "range": [0.195, 0.228], "mult": "s (13C sat)", "J": [117.0], "integral": 0.67}, {"shift": 0.095, "range": [0.082, 0.108], "mult": "s", "J": [], "integral": 119.0}, {"shift": 0.0, "range": [-0.014, 0.014], "mult": "s", "J": [], "integral": 14.2}, {"shift": -0.12, "range": [-0.133, -0.107], "mult": "s (13C sat)", "J": [120.0], "integral": 0.08}]}
```