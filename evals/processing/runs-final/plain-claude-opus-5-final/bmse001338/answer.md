## Processing

| step | what I did |
|---|---|
| read | Bruker `fid`/`acqus`: 16384 complex pts, SW = 8012.8 Hz (16.03 ppm), SFO1 = 499.8423 MHz, CDCl₃, NS = 32, RG 203 |
| digital filter | GRPDLY = 67.984 pts removed **exactly** as a frequency‑domain phase ramp (nmrglue's integer left‑shift leaves ~0.5 pt ⇒ a huge bogus PH1) |
| window | exponential, LB = 0.3 Hz; first point halved |
| FT | zero‑filled to 128 K → **0.061 Hz/pt** |
| phase | PH0 = **66.3°**, PH1 = **195.1°**. Obtained by fitting complex Lorentzians to 4 isolated lines spread over the spectrum (TMS, CHCl₃, 2.92 t, 1.24 d) and linear‑fitting their phases (residuals ≤ 1.3°). ACME/entropy auto‑phase was unstable here, so I didn't trust it. |
| baseline | medians of signal‑free windows (4σ mask + dilation) → monotone cubic (PCHIP) spline. Residual offset in blank regions < 1 × noise |
| reference | internal **TMS = 0.000 ppm** (CHCl₃ then falls at 7.268) |

S/N ≈ 10⁴; linewidth (TMS/CHCl₃) = 1.15 Hz → `spectrum.png` (full spectrum + integral regions + 10 zoomed multiplet insets).

```
                                                                                        #
                                                                                        #
                                                                                        #
                                                                    #                   #
                                                                    #                   #
                                                                    #                   #
                                                                    #                   #
       #                                                            #                   #              #
       #      #       #                                             #           ##      #              #
       #      # ##    #                                  #          #           ###     #              #
       #      # ##    #                                  #          #          ####     #              #
       #      ####    #                                 ##          ##         ####   #####            #
     # ##   # ####    ##                                ##        #####     #  ####   ########         #
------------------------------------------------------------------------------------------------------------
        8           7           6          5           4           3           2           1           0   ppm
```

## Peak table

Multiplicities/J come from least‑squares fits of constrained Lorentzian multiplet patterns (shared linewidth); the quoted model is the one that gave the lowest residual (1.0–1.7 % of peak height for all of them). Integrals are numerical integration of the baseline‑corrected spectrum, normalised so the three aromatic 1‑proton signals average 1.00 H.

| δ (ppm) | region (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 8.070 | 8.021–8.119 | dd | 1.4, 0.8 | 1.03 |
| 7.445 | 7.396–7.494 | dd (≈ t) | 1.9, 1.5 | 0.97 |
| 7.268 | 7.238–7.300 | s — residual CHCl₃ | – | 0.30 |
| 6.778 | 6.729–6.827 | dd | 1.9, 0.8 | 1.00 |
| 3.873 | 3.805–3.935 | qdd | 6.2, 8.4, 3.8 | 1.50 |
| 2.924 | 2.863–2.984 | t | 7.1 | 4.11 |
| 1.918 | 1.863–1.973 | m | ~7, 3.6 (unresolved) | 2.38 |
| 1.800 | 1.733–1.863 | m (≈ dddd) | 14.5, 7.5, 7.0 | 2.17 |
| 1.243 | 1.212–1.275 | d | 6.15 | 6.79 |
| ~1.37 | 1.275–1.483 | br m (pedestal/impurity) | – | 0.67 |
| 0.000 | −0.030–0.030 | s — TMS | – | 0.48 |

Notes
- Nothing else above 0.3 H anywhere: only broad 0.2–0.3 H humps at 1.05–1.18 and 2.75–2.86 ppm, i.e. impurity/pedestal level.
- The three aromatic lines share couplings (1.9 between 7.445/6.778, 1.5 between 8.070/7.445, 0.8 between 8.070/6.778) — the textbook **3‑substituted (3‑acyl) furan** fingerprint: H‑2 8.07, H‑5 7.45, H‑4 6.78.
- Integrals of the aliphatic signals are not clean integers (1.50, 4.11, 6.79). There is a genuine broad component under the 1.2–2.0 region, and the 2.92 "triplet" fits marginally better as two near‑coincident triplets (7.3/6.9 Hz), so the sample almost certainly contains a second/overlapping component. Treat relative integrals as ±5 %.

```json
{"peaks": [{"shift": 8.070, "range": [8.021, 8.119], "mult": "dd", "J": [1.4, 0.8], "integral": 1.03}, {"shift": 7.445, "range": [7.396, 7.494], "mult": "dd", "J": [1.9, 1.5], "integral": 0.97}, {"shift": 7.268, "range": [7.238, 7.300], "mult": "s", "J": [], "integral": 0.30}, {"shift": 6.778, "range": [6.729, 6.827], "mult": "dd", "J": [1.9, 0.8], "integral": 1.00}, {"shift": 3.873, "range": [3.805, 3.935], "mult": "qdd", "J": [6.2, 8.4, 3.8], "integral": 1.50}, {"shift": 2.924, "range": [2.863, 2.984], "mult": "t", "J": [7.1], "integral": 4.11}, {"shift": 1.918, "range": [1.863, 1.973], "mult": "m", "J": [], "integral": 2.38}, {"shift": 1.800, "range": [1.733, 1.863], "mult": "m", "J": [14.5, 7.5, 7.0], "integral": 2.17}, {"shift": 1.243, "range": [1.212, 1.275], "mult": "d", "J": [6.15], "integral": 6.79}, {"shift": 1.370, "range": [1.275, 1.483], "mult": "m", "J": [], "integral": 0.67}, {"shift": 0.000, "range": [-0.030, 0.030], "mult": "s", "J": [], "integral": 0.48}]}
```