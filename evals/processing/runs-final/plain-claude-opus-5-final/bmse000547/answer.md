## Processing

| step | what I did |
|---|---|
| read | Bruker `fid` + `acqus`: TD 32768 (16384 cplx), SW 7002.8 Hz (14.01 ppm), SFO1 499.84235 MHz, `zgpr` (presat), D₂O, 300 K, NS 4 |
| DSP | removed Bruker digital-filter group delay (DECIM 24 / DSPFVS 12 → GRPDLY 70.17) |
| window | exponential, LB = 0.3 Hz |
| FT | zero-fill to 64 k, complex FT |
| phase | PH0 = −77.9°, PH1 = −52.3°. Automated (entropy + negative-area) search, then refined so the dispersion of three isolated sharp lines (0.00, 7.25, 2.12 ppm) is zero → residual phase error ≤ ~5° |
| baseline | signal-free points detected from a rolling-σ mask (2.5 × noise), binned medians, smooth interpolation, subtracted. Residual baseline ≈ 0 ± 1 × noise across 8–9.5, 5.5–6.2, 7.5–8 ppm |
| referencing | the narrowest line in the spectrum (FWHM 1.28 Hz) at 0.0585 ppm raw = internal **DSS** → set to 0.000 ppm (SR = −29.3 Hz). Everything below is on that scale |
| noise / resolution | σ = 7 × 10² (peak S/N ≈ 25 000:1); linewidth 1.3 Hz (DSS) |

Files written: **`spectrum.png`** (full + ×8 vertical + zooms on 7.25 / 6.4 / 2.7 / 2.2 ppm) and **`spectrum_aliphatic.png`** (0.8–1.95 ppm expansions).

```
                                                                        #
                                                                                              #    #
                                                                                              #    #
                                                                                              #    #
                                                                                 #            #    ##
                                                                                 #            #    ##
                                                                                 #            #    ##
                                                                                 #            #    ##
                                                                                 #            #    ##
                                                                                 #            #    ##
                                                                                 #            #    ##
                                                                                 #           ##    ##
                                                                                 #           ##    ##
                                                                         #       #           ##### ##
                   ##                                                    #       #     #  # ###### ##
                   ##                                                    #       #    ##  # ###### ##
       #           ##                                                    #       #    ## ######### ##
       #           ##                                                    ##      ##   ## ######### ##           #
       #          ###                                                    ##   #  ##   ## ######### ##           #
       #          ###              #                                    ###   ## ###  #################         #
       ##      ## #####           ###           # # #  # # ### #  #    #####  ####### ##################        #
           |             |              |             |              |             |             |              |
           7             6              5             4              3             2             1              0   ppm
                                        (sqrt intensity scale)
```

## Peaks / integrals

Integrals normalised to the mean of the two 1:1 olefinic/aromatic doublets at 6.47 / 6.38 ppm = 1.00. Water (presaturated, ~4.64 ppm) excluded.

| # | δ (ppm) | region integrated | mult. | J (Hz) | integral |
|---|---|---|---|---|---|
| 1 | 7.250 | 7.285–7.215 | s (w½ 1.3 Hz) | – | 0.14 |
| 2 | 6.469 | 6.520–6.430 | d | 2.6 | 0.94 |
| 3 | 6.379 | 6.430–6.330 | d | 2.8 | 1.06 |
| 4 | 5.34 | 5.430–5.240 | m | – | 0.27 |
| 5 | 4.44 | 4.480–4.370 | m | – | 0.09 |
| 6 | 4.29 | 4.330–4.260 | m | – | 0.06 |
| 7 | 4.155 | 4.190–4.110 | m | – | 0.07 |
| 8 | 2.675 | 2.840–2.530 | m | ≈6.8 (unresolved) | 2.73 |
| 9 | 2.312 | 2.370–2.270 | m | – | 0.23 |
| 10 | 2.116 | 2.140–2.095 | s (w½ 2.2 Hz) | – | 3.66 |
| 11 | 2.03 | 2.095–1.940 | m | – | 0.64 |
| 12 | 1.727 | 1.820–1.680 | m | ≈6.8 | 2.53 |
| 13 | 1.62 | 1.680–1.570 | m | – | 0.43 |
| 14 | 1.53 | 1.570–1.470 | m | – | 3.50 |
| 15 | 1.35 | 1.470–1.245 | m (envelope) | – | 13.99 |
| 16 | 1.237 | 1.245–1.225 | s (w½ 2.2 Hz) | – | 5.18 |
| 17 | 1.09 | 1.225–0.950 | m (envelope) | – | 11.65 |
| 18 | 0.866 / 0.849 / 0.840 | 0.950–0.800 | 3 overlapping d | 6.65, 6.65, 6.55 | 15.85 |
| 19 | 0.68 | 0.800–0.520 | m | – | 0.70 |
| 20 | 0.000 | 0.030–−0.030 | s | – | 0.08 (DSS ref.) |

