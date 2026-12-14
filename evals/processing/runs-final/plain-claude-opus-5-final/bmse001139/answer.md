**Processing (nmrglue, 500 MHz, DMSO‑d₆, zgcppr presat, NS=8, TD=32768)**

| step | what I did |
|---|---|
| digital filter | `remove_digital_filter(truncate=False)` → exact GRPDLY = 67.98 pt shift (no truncation roll) |
| window / ZF / FT | EM 0.3 Hz → zero‑fill to 64 k → FFT → reverse |
| phase | p0 = **+90.9°**, p1 = **+178.6°**. Found by maximizing baseline‑corrected absorption area over the peak mask; cross‑checked against the isolated lines at 9.00 and 0.66 ppm — residual line asymmetry ≤ 1 % at *both* ends of the spectrum (naive ACME/peak‑top phasing failed here because the lines start out almost purely dispersive) |
| baseline | peak mask (|S| > 8σ, dilated) → cubic spline through 400 segment medians. Residual baseline offset 0.00 ± 0.005 % of max in all empty windows |
| referencing | TMS line at 0.0002 ppm (axis shifted −0.005 ppm); DMSO‑d₅ then 2.506, HDO 3.367 ✓ |

**Spectrum:** `spectrum.png` (full spectrum with shaded integral regions + integral values, plus a strip of expansions of every multiplet). Linewidth 1.6–2.1 Hz, S/N > 10⁵.

**Peak table** (integrals normalized to the 0.66 ppm singlet = 3.00 H)

| δ (ppm) | range (ppm) | mult | J (Hz) | integral | ≈ H |
|---|---|---|---|---|---|
| 9.000 | 8.96–9.05 | s (br, phenol OH) | – | 0.89 | 1 |
| 7.031 | 7.00–7.07 | d | 8.5 | 1.05 | 1 |
| 6.501 | 6.47–6.54 | dd | 8.4, 2.5 | 1.02 | 1 |
| 6.427 | 6.40–6.46 | d | 2.4 | 1.01 | 1 |
| 4.691 | 4.67–4.72 | d (OH) | 4.9 | 0.13 | (1)* |
| 4.622 | 4.59–4.65 | d (OH) | 5.2 | 0.43 | (1)* |
| 3.834 | 3.79–3.88 | m (6 lines, w ≈ 20 Hz) | ~8.8, 5.3, 5.2 | 1.04 | 1 |
| 3.288 | 3.25–3.33 | t (1:2:1) | 5.2 | 1.07 | 1 |
| 2.694 | 2.63–2.78 | m (2 overlapping ddd) | – | 2.09 | 2 |
| 2.206 | 2.16–2.26 | m | – | 1.01 | 1 |
| 2.098 | 2.05–2.15 | m | – | 1.02 | 1 |
| 1.723 | 1.61–1.81 | m | – | 3.07 | 3 |
| 1.412 | 1.35–1.47 | m | – | 2.03 | 2 |
| 1.244 | 1.16–1.34 | m | – | 4.13 | 4 |
| 0.657 | 0.62–0.70 | s (CH₃) | – | 3.00 | 3 |

\*The two OH doublets sit right next to the presaturation frequency (O1 = 4.75 ppm), so they are partially saturated — their integrals are not quantitative (the 9.00 OH is also slightly low from exchange relay).

Not analyte (excluded above): HDO 3.367 (0.37), DMSO‑d₅ 2.506 quintet (0.40), TMS 0.000; the small lines at 7.178/6.870 and 0.785/0.532 are ¹³C satellites (¹J_CH ≈ 158 and 125 Hz) of the 7.03 and 0.66 signals.

Total = 21 CH protons + 3 exchangeable OH = **24 H**, with 3 aromatic (d 8.5 / dd 8.4,2.5 / d 2.4 = 1,2,4‑pattern of a 3‑hydroxy‑estrane A‑ring), a benzylic 2H at 2.69, two CH–O (3.83, 3.29) each coupled to an OH doublet, and an 18‑CH₃ singlet at 0.66 — i.e. the data are fully consistent with **estriol (C₁₈H₂₄O₃)**.

```json
{"peaks": [
 {"shift": 9.000, "range": [8.96, 9.05], "mult": "s",  "J": [],          "integral": 0.89},
 {"shift": 7.031, "range": [7.00, 7.07], "mult": "d",  "J": [8.5],       "integral": 1.05},
 {"shift": 6.501, "range": [6.47, 6.54], "mult": "dd", "J": [8.4, 2.5],  "integral": 1.02},
 {"shift": 6.427, "range": [6.40, 6.46], "mult": "d",  "J": [2.4],       "integral": 1.01},
 {"shift": 4.691, "range": [4.67, 4.72], "mult": "d",  "J": [4.9],       "integral": 0.13},
 {"shift": 4.622, "range": [4.59, 4.65], "mult": "d",  "J": [5.2],       "integral": 0.43},
 {"shift": 3.834, "range": [3.79, 3.88], "mult": "m",  "J": [],          "integral": 1.04},
 {"shift": 3.288, "range": [3.25, 3.33], "mult": "t",  "J": [5.2],       "integral": 1.07},
 {"shift": 2.694, "range": [2.63, 2.78], "mult": "m",  "J": [],          "integral": 2.09},
 {"shift": 2.206, "range": [2.16, 2.26], "mult": "m",  "J": [],          "integral": 1.01},
 {"shift": 2.098, "range": [2.05, 2.15], "mult": "m",  "J": [],          "integral": 1.02},
 {"shift": 1.723, "range": [1.61, 1.81], "mult": "m",  "J": [],          "integral": 3.07},
 {"shift": 1.412, "range": [1.35, 1.47], "mult": "m",  "J": [],          "integral": 2.03},
 {"shift": 1.244, "range": [1.16, 1.34], "mult": "m",  "J": [],          "integral": 4.13},
 {"shift": 0.657, "range": [0.62, 0.70], "mult": "s",  "J": [],          "integral": 3.00}
]}
```