## Processing

| step | what I did |
|---|---|
| read | Bruker `fid`, TD = 32768 (16 384 complex), SW = 4807.7 Hz (12.02 ppm), SFO1 = 400.1319 MHz, NS = 4, `zgpr` (presat), CDCl₃ |
| digital filter | group‑delay removed (DECIM 32 / DSPFVS 12) |
| window / zf | EM, LB = 0.3 Hz; zero‑fill to 64 k; first point ×0.5 |
| FT | complex FT, reversed to Bruker convention |
| phase | PH0 = **+172.6°**, PH1 = **−45.1°** — fitted by weighted least squares to the phase of the complex integrals of 7 isolated lines (ACME autophase converged to a 90°‑wrong minimum, so it was discarded). All peaks are purely absorptive afterwards |
| baseline | automatic peak masking (median filter + 8σ + dilation) then a penalized‑least‑squares (Whittaker, λ = 10⁶) smoother through the signal‑free points. Residual baseline: mean ≈ 0, σ ≈ 340 (0.002 % of the tallest line) |
| reference | TMS singlet set to 0.000 ppm (−0.050 ppm from the carrier‑derived axis). Residual CHCl₃ then falls at 7.234 ppm |
| J analysis | repeated with a Lorentz→Gauss resolution enhancement (LB = −4 Hz, GB = 2.5 Hz); TMS line width 0.9 Hz, aromatic lines 3.1–4.1 Hz |

Figure written to **`spectrum.png`** (full spectrum with shaded integral regions + expansions + resolution‑enhanced insets). Quick-look:

```
  1H 400 MHz  CDCl3   (sqrt intensity scale)
                                                                                                         |    
                                                                                                         |    
                                                                                                         |    
                                                                                                         |    
                                                                                                         |    
                                                                                                         |    
                                                                                                         |    
                                                                                                         |    
                                                                                                         |    
                                                                                                         |    
                                                                                                         |    
                                                                         |                               |    
                                                                         |                               |    
                                                                         |                              ||    
                                                                         |                              ||    
                                                                         |                              ||    
                                                                         |                              ||    
          | |                                                            |                              ||    
        ||| |||                                                          |                              ||    
        ||| ||||                                                         ||           |                 ||    
        ||| ||||                                                         ||           |                 ||    
       :|||:||||                                                       ::||:          |  :             :||:   
  ------------------------------------------------------------------------------------------------------------
     8            7           6           5            4           3            2           1            0    
```

## Peak table

Integrals normalised to the methyl singlet = 3.00 H.

| δ / ppm | region / ppm | mult | J / Hz | integral (H) | assignment |
|---|---|---|---|---|---|
| 7.787 | 7.766 – 7.812 | d | 7.9 | 0.94 | peri‑H (H‑8) |
| 7.744 + 7.735 | 7.705 – 7.766 | two overlapping d | 7.9 ; 8.3 | 1.75 | H‑5, H‑4 |
| 7.605 | 7.572 – 7.642 | br s | – (unresolved ≈1.6, 0.8) | 0.86 | H‑1 |
| 7.413 | 7.362 – 7.462 | m (2 × ddd, symmetric about 7.413) | ≈8.2, 6.8, 1.4 | 1.80 | H‑6, H‑7 |
| 7.308 | 7.283 – 7.337 | dd | 8.4, 1.6 | 0.86 | H‑3 |
| 2.508 | 2.468 – 2.548 | s | – | 3.00 (ref) | Ar‑CH₃ |
| 7.234 | 7.205 – 7.262 | s | – | 0.14 | residual CHCl₃ |
| 2.693 | 2.672 – 2.712 | s | – | 0.04 | ~1 % 1‑methylnaphthalene impurity |
| 1.506 | 1.472 – 1.542 | s | – | 0.13 | H₂O |
| 0.000 | −0.20 – 0.26 | s | – | 7.27 | TMS (+ ¹³C satellites at ±59 Hz) |

**Notes**

* The pattern 3 : 1 : 2 : 1 aromatic + 3 H singlet at 2.51 ppm is **2‑methylnaphthalene** (C₁₁H₁₀, 10 H).
* The aromatic block integrates to 6.2 H rather than 7.0 H against CH₃ = 3 H. The relative aromatic ratios are exactly 3.1 : 1.0 : 2.1 : 1.0, so this is a *relaxation* artefact, not an integration error: d1 = 2 s + AQ = 3.4 s is not ≥5·T₁ for the aromatic CH's, while the methyl is fully relaxed. Normalising instead to the H‑1 singlet = 1 H gives CH₃ = 3.54 H.
* ¹³C satellites are visible on CH₃ (2.351/2.666 ppm, ¹J = 127 Hz) and TMS (±59 Hz, ¹J = 118 Hz); small lines at 7.86–8.06 ppm belong to the 1‑methylnaphthalene impurity.
* The 7.41 ppm 2 H multiplet is second‑order (H‑6/H‑7 nearly isochronous, pattern exactly symmetric about 2986.0 Hz), so its J's are approximate.

```json
{"peaks": [{"shift": 7.787, "range": [7.766, 7.812], "mult": "d", "J": [7.9], "integral": 0.94}, {"shift": 7.740, "range": [7.705, 7.766], "mult": "d+d (overlapping)", "J": [7.9, 8.3], "integral": 1.75}, {"shift": 7.605, "range": [7.572, 7.642], "mult": "br s", "J": [], "integral": 0.86}, {"shift": 7.413, "range": [7.362, 7.462], "mult": "m", "J": [8.2, 6.8, 1.4], "integral": 1.80}, {"shift": 7.308, "range": [7.283, 7.337], "mult": "dd", "J": [8.4, 1.6], "integral": 0.86}, {"shift": 2.508, "range": [2.468, 2.548], "mult": "s", "J": [], "integral": 3.00}, {"shift": 7.234, "range": [7.205, 7.262], "mult": "s", "J": [], "integral": 0.14}, {"shift": 2.693, "range": [2.672, 2.712], "mult": "s", "J": [], "integral": 0.04}, {"shift": 1.506, "range": [1.472, 1.542], "mult": "s", "J": [], "integral": 0.13}, {"shift": 0.000, "range": [-0.20, 0.26], "mult": "s", "J": [], "integral": 7.27}]}
```