Notes worth flagging:
- **Overlap.** 0.95–1.82 ppm is a dense, essentially continuous forest of >100 lines; rows 12–17 are *region* integrals, not resolved multiplets. The two sharp singlets at 1.237 and 2.116 ppm sit on top of that envelope, so row 16 (1.237) carries ~40 % contribution from the underlying envelope — the spike itself is ≈ 2.5 on this scale.
- **Multi-component sample.** The ratio of ~58 "proton-equivalents" of aliphatic signal (0.5–2.9 ppm) to the clean 1:1 pair of 1H doublets at 6.47/6.38 (J = 2.7 Hz, a 2-spin AB-type pair) is not self-consistent for a single molecule, and the 7.250 ppm singlet (0.14) is weaker again. The 3.2–5.4 ppm peaks (rows 4–7, ≤0.3 each) are also at trace level. So treat these as separate species/impurities rather than one spin system.
- 3 CH₃ doublets with identical J ≈ 6.6 Hz at 0.840/0.849/0.866 are the clearest resolved coupling in the aliphatic region.

```json
{"peaks": [
 {"shift": 7.250, "range": [7.215, 7.285], "mult": "s", "J": [], "integral": 0.14},
 {"shift": 6.469, "range": [6.430, 6.520], "mult": "d", "J": [2.6], "integral": 0.94},
 {"shift": 6.379, "range": [6.330, 6.430], "mult": "d", "J": [2.8], "integral": 1.06},
 {"shift": 5.34,  "range": [5.240, 5.430], "mult": "m", "J": [], "integral": 0.27},
 {"shift": 4.44,  "range": [4.370, 4.480], "mult": "m", "J": [], "integral": 0.09},
 {"shift": 4.29,  "range": [4.260, 4.330], "mult": "m", "J": [], "integral": 0.06},
 {"shift": 4.155, "range": [4.110, 4.190], "mult": "m", "J": [], "integral": 0.07},
 {"shift": 2.675, "range": [2.530, 2.840], "mult": "m", "J": [6.8], "integral": 2.73},
 {"shift": 2.312, "range": [2.270, 2.370], "mult": "m", "J": [], "integral": 0.23},
 {"shift": 2.116, "range": [2.095, 2.140], "mult": "s", "J": [], "integral": 3.66},
 {"shift": 2.03,  "range": [1.940, 2.095], "mult": "m", "J": [], "integral": 0.64},
 {"shift": 1.727, "range": [1.680, 1.820], "mult": "m", "J": [6.8], "integral": 2.53},
 {"shift": 1.62,  "range": [1.570, 1.680], "mult": "m", "J": [], "integral": 0.43},
 {"shift": 1.53,  "range": [1.470, 1.570], "mult": "m", "J": [], "integral": 3.50},
 {"shift": 1.35,  "range": [1.245, 1.470], "mult": "m", "J": [], "integral": 13.99},
 {"shift": 1.237, "range": [1.225, 1.245], "mult": "s", "J": [], "integral": 5.18},
 {"shift": 1.09,  "range": [0.950, 1.225], "mult": "m", "J": [], "integral": 11.65},
 {"shift": 0.859, "range": [0.800, 0.950], "mult": "3d", "J": [6.65, 6.65, 6.55], "integral": 15.85},
 {"shift": 0.68,  "range": [0.520, 0.800], "mult": "m", "J": [], "integral": 0.70},
 {"shift": 0.000, "range": [-0.030, 0.030], "mult": "s", "J": [], "integral": 0.08}
]}
```