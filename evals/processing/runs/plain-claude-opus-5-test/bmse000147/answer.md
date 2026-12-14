## Processing (what I did)

| step | detail |
|---|---|
| read | Bruker `fid` + `acqus`: TD 32768 → 16384 complex pts, SW 4807.69 Hz (12.02 ppm), SFO1 400.131881 MHz, NS = 1, D₂O, zg |
| digital filter | DSPFVS 12 / DECIM 32 → group delay 72.125 pts removed (first 72 pts discarded, 0.125 pt residual absorbed into p1) |
| window / zero-fill | exponential, LB = 0.3 Hz; zero-fill to 64 k; first point halved |
| FT | complex FT, spectrum reversed so δ decreases left→right; axis referenced from SFO1/O1 (carrier = 4.70 ppm) |
| phase | p0 = −29.3°, p1 = −32.3°. Obtained by zeroing the antisymmetric (dispersive) wings of the three isolated singlets (HDO 4.81, 3.04, 2.23) and linear-fitting their local phases → fit was linear to <0.5° (an ACME entropy autophase gave the same spectrum) |
| baseline | peak-masked (dilated) + smoothing-spline fit through signal-free points, subtracted. Residual offset <0.1 % of a CH₃ integral |
| referencing | sharp 1.43 Hz singlet at −0.1068 ppm on the carrier scale = **DSS** (its CH₂ multiplets show up at the matching offsets 0.53 / 1.65 / 2.80, and the 9H/CH₃ integral ratio = 0.016 ≈ 0.5 mM DSS / 100 mM analyte, the standard BMRB metabolomics sample). So SR = **+0.1068 ppm** was applied → DSS = 0.000, HDO = 4.809 ppm (consistent with ≈298 K) |

Noise (rms) = 181, line width 1.4–1.6 Hz, S/N(CH₃) ≈ 4000:1. Full figure saved as **`spectrum.png`** (full spectrum + aromatic/CH₃/DSS insets).

```
FULL SPECTRUM  (vertical clipped at CH3 height; HDO at 4.81 runs off-scale)
|                                         #                                                   
|                                         #                                                   
|                                         #                      ##         #                 
|                                         #                      ##         #                 
|                                         #                      ##         #                 
|                                         #                      ##         #                 
|                                         #                      ##         #                 
|                                         #                      ##         #                 
|     #  #                                #                      ##         #                 
|     ## #                                #                      ##         #                 
+----------------------------------------------------------------------------------------------
 8.0      7.16      6.32      5.48      4.64      3.80      2.96      2.12      1.28     0.44  ppm

AROMATIC 7.30-7.65 ppm
|                                                                                     #                      
|                     ##                                                             ##                      
|                     ##    ##                                                       ##    ##                
|                     ##    ##                                                      ###    ##                
|                     ###   ##                                                      ###   ###                
|                    ####  ###       #     #                                        ###   ###                
|                    ####  ###       ##   ##                                        ####  ###                
|                #   ####  ###      ###   ###                                      ##### #####               
|               ##   ##### ####     ####  ###                                      ###########               
|              #################    #### ####   ##                                 ###########               
|             ###################  ################                               ##############             
+------------------------------------------------------------------------------------------------------------
 7.65          7.60           7.55           7.50          7.45           7.40          7.35           7.30
```

## Peak table (integrals normalised to the 2.232 CH₃ = 3.00 H)

| # | δ (ppm) | range integrated (ppm) | mult. | J (Hz) | integral (H) | assignment |
|---|---|---|---|---|---|---|
| 1 | 7.577 | 7.542 – 7.627 | t (app.) | 7.5 | 2.05 | Ar **meta** 2H |
| 2 | 7.515 | 7.482 – 7.542 | t (app.) | 7.5 | 1.02 | Ar **para** 1H |
| 3 | 7.366 | 7.337 – 7.402 | d (app.) | 7.8 | 2.01 | Ar **ortho** 2H |
| 4 | 4.809 | 4.66 – 4.96 | s (br) | – | ≈24 | HDO (solvent) |
| 5 | 3.037 | 3.007 – 3.067 | s | – | 2.99 | N–CH₃ (¹J_CH = 141 Hz from ¹³C satellites at 3.21/2.86) |
| 6 | 2.232 | 2.202 – 2.262 | s | – | 3.00 | C–CH₃ (¹J_CH = 130 Hz, satellites 2.39/1.91) |
| 7 | 1.170 | 1.145 – 1.195 | d | 6.2 | 0.09 | impurity, isopropanol |
| 8 | 0.000 | −0.03 – 0.03 | s | – | 0.05 | DSS (9H, internal reference) |

Notes
- The three aromatic signals are **one second-order AA′BB′C system (mono-substituted phenyl, 5H total: 2.05 + 1.02 + 2.01 = 5.08)**. "t/t/d" are the *apparent* patterns; a full 5-spin density-matrix fit of 7.20–7.56 ppm (rms residual 1.5 % of peak height) gives δ_ortho 7.366, δ_meta 7.577, δ_para 7.515 and **J₂,₃ = 7.84, J₂,₆ = 2.09, J₃,₅ = 1.46, J₂,₄ = 1.11, J₂,₅ = 0.52 Hz**, line width 1.34 Hz.
- Analyte proton count 2:1:2:3:3 = **11 H**; two 3H singlets with ¹J_CH 141 (N–CH₃) and 130 Hz (CH₃ on sp²), plus C₆H₅ and no other CH. That is consistent with a 1-methyl-5-methyl-2-phenylpyrazol-3-one, i.e. **4-aminoantipyrine (ampyrone)** type structure (NH₂ invisible in D₂O) — treat the ID as a suggestion, not a measurement.
- ¹³C satellites (±0.16–0.18 ppm, 0.5 % each) were deliberately left out of the CH₃ windows; small residual ripples near 4.7–4.8 ppm are HDO truncation wiggles, not peaks.
- If you prefer the raw carrier referencing (no SR, HDO = 4.702) subtract 0.107 ppm from every shift above.

```json
{"peaks": [{"shift": 7.577, "range": [7.542, 7.627], "mult": "t", "J": [7.5], "integral": 2.05}, {"shift": 7.515, "range": [7.482, 7.542], "mult": "t", "J": [7.5], "integral": 1.02}, {"shift": 7.366, "range": [7.337, 7.402], "mult": "d", "J": [7.8], "integral": 2.01}, {"shift": 4.809, "range": [4.66, 4.96], "mult": "s", "J": [], "integral": 24.06}, {"shift": 3.037, "range": [3.007, 3.067], "mult": "s", "J": [], "integral": 2.99}, {"shift": 2.232, "range": [2.202, 2.262], "mult": "s", "J": [], "integral": 3.0}, {"shift": 1.17, "range": [1.145, 1.195], "mult": "d", "J": [6.2], "integral": 0.09}, {"shift": 0.0, "range": [-0.03, 0.03], "mult": "s", "J": [], "integral": 0.05}]}
```