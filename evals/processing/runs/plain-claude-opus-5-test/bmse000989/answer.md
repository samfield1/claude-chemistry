## Processing

| step | what I did |
|---|---|
| read | `TD`=32768 → 16384 complex pts, `SW`=8012.8 Hz (16.03 ppm), `SFO1`=499.8424 MHz, `BF1`=499.84, DMSO‑*d6*, NS=8, D1=2 s, AQ=2.04 s |
| digital filter | DSP group delay `GRPDLY`=67.984 removed exactly as a frequency‑domain phase ramp (no point truncation → no residual linear phase from the filter) |
| window / zf | exponential, LB = 0.5 Hz; zero‑filled 16k → 64k (0.122 Hz/pt); first point ×0.5 |
| FT | complex FFT, reversed to Bruker ppm order |
| phase | automatic (negative‑lobe/entropy minimisation, then verified on isolated lines): **PH0 = +75.2°, PH1 = +105.1°** (ramp over the full 8.0 kHz) |
| baseline | iterative peak‑masked piecewise‑median + smoothing; residual offsets < 0.02 % of the tallest line in all signal‑free windows |
| referencing | sharp line at δ ≈ 0 set to **TMS = 0.000 ppm** (then residual DMSO‑*d5* = 2.517, H₂O = 3.37) |
| S/N | noise (12.5–13.5 ppm) = 6.3·10⁴; tallest peak = 2.67·10⁸ → S/N ≈ 4200 |

Full spectrum written to **`spectrum.png`** (full view + insets for each multiplet). Text preview (√‑scaled intensity, 12 → 0 ppm):

```
                                                                                                 |                    
                                                                                                 |                    
                                                                                                 |                    
                                                                                                 |                    
                                                                                                 |                    
                                                                                                 |                    
                                                                                                ||                    
                                                                                   |            ||                    
                                       |                                           |            ||                    
                                     |||                                           |            ||                    
                                     |||                        |                  |     |      ||               |    
                                     |||                        ||                 |     |      ||               |    
        ||                           |||                        ||                 |     |      |||              |    
        ||                           |||                        ||               | |     |     |||||             |    
----------------------------------------------------------------------------------------------------------------------
12       11       10        9        8         7        6         5        4        3         2        1         0  ppm
  (OH)              (ArH 4H)                      (=CH)        (H2O)(CH2)   (DMSO)   (2xCH3)        (TMS)
```

## Peak picking / multiplet analysis

49 lines above 8σ. After removing ¹³C satellites (±63 Hz pairs at 8.16/8.13, 7.68/7.60, 1.845/1.594, 1.753/1.503), solvent (DMSO quintet 2.517, H₂O 3.37) and TMS, seven analyte multiplets remain. J values come from least‑squares Lorentzian multiplet fits (rms residual 0.6–5 % of peak height):

* 7.98 cluster = **two overlapping dd**: 7.9878 (J = 7.4, 1.3) + 7.9672 (J = 7.7, 1.4)
* 7.81 cluster = **two overlapping td**: 7.8327 (J = 7.5, 1.5) + 7.7831 (J = 7.5, 1.4) — mutual "roofing" (Δν/J ≈ 3) distorts the 1:2:1 intensities
* 5.124 fits a **tqq**: J = 7.21 (CH₂), 1.66 and 1.20 (allylic to the two CH₃)
* 3.160 **d**, J = 7.24, plus unresolved 0.98 Hz allylic fine structure
* 1.721 / 1.630: broad singlets (FWHM 3.3 / 3.8 Hz vs 1.2 Hz for TMS) → unresolved allylic coupling

## Table

Integrals normalised so that the 13 non‑exchangeable protons sum to 13.

| δ (ppm) | range (ppm) | mult. | J (Hz) | integral | nominal H | assignment |
|---|---|---|---|---|---|---|
| 11.046 | 11.25–10.85 | br s (FWHM 12.5 Hz) | – | 0.48 | 1 | enolic O**H** (exchanging) |
| 7.977 | 8.030–7.915 | m (2 × dd) | 7.7, 1.4 | 1.69 | 2 | peri ArH (H5/H8) |
| 7.808 | 7.885–7.725 | m (2 × td) | 7.5, 1.4 | 2.07 | 2 | ArH (H6/H7) |
| 5.124 | 5.175–5.070 | tq | 7.2, 1.4 | 0.86 | 1 | =C**H** |
| 3.160 | 3.220–3.100 | d | 7.2 | 2.21 | 2 | Ar–C**H₂**– |
| 1.721 | 1.780–1.672 | s (br, allylic) | ~1.4 (unres.) | 2.96 | 3 | =C(C**H₃**)₂ |
| 1.630 | 1.672–1.578 | s (br, allylic) | ~1.2 (unres.) | 3.20 | 3 | =C(C**H₃**)₂ |

Non‑table lines: DMSO‑*d5* 2.517 (quintet, 1.8 Hz, 0.34), H₂O 3.37 (0.18), TMS 0.000 (0.14).

**Caveats on the integrals:** the recycle time is only ~4.05 s (D1 2 s + AQ 2.04 s), so long‑T₁ protons are partly saturated — that is why the two peri ArH (1.69) and the olefinic CH (0.86) read low while CH₂/CH₃ read slightly high; the OH (0.48) is additionally lost to exchange with the 3.37 ppm water. The pattern 4 ArH : 1 =CH : 2 CH₂ : 6 CH₃ : 1 OH (C₁₅H₁₄O₃) is what the data describe — a 2‑hydroxy‑3‑prenyl‑1,4‑naphthoquinone, i.e. **lapachol**.

```json
{"peaks": [{"shift": 11.046, "range": [10.85, 11.25], "mult": "br s", "J": [], "integral": 0.48}, {"shift": 7.977, "range": [7.915, 8.03], "mult": "m", "J": [7.7, 1.4], "integral": 1.69}, {"shift": 7.808, "range": [7.725, 7.885], "mult": "m", "J": [7.5, 1.4], "integral": 2.07}, {"shift": 5.124, "range": [5.07, 5.175], "mult": "tq", "J": [7.2, 1.4], "integral": 0.86}, {"shift": 3.16, "range": [3.1, 3.22], "mult": "d", "J": [7.2], "integral": 2.21}, {"shift": 1.721, "range": [1.672, 1.78], "mult": "s", "J": [], "integral": 2.96}, {"shift": 1.63, "range": [1.578, 1.672], "mult": "s", "J": [], "integral": 3.2}]}
```