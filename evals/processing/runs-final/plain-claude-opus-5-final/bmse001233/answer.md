## Processing

| step | what I did |
|---|---|
| read | Bruker `fid` + `acqus`: 16 384 complex pts, SFO1 = 499.8424 MHz, SW = 8012.8 Hz (16.03 ppm), NS = 8, `zgcppr` (presat carrier at 4.73 ppm), D1 = 2 s, CDCl₃ |
| digital filter | group delay (GRPDLY 67.98) removed **post‑FT** (`remove_digital_filter(..., post_proc=True)`) |
| window / zero‑fill | exponential, LB = 0.3 Hz; zero‑filled 16 k → 64 k (0.122 Hz/pt) |
| FT | complex FT, reversed |
| phase | automatic metrics were defeated by a big negative baseline roll, so I fitted **complex Lorentzians to 9 resolved multiplets** and regressed their phase vs. δ (perfectly linear) → **p0 = +77.1°, p1 = −183.2°** (the residual ≈ 0.51‑point group delay). Verified independently against TMS at the far edge. |
| baseline | airPLS (λ = 1e8) + cubic spline through signal‑free 256‑pt windows. Blank regions now flat: mean ≤ 0.0007 % of max, sd ≤ 0.006 % |
| referencing | the line at 0.0235 ppm is **TMS** — proven by its ¹³C satellites at ±58 Hz (¹J = 117 Hz) *and* ²⁹Si satellites at ±3.3 Hz (²J = 6.6 Hz, ~4.7 %). SR set so TMS = 0.000 ppm (CHCl₃ then falls at 7.282). |
| integration | narrow windows clip Lorentzian tails, so each multiplet was **deconvoluted into Lorentzians** (fit rms 0.3–2.6 % of peak) and areas taken as πA·w |

**Spectrum → `spectrum.png`** (full 7.6 → −0.3 ppm trace on top; 12 expansions below, each with its integral window shaded and δ/mult/J/integral labelled). S/N of the tallest line ≈ 77 000.

Peak picking also recovered, and I excluded, every ¹³C satellite pair (±63 Hz for CH₃/CH₂, ±80 Hz for the olefinic CH, ±103 Hz for CHCl₃ — ¹J = 209 Hz, which is what identifies 7.282 as residual chloroform).

## Peak table

Integrals normalised by a global least‑squares scale against the ideal proton counts (1 H ≡ 816 area units).

| δ (ppm) | range (ppm) | mult | J (Hz) | integral | assignment (α‑santonin, C₁₅H₁₈O₃) |
|---|---|---|---|---|---|
| 6.701 | 6.660–6.745 | d | 9.9 | 0.91 | H‑1 (AB, inner lines enhanced) |
| 6.256 | 6.225–6.290 | d | 9.9 | 0.76 | H‑2 |
| 4.806 | 4.775–4.840 | dq | 11.3, 1.4 | 0.31\* | H‑6 (lactone O–CH) |
| 2.431 | 2.385–2.480 | dq | 12.2, 6.9 | 0.90 | H‑11 (CH–CH₃) |
| 2.137 | 2.120–2.155 | d | 1.4 | 2.70 | 15‑CH₃ (on C4=C5) |
| 2.036 | 1.998–2.070 | dddd | 13.7, 4.7, 3.6, 2.2 | 1.00 | H‑8eq |
| 1.910 | 1.880–1.940 | ddd | 13.5, 3.8, 2.3 | 1.04 | H‑9eq |
| 1.826 | 1.775–1.875 | qd | 11.9, 3.4 | 1.13 | H‑7 (3 × ~12 Hz) |
| 1.701 | 1.645–1.755 | qd | 12.8, 3.9 | 1.11 | H‑8ax |
| 1.521 | 1.480–1.565 | td | 13.2, 4.6 | 1.14 | H‑9ax |
| 1.335 | 1.320–1.350 | s | – | 3.34 | 14‑CH₃ (quaternary C‑10) |
| 1.283 | 1.265–1.300 | d | 6.9 | 2.97 | 13‑CH₃ |

Not analyte: **7.282 (s, CHCl₃)** and **0.000 (s, TMS)** — excluded from the table/JSON.

Notes
- Σ integrals = 17.3 of the expected 18 H. \*H‑6 is strongly attenuated because the presaturation carrier sits at 4.726 ppm, only ~40 Hz away; D1 = 2 s also makes the data only semi‑quantitative (olefinic H‑1/H‑2 read 0.76–0.91 H).
- The "dq" of H‑6 (1.4 Hz) and the 1.4 Hz doublet of the 2.137 CH₃ are the same mutual homoallylic coupling — the CH₃ quartet on H‑6 is only partially resolved (its lines are 1.9 Hz wide vs 1.2 Hz for the olefinics).
- The pattern (2 olefinic d, J = 9.9; O–CH d, J = 11.3; CH₃ s + CH₃ d, J = 6.9 + vinyl CH₃ d, J = 1.4; 3 ring CH₂) matches **α‑santonin** in CDCl₃.

```json
{"peaks": [{"shift": 6.701, "range": [6.660, 6.745], "mult": "d", "J": [9.9], "integral": 0.91}, {"shift": 6.256, "range": [6.225, 6.290], "mult": "d", "J": [9.9], "integral": 0.76}, {"shift": 4.806, "range": [4.775, 4.840], "mult": "dq", "J": [11.3, 1.4], "integral": 0.31}, {"shift": 2.431, "range": [2.385, 2.480], "mult": "dq", "J": [12.2, 6.9], "integral": 0.90}, {"shift": 2.137, "range": [2.120, 2.155], "mult": "d", "J": [1.4], "integral": 2.70}, {"shift": 2.036, "range": [1.998, 2.070], "mult": "dddd", "J": [13.7, 4.7, 3.6, 2.2], "integral": 1.00}, {"shift": 1.910, "range": [1.880, 1.940], "mult": "ddd", "J": [13.5, 3.8, 2.3], "integral": 1.04}, {"shift": 1.826, "range": [1.775, 1.875], "mult": "qd", "J": [11.9, 3.4], "integral": 1.13}, {"shift": 1.701, "range": [1.645, 1.755], "mult": "qd", "J": [12.8, 3.9], "integral": 1.11}, {"shift": 1.521, "range": [1.480, 1.565], "mult": "td", "J": [13.2, 4.6], "integral": 1.14}, {"shift": 1.335, "range": [1.320, 1.350], "mult": "s", "J": [], "integral": 3.34}, {"shift": 1.283, "range": [1.265, 1.300], "mult": "d", "J": [6.9], "integral": 2.97}]}
```