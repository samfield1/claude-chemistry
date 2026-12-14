## Processing

| step | what I did |
|---|---|
| read | `bmse001334/1H` — Bruker, TD 32768 (16 384 complex), SW 8012.82 Hz, SFO1 499.8423 MHz, DMSO‑*d*₆, zgcppr, NS 32 |
| digital filter | removed group delay (GRPDLY = 67.98) before FT |
| window / zf | EM, lb = 0.3 Hz; zero‑filled 16 k → 64 k |
| FT | complex FT + reverse (Bruker order) |
| phase | PH0 = −106.2°, PH1 = −166.5°. Not "auto‑ACME" (it failed badly here) — I took 5 well‑isolated lines (6.73, 6.66, 4.02, 1.11, 0.70), found the zero‑dispersion phase of each from its complex first moment, and fitted those vs. frequency → straight line, residuals ≤ 3° |
| baseline | iterative signal‑masked, block‑median baseline + smoothing interpolation; final baseline is flat to < 0.02 % of the tallest peak (checked at 0.3, 1.4, 2.0, 3.45, 3.88, 4.1, 5.5, 7.5, 10 ppm) |
| reference | DMSO‑*d*₅ quintet centre set to 2.500 ppm (−0.010 ppm shift); H₂O then falls at 3.350 ppm ✓ |

Resulting linewidths 1.5–1.7 Hz, S/N ≈ 3×10⁴. Figure written to **`spectrum.png`** (full spectrum + 4 zoom panels with shaded integral regions + integral trace). Text overview:

```
                                                           |
                                                           |
                                                           |
                                                     |     |
                                                    ||    ||
                                                    ||    ||
                                                    ||    ||
                                                    ||    ||                                 |
       ||                                        |  ||    ||                                 |      |
       ||                                        |  ||    ||              ||                 ||     |
       ||                                        |  ||    ||         |  | |||        |       ||     |
      |||                                       ||||||||| ||||      ||  | |||       ||     |||||   |||
------------------------------------------------------------------------------------------------------------
   7              6              5               4              3               2              1   ppm
```
Nothing above 5×noise anywhere outside 0.6–6.8 ppm (no signals 7–13 ppm, none below 0.5 ppm).

## Peak table (integrals normalised so 1.00 = 1 H)

| δ (ppm) | region integrated | mult. | J (Hz) | integral (nominal H) |
|---|---|---|---|---|
| 6.726 | 6.800–6.690 | s | – | 1.01 (1H) |
| 6.663 | 6.690–6.600 | s | – | 1.02 (1H) |
| 4.019 | 4.075–3.960 | s | – | 0.99 (1H) |
| 3.802 | 3.850–3.762 | d | 7.7 | 5.93 (6H) |
| 3.717 | 3.750–3.690 | d | 2.4 | 5.65 (6H) |
| 3.390 | 3.445–3.368 | d | 9.5 | 5.78 (6H) |
| 3.350 | 3.368–3.325 | s — **H₂O** | – | 6.82 |
| 2.701 | 2.760–2.650 | dd | 13.8, 1.8 | 0.99 (1H) |
| 2.500 | 2.565–2.455 | quint — **DMSO‑*d*₅** | 1.8 | 0.45 |
| 2.369 | 2.418–2.320 | d (AB, roofed) | 13.2 | 0.97 (1H) |
| 2.269 | 2.320–2.225 | m = AB partner (d, 13.2) + dd (13.9, 7.9) | 13.9, 7.9 | 1.99 (2H) |
| 1.673 | 1.740–1.605 | quint (app., 1:4:6:4:1) | 6.9 | 1.01 (1H) |
| 1.112 | 1.215–1.010 | s | – | 2.88 (3H) |
| 0.697 | 0.805–0.590 | d | 7.2 | 2.94 (3H) |

Total for the solute ≈ **32 H**.

Things the data also tells you (from ¹³C satellites, all at the expected 0.55 %):
- 6.726 / 6.663: ¹J_CH ≈ 159 / 158 Hz → sp² (aromatic/olefinic) CH, mutually uncoupled.
- 3.802 / 3.717 / 3.390: ¹J_CH ≈ 144 Hz → O–CH type carbons.
- 1.112 / 0.697: ¹J_CH ≈ 125 Hz → genuine CH₃ groups.
- 4.019: **no** satellites → exchangeable (OH/NH).
- Spin system links: 2.701 (dd 13.8, 1.8) and the dd at 2.269 (13.9, 7.9) are one CH₂; 2.369/2.267 are an isolated AB CH₂ (J 13.2, roofing gives Δν = 51 Hz, consistent); 1.673 is the CH coupled to the 0.697 CH₃.
- Caveat on the three 6 H "doublets": two equal‑intensity, equal‑width lines of 3 H each. A 6 H doublet and two coincidental 3 H singlets (e.g. two OCH₃) are **indistinguishable** in a 1D ¹H spectrum (even the satellite pattern is identical) — J = 2.4 Hz in particular would be an odd coupling, so "two near‑degenerate 3 H singlets" is the more likely reading. I report them as apparent doublets.

```json
{"peaks": [
  {"shift": 6.726, "range": [6.690, 6.800], "mult": "s",  "J": [],            "integral": 1.01},
  {"shift": 6.663, "range": [6.600, 6.690], "mult": "s",  "J": [],            "integral": 1.02},
  {"shift": 4.019, "range": [3.960, 4.075], "mult": "s",  "J": [],            "integral": 0.99},
  {"shift": 3.802, "range": [3.762, 3.850], "mult": "d",  "J": [7.7],         "integral": 5.93},
  {"shift": 3.717, "range": [3.690, 3.750], "mult": "d",  "J": [2.4],         "integral": 5.65},
  {"shift": 3.390, "range": [3.368, 3.445], "mult": "d",  "J": [9.5],         "integral": 5.78},
  {"shift": 3.350, "range": [3.325, 3.368], "mult": "s",  "J": [],            "integral": 6.82},
  {"shift": 2.701, "range": [2.650, 2.760], "mult": "dd", "J": [13.8, 1.8],   "integral": 0.99},
  {"shift": 2.500, "range": [2.455, 2.565], "mult": "quint", "J": [1.8],      "integral": 0.45},
  {"shift": 2.369, "range": [2.320, 2.418], "mult": "d",  "J": [13.2],        "integral": 0.97},
  {"shift": 2.269, "range": [2.225, 2.320], "mult": "m",  "J": [13.9, 7.9],   "integral": 1.99},
  {"shift": 1.673, "range": [1.605, 1.740], "mult": "quint", "J": [6.9],      "integral": 1.01},
  {"shift": 1.112, "range": [1.010, 1.215], "mult": "s",  "J": [],            "integral": 2.88},
  {"shift": 0.697, "range": [0.590, 0.805], "mult": "d",  "J": [7.2],         "integral": 2.94}
]}
```