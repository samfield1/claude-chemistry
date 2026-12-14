# Processing summary

**Acquisition** (from `acqus`): Bruker, ¹H, SFO1 = 499.8423 MHz (500 MHz), SW = 6493.5 Hz (12.99 ppm), TD = 19478 (9739 complex pts, AQ ≈ 1.5 s), NS = 16, `zgcppr`, DSPFVS 20 / GRPDLY 67.986, solvent CDCl₃.

**Pipeline**
1. Read FID, **digital-filter / group-delay correction** applied as a first-order phase of −360·GRPDLY° after the transform (cleaner than truncating the FID).
2. Apodization: exponential, LB = 0.3 Hz → zero-fill to 64k → FT → reverse.
3. **Phasing**: PH0/PH1 fitted by minimising the dispersive (antisymmetric) component of three isolated lines (CHCl₃ 7.26, chain CH₂ 1.26, TMS 0.00); result **p0 = +73.0°, p1 = +111.7°** (on top of the group-delay ramp). An independent ACME entropy minimisation gave the same optimum within ~5°.
4. **Baseline**: nmrglue median/“signal-free point” corrector (wd = 200); residual baseline offset is 6 × 10⁻⁶ of the tallest peak.
5. **Referencing**: TMS singlet set to 0.000 ppm — this puts residual CHCl₃ at 7.266 ppm ✓ (independent check).
6. Noise σ = 6.2 × 10³ (9–10.5 ppm window); peak picking at >20σ, integrals by summation over the regions below. A separate Lorentz→Gauss resolution-enhanced transform (LB −1.5 / GB 2.5 Hz, 128k) was used only to read off J values.

Spectrum saved as **`spectrum.png`** (full view + 4 zoom panels with shaded integration regions and cumulative integral traces). Text preview:

```
                                                                                             |                        
                                                                                             |                        
                                                                                             |                        
                                                                                             |    #            #      
          #                                                                                  |    |            |      
          |                                                ##                     #          |    |#           |      
          |                   ##  ##                  #    ||          #          |        # |    ||           |      
          |                   ||  ||                  ||   ||          |          |  #     ||||   ||           |      
          |                   ||  ||                  ||   ||         #|          |#|||#   |||||##||#         #|      
       # #|  #                ||# ||                  ||   ||##       ||#         ||||||#  ||||||||||#########||####  
#######|#||##|################|||#||############### ##||###||||##### #|||##   ## #|||||||# |||||||||||||||||||||||||##
----------------------------------------------------------------------------------------------------------------------
8            7             6             5             4             3             2             1             0   ppm
```

The pattern (trans‑CH=CH at 5.76/5.48 with J = 15.4 Hz, CHOH at 4.04, diastereotopic CH₂OH dd’s at 3.69/3.63 with Jgem = 10.9 Hz, CH–NH₂ at 2.87, allylic q at 2.06, long‑chain CH₂ 22 H at 1.26, CH₃ t at 0.88) is **sphingosine** (D‑erythro‑sphingosine, C₁₈H₃₇NO₂) — 33 non‑exchangeable + 4 exchangeable H.

# Peak table

Integrals normalised to the CH₃ triplet = 3.00 H.

| δ (ppm) | Range (ppm) | Mult. | J (Hz) | Integral (H) | Assignment |
|---|---|---|---|---|---|
| 7.266 | 7.22–7.30 | s | – | 0.59 | residual CHCl₃ (solvent) |
| 5.763 | 5.69–5.84 | dt | 15.4, 6.8 | 0.98 | H5, =CH–CH₂ |
| 5.476 | 5.40–5.55 | dd | 15.4, 7.2 | 0.97 | H4, =CH–CH(OH) |
| 4.043 | 3.98–4.10 | t (app) | 6.5 | 0.99 | H3, CH–OH |
| 3.686 | 3.655–3.735 | dd | 10.9, 4.6 | 1.07 | H1a, CH₂OH |
| 3.630 | 3.585–3.655 | dd | 10.9, 5.9 | 1.11 | H1b, CH₂OH |
| 2.865 | 2.81–2.92 | q (app, ddd) | 5.4 | 1.04 | H2, CH–NH₂ |
| 2.059 | 2.005–2.115 | q | 7.2 | 2.30 | H6, allylic CH₂ |
| ~1.85 | 1.50–2.01 | br m | – | 3.21 | 2 × OH + NH₂ (exchangeable, broad) |
| 1.363 | 1.305–1.46 | m | – | 1.67 | H7, CH₂ |
| 1.256 | 1.09–1.305 | m (br) | – | 22.18 | (CH₂)ₙ chain |
| 0.881 | 0.835–0.925 | t | 6.8 | 3.00 | H18, CH₃ |
| 0.000 | −0.06–0.07 | s | – | (ref) | TMS |

Notes: the 5.48/5.76 pair shares J = 15.4 Hz → *trans* (E) double bond. The two 3.6–3.7 dd’s share Jgem = 10.9 Hz → diastereotopic CH₂OH. Aliphatic envelope integrates ~2 H high vs. theory (22 H expected for 1.09–1.46), consistent with a small aliphatic impurity/grease; exchangeable protons (4 H expected) read 3.2 H because they are broad and partly exchanged.

```json
{"peaks": [{"shift": 7.266, "range": [7.22, 7.30], "mult": "s", "J": [], "integral": 0.59}, {"shift": 5.763, "range": [5.69, 5.84], "mult": "dt", "J": [15.4, 6.8], "integral": 0.98}, {"shift": 5.476, "range": [5.40, 5.55], "mult": "dd", "J": [15.4, 7.2], "integral": 0.97}, {"shift": 4.043, "range": [3.98, 4.10], "mult": "t", "J": [6.5], "integral": 0.99}, {"shift": 3.686, "range": [3.655, 3.735], "mult": "dd", "J": [10.9, 4.6], "integral": 1.07}, {"shift": 3.630, "range": [3.585, 3.655], "mult": "dd", "J": [10.9, 5.9], "integral": 1.11}, {"shift": 2.865, "range": [2.81, 2.92], "mult": "q", "J": [5.4], "integral": 1.04}, {"shift": 2.059, "range": [2.005, 2.115], "mult": "q", "J": [7.2], "integral": 2.30}, {"shift": 1.848, "range": [1.50, 2.005], "mult": "br m", "J": [], "integral": 3.21}, {"shift": 1.363, "range": [1.305, 1.46], "mult": "m", "J": [], "integral": 1.67}, {"shift": 1.256, "range": [1.09, 1.305], "mult": "m", "J": [], "integral": 22.18}, {"shift": 0.881, "range": [0.835, 0.925], "mult": "t", "J": [6.8], "integral": 3.00}, {"shift": 0.000, "range": [-0.06, 0.07], "mult": "s", "J": [], "integral": 1.05}]}
```