## Processing

| step | what I did |
|---|---|
| read | `TD` 32768 (16384 complex), `SW_h` 7002.8 Hz (14.01 ppm), `SFO1` 499.84235 MHz, AQ 2.34 s, `PULPROG zgpr`, NS 4, CDCl₃ |
| group delay | `DECIM 24 / DSPFVS 12` → GRPDLY = 70.17 pts; dropped the 70 leading points (nmrglue's fractional correction was doubling the residual tilt, so I did it the robust way) |
| window | exponential, LB = 0.3 Hz |
| FT | zero‑fill to 64 k, first point ×0.5, FT + Bruker reverse |
| phase | PH0 = **+49.3°**, PH1 = **−49.6°** — fitted from the two *isolated* singlets (TMS 0.00 and CHCl₃ 7.27) by lineshape‑symmetry; the small PH1 is exactly the leftover 0.17‑point group delay |
| baseline | automatic signal masking (local‑σ + median), piecewise‑median nodes, smoothed interpolation — this removes the big presaturation/filter roll (edges were at −7 × 10⁴, now flat to <0.5 % of noise) |
| reference | TMS → 0.000 ppm (CHCl₃ then falls at 7.274) |
| quality | FWHM 1.2 Hz (TMS), noise σ = 7.4 × 10², ¹³C satellites resolved on both methyls (¹J꜀ₕ = 126 Hz) |

Full-resolution figure written to **`spectrum.png`** (full spectrum with shaded integral regions + expansions of 6.8/4.8/2.5/1.8 ppm). Text overview:

```
                                                                 #
                                                                 #            <- 1.79/1.75 (CH3 x2)
                                                                 #
                                                        ##      ##
                                      #                 ##      ##
           #                          ##             ## ##      ##
    #      #                          ##            ######      ##       #
    #      #                          ##            #######     ###      #
    #      ##                         ##            ########    #####   ###
+---------+---------+---------+---------+---------+---------+---------+---------+
7.6       6.9       6.2       5.4       4.7       4.0       3.3       2.6   1.9   1.1   0.4
  CHCl3   H-3      =CH2(H2O presat)                        H-4/5/6 (5H)   CH3  TMS
```

The pattern is **carvone** (2‑methyl‑5‑isopropenyl‑cyclohex‑2‑enone, C₁₀H₁₄O, 14 H) and the extracted *J*‑set is fully self‑consistent around the ring.

## Peak table

Integrals normalised to the two methyls = 6.00 H (they are intense, clean and far from the presat).

| # | δ (ppm) | region (ppm) | mult | J (Hz) | integral | nominal | assignment |
|---|---|---|---|---|---|---|---|
| 1 | 6.757 | 6.700–6.805 | ddq | 5.9, 2.6, 1.4 | 0.87 | 1 H | H‑3, ring =CH |
| 2 | 4.809 | 4.784–4.838 | m (br s) | ≤2 unresolved | 0.58 * | 1 H | =CH₂ |
| 3 | 4.759 | 4.736–4.784 | m (br s) | ≤2 unresolved | 0.37 * | 1 H | =CH₂ |
| 4 | 2.688 | 2.634–2.760 | dddd | 13.4, 10.8, 4.4, 3.7 | 0.90 | 1 H | H‑5 (CH) |
| 5 | 2.586 | 2.523–2.634 | ddd | 16.0, 3.8, 1.6 | 1.06 | 1 H | H‑6eq |
| 6 | 2.447 | 2.399–2.523 | ddd | 18.2, 5.7, 4.3 | 1.14 | 1 H | H‑4eq |
| 7 | 2.352 | 2.234–2.399 † | dd | 16.0, 13.3 | 1.05 | 1 H | H‑6ax |
| 8 | 2.289 | 2.234–2.399 † | ddd | 18.1, 10.9, 3.0 | 1.05 | 1 H | H‑4ax |
| 9 | 1.789 | 1.772–1.835 | s (br) | ~1.6 allylic, unres. | 3.06 | 3 H | 2‑CH₃ |
| 10 | 1.755 | 1.712–1.772 | s (br) | ~1.4 allylic, unres. | 2.94 | 3 H | C(=CH₂)CH₃ |
| – | 7.274 | 7.235–7.315 | s | – | 0.10 | – | CHCl₃ |
| – | 0.000 | −0.04–0.04 | s | – | 0.08 | – | TMS |

† peaks 7 and 8 overlap; the 2.234–2.399 window integrates to **2.10 H** and was split 1:1 by a two‑multiplet Lorentzian deconvolution (rms 7 % of peak height), which is what gave their individual δ and J.

**Caveats worth knowing:** (i) `zgpr` presaturation sits at 4.67 ppm (O1 = 2349.7 Hz), only 44 and 69 Hz from the two =CH₂ lines — they are partially saturated, which is why their integrals (0.37, 0.58) are low, the nearer one more so. Don't read those as real stoichiometry. (ii) D1 = 1 s with NS = 4, so all integrals carry ±5–10 % from incomplete relaxation; the 5 aliphatic H sum to 5.20 and H‑3 to 0.87 instead of exactly 5 and 1. (iii) The 2.2–2.8 envelope is partly second‑order, so the fitted J's are good to ~±0.3 Hz.

```json
{"peaks": [
  {"shift": 6.757, "range": [6.700, 6.805], "mult": "ddq", "J": [5.9, 2.6, 1.4], "integral": 0.87},
  {"shift": 4.809, "range": [4.784, 4.838], "mult": "m", "J": [], "integral": 0.58},
  {"shift": 4.759, "range": [4.736, 4.784], "mult": "m", "J": [], "integral": 0.37},
  {"shift": 2.688, "range": [2.634, 2.760], "mult": "dddd", "J": [13.4, 10.8, 4.4, 3.7], "integral": 0.90},
  {"shift": 2.586, "range": [2.523, 2.634], "mult": "ddd", "J": [16.0, 3.8, 1.6], "integral": 1.06},
  {"shift": 2.447, "range": [2.399, 2.523], "mult": "ddd", "J": [18.2, 5.7, 4.3], "integral": 1.14},
  {"shift": 2.352, "range": [2.234, 2.399], "mult": "dd", "J": [16.0, 13.3], "integral": 1.05},
  {"shift": 2.289, "range": [2.234, 2.399], "mult": "ddd", "J": [18.1, 10.9, 3.0], "integral": 1.05},
  {"shift": 1.789, "range": [1.772, 1.835], "mult": "s", "J": [], "integral": 3.06},
  {"shift": 1.755, "range": [1.712, 1.772], "mult": "s", "J": [], "integral": 2.94}
]}
```