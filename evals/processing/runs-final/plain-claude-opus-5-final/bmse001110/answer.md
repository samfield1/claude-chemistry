## Processing

Read with nmrglue from `./bmse001110/1H` (Bruker: TD = 32768 complex→16384, SW = 8012.8 Hz, SFO1 = 499.8424 MHz, solvent DMSO, `zgcppr`, NS = 8).

| step | what I did |
|---|---|
| digital filter | `remove_digital_filter(..., truncate=False)` — the non‑truncated group delay (GRPDLY = 67.984) so the fractional point shift isn't left behind as a huge first‑order phase |
| window | exponential, LB = 0.5 Hz (lines are 3–4 Hz wide, so this is gentle) |
| zero‑fill / FT | 16384 → 65536, first point ×0.5, complex FT, reverse → 0.122 Hz/pt |
| phase | **p0 = +45.4°, p1 = +178.5°.** Auto‑phase (ACME / min‑negative‑area) ran away on this spectrum (giant HDO line + crowded envelope), so I fit complex Lorentzians to isolated lines (0.59, 0.83, 2.50 DMSO, 7.20, 4.16) and did a weighted circular fit of line phase vs. frequency. Residual: isolated lines phase to 0 ± 5°, and no multiplet shows >2 % negative lobe |
| baseline | signal mask (|S| maximum‑filtered > 5σ) → segment medians → smoothing spline. Validated: every signal‑free window (5.2–6.9, 8–9, 9.5–11.5, −2.5…−0.6, 1.52–1.60, 2.26–2.44 ppm) integrates to < 0.15 H |
| reference | DMSO‑*d*₅ centre line set to 2.500 ppm (−0.0094 ppm from the SFO1/BF1 axis). It really is the solvent quintet: 5 lines, J = 1.8 Hz |
| normalisation | the three methyl signals (0.59 s + 0.83 s + 0.88 d) = 9.00 H; S/N on the 0.59 line ≈ 3000 |

**Spectrum: `spectrum.png`** (full view + two expansions, integrated regions shaded orange with region limits ticked).

Notes: the rising features at 12.65–12.76 and −3.25 ppm are digital‑filter roll‑off at the spectral edges, not peaks. Trace signals at 0.70, 0.47 and −0.01 ppm are each < 0.05 H (impurity/TMS trace) and were left out. The pattern (two 3H singlets at 0.59/0.83, 3H doublet J = 6.5, two CH–O at 3.62 br / 3.17 m, OH doublets, large 1.0–2.1 envelope) is that of a dihydroxy steroid / bile‑acid‑type skeleton.

## Peak table

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) | note |
|---|---|---|---|---|---|
| 7.202 | 7.170–7.240 | t | 4.1 | 0.91 | 1:2:1, on a broad shoulder to 7.30 |
| 4.382 | 4.325–4.445 | br s | – | 0.63 | OH, W½ ≈ 13 Hz |
| 4.161 | 4.118–4.208 | d | 3.2 | 0.74 | OH (J from 2‑Lorentzian fit; apparent line split 2.6) |
| 3.617 | 3.578–3.662 | br s | – | 0.92 | C**H**–OH, W½ ≈ 9 Hz |
| 3.336 | 3.300–3.370 | d | 4.5 | 1.66 | OH, sits on the HDO foot → integral inflated |
| 3.405 | 3.370–3.495 | br s | – | 5.69 | **HDO** (solvent water, not suppressed – presat was at 4.75 ppm) |
| 3.172 | 3.105–3.245 | m | – | 0.91 | C**H**–OH, tt‑like, unresolved (W ≈ 45 Hz) |
| 2.500 | 2.455–2.545 | quint | 1.8 | 0.61 | **DMSO‑*d*₅** residual |
| 2.16 | 2.070–2.250 | m | – | 1.21 | ≥4 overlapping lines |
| 1.80 | 1.535–2.060 | m | – | 7.13 | envelope, ~22 lines |
| 1.25 | 0.995–1.535 | m | – | 11.54 | envelope, ~20 lines |
| 0.96 | 0.915–0.995 | m | – | 0.54 | ~6 Hz spacings |
| 0.876 | 0.843–0.915 | d | 6.5 | 3.43 | CH₃–CH |
| 0.827 | 0.788–0.843 | s | – | 2.70 | CH₃ (quaternary) |
| 0.592 | 0.545–0.668 | s | – | 2.87 | CH₃ (quaternary) |

Integral accuracy is ~±5 % for isolated peaks and ±10–15 % where regions butt against neighbours (0.83/0.88/0.96, and anything near HDO). Total analyte integral (excluding HDO and DMSO) ≈ 35 H.

```json
{"peaks": [{"shift": 7.202, "range": [7.17, 7.24], "mult": "t", "J": [4.1], "integral": 0.91}, {"shift": 4.382, "range": [4.325, 4.445], "mult": "br s", "J": [], "integral": 0.63}, {"shift": 4.161, "range": [4.118, 4.208], "mult": "d", "J": [3.2], "integral": 0.74}, {"shift": 3.617, "range": [3.578, 3.662], "mult": "br s", "J": [], "integral": 0.92}, {"shift": 3.336, "range": [3.3, 3.37], "mult": "d", "J": [4.5], "integral": 1.66}, {"shift": 3.405, "range": [3.37, 3.495], "mult": "br s", "J": [], "integral": 5.69}, {"shift": 3.172, "range": [3.105, 3.245], "mult": "m", "J": [], "integral": 0.91}, {"shift": 2.5, "range": [2.455, 2.545], "mult": "quint", "J": [1.8], "integral": 0.61}, {"shift": 2.16, "range": [2.07, 2.25], "mult": "m", "J": [], "integral": 1.21}, {"shift": 1.8, "range": [1.535, 2.06], "mult": "m", "J": [], "integral": 7.13}, {"shift": 1.25, "range": [0.995, 1.535], "mult": "m", "J": [], "integral": 11.54}, {"shift": 0.96, "range": [0.915, 0.995], "mult": "m", "J": [], "integral": 0.54}, {"shift": 0.876, "range": [0.843, 0.915], "mult": "d", "J": [6.5], "integral": 3.43}, {"shift": 0.827, "range": [0.788, 0.843], "mult": "s", "J": [], "integral": 2.7}, {"shift": 0.592, "range": [0.545, 0.668], "mult": "s", "J": [], "integral": 2.87}]}
```