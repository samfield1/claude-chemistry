## Processing

| step | what I did |
|---|---|
| read | Bruker `fid` + `acqus`: 500 MHz (BF1 499.84 MHz), SW 8012.8 Hz (16.03 ppm), TD 32768 (16384 cplx), NS 8, `zgcppr` (presat), CD₃OD, 298 K |
| digital filter | group delay (GRPDLY 67.98) removed in the frequency domain (`post_proc`, non‑truncated) so no artificial first‑order phase is introduced |
| window / FT | mild exponential, LB = 0.3 Hz → zero‑fill to 64 k → complex FT (0.122 Hz/pt) |
| phase | phases of 11 isolated multiplets measured from the complex integral (local baseline removed) and fitted vs. frequency → **PHC0 = +79.9°, PHC1 = +188.7°**; iterated to convergence, residual per‑peak phase ≤ 8° |
| baseline | peak mask from local σ, median nodes every ~0.06 ppm, smooth interpolated baseline subtracted (flat to <0.3 σ over 8.2–10.5, 4.3–4.5, 6.6–6.9 ppm) |
| referencing | sharp internal standard (DSS/TMS) at +0.0202 ppm set to 0.000 → residual CD₃OD falls at **3.3101 ppm** (textbook 3.31), confirming the calibration |
| peak pick | `find_peaks` at 8σ, positions refined by parabolic interpolation; J's from refined line positions and from constrained 2‑Lorentzian fits for the small methyl splittings |
| integrate | summation over the regions below (plateau‑converged windows, ¹³C satellites at ±(½)¹J_CH excluded), normalised so Σ = 18 H |

**Spectrum:** `spectrum.png` — full spectrum with shaded integral regions on top, plus zoom panels of every multiplet.

## Peak table

| δ (ppm) | region (ppm) | mult. | J (Hz) | integral | assign (nH) |
|---|---|---|---|---|---|
| 7.769 | 7.720–7.820 | d | 16.1 | 0.85 | H‑4 (1H) |
| 6.246 | 6.200–6.300 | d | 16.2 | 1.05 | H‑5 (1H) |
| 5.936 | 5.900–5.980 | br s | – (unresolved allylic, fwhm 3.6 Hz) | 0.82 | H‑3′ (1H) |
| 5.748 | 5.710–5.790 | br s | – (unresolved allylic, fwhm 3.6 Hz) | 0.88 | H‑2 (1H) |
| 2.536 | 2.490–2.590 | d | 16.9 | 1.01 | H‑5′a (1H) |
| 2.189 | 2.150–2.240 | d | 17.0 | 1.01 | H‑5′b (1H) |
| 2.042 | 2.010–2.075 | d | 1.3 | 3.15 | 3‑CH₃ (3H) |
| 1.935 | 1.905–1.970 | d | 1.3 | 3.00 | 2′‑CH₃ (3H) |
| 1.065 | 1.047–1.100 | s | – | 3.22 | 6′‑CH₃ (3H) |
| 1.029 | 0.995–1.047 | s | – | 3.01 | 6′‑CH₃ (3H) |

Not integrated as analyte (solvent/reference): **4.911** (br, HDO), **3.310** (quint, J = 1.6 Hz, residual CH D₂ of CD₃OD), **0.000** (s, DSS/TMS). Weak extra lines at 7.75/7.71/7.68, 6.27/6.23, 1.1–1.7 and 2.1–2.7 ppm are ¹³C satellites (±62–78 Hz from the parent lines) plus ~1–2 % of a minor isomer/impurity.

Notes: 18 non‑exchangeable H in a 1:1:1:1:1:1:3:3:3:3 pattern — two *trans* olefinic d (J = 16.1 Hz), two olefinic br s, a geminal AB pair (J = 17.0 Hz) and four methyls (two allylic d, J ≈ 1.3 Hz, and a gem‑dimethyl pair) — i.e. the spectrum of **abscisic acid** in CD₃OD. The ±10 % scatter in the integrals is genuine, not a baseline artefact: the acquisition used only 2 s relaxation delay (+2.04 s AQ) after a 90° pulse, so the slowly relaxing olefinic CH's (7.77, 5.94) are partly saturated while the fast‑relaxing methyls read slightly high. Treat the table as semi‑quantitative (±10 %).

```json
{"peaks": [{"shift": 7.769, "range": [7.720, 7.820], "mult": "d", "J": [16.1], "integral": 0.85}, {"shift": 6.246, "range": [6.200, 6.300], "mult": "d", "J": [16.2], "integral": 1.05}, {"shift": 5.936, "range": [5.900, 5.980], "mult": "br s", "J": [], "integral": 0.82}, {"shift": 5.748, "range": [5.710, 5.790], "mult": "br s", "J": [], "integral": 0.88}, {"shift": 2.536, "range": [2.490, 2.590], "mult": "d", "J": [16.9], "integral": 1.01}, {"shift": 2.189, "range": [2.150, 2.240], "mult": "d", "J": [17.0], "integral": 1.01}, {"shift": 2.042, "range": [2.010, 2.075], "mult": "d", "J": [1.3], "integral": 3.15}, {"shift": 1.935, "range": [1.905, 1.970], "mult": "d", "J": [1.3], "integral": 3.00}, {"shift": 1.065, "range": [1.047, 1.100], "mult": "s", "J": [], "integral": 3.22}, {"shift": 1.029, "range": [0.995, 1.047], "mult": "s", "J": [], "integral": 3.01}]}
```