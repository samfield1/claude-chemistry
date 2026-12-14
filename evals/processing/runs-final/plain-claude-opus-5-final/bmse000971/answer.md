## Processing (what I did)

**Data:** `bmse000971/1H` — Bruker, `zgcppr`, 499.84 MHz ¹H, CDCl₃, 298 K, TD = 32768 (16384 complex pts), SW = 8012.8 Hz (16.03 ppm), NS = 8, GRPDLY = 67.98.

| step | setting |
|---|---|
| digital filter | group‑delay removed as a frequency‑domain correction after FT (`remove_digital_filter`, post‑proc) |
| window | exponential, LB = 0.3 Hz (lines are ~1.3 Hz wide, so negligible loss) |
| zero fill | 16k → 64k complex (0.12 Hz/pt) |
| FT | complex, reversed to Bruker ppm order |
| phase | p0 = **+73.8°**, p1 = **−249°**; found by forcing the two isolated singlets (TMS, CHCl₃) to be perfectly symmetric (dispersive wing integral = 0). Residual phase error < 1° there, ≤ 5° across the rest |
| baseline | 5th‑order polynomial through block medians of the signal‑free regions; flat to ±1.5×10⁴ out of 1.5×10⁸ (≈0.01 % of the tallest line). Noise σ = 6.3×10³ → S/N ≈ 24 000 on the 3.72 line |
| reference | internal TMS set to 0.000 ppm (residual CHCl₃ then at 7.279) |
| integrals | direct integration of resolved regions; Lorentzian deconvolution used to split the overlapping 2.40 triplet / 2.44 broad singlet and to tail‑correct the two broad lines. Normalised to the 1.642 quintet = 2.00 H |

Figure written to **`spectrum_1H.png`** (full spectrum + multiplet zooms + baseline/noise panels). Text preview:

```
FULL  (vertical = I^0.35, column = max over 0.083 ppm)
                                                   |                                                    
                                                   |           |   |                                    
                                                   |           |   |        |                   |       
        |                                          |           |  ||        ||                  |       
        |                                          |           |  ||        ||                  |       
        |                                          ||          |  |||       || ||||             |       
        |                                         ||||       ||| |||||      |||||||             |       
        |                                        |||||       |||||||||     |||||||||| |         |       
========================================================================================================
^           ^           ^           ^           ^           ^           ^           ^           ^       
8           7           6           5           4           3           2           1          -0   ppm

ZOOM 2.25-2.85 ppm                                    (2.76 t)      (2.44 br + 2.40 t)
               |                                                             |                          
               || |                                                 ||||  || || |                       
            |||||||                                              |||||||||||||||||                      
         |||||||||||||   |             | |   |||||||||||||||||||||||||||||||||||||||||||||||||||| || |
        2.8              2.7              2.6              2.5              2.4              2.3  ppm
```

## Peak table

| δ (ppm) | integrated range (ppm) | mult. | J (Hz) | integral (H) | note |
|---|---|---|---|---|---|
| 7.279 | 7.22 – 7.34 | s | – | 0.19 | residual CHCl₃ |
| 3.718 | 3.60 – 3.85 | t | 4.7 | 3.8 | lines 3.728/3.718/3.709, 1:2:1; lines 3.2 Hz wide (partially exchange‑broadened) |
| 2.759 | 2.715 – 2.82 | t | 6.8 | 1.9 | lines 2.773/2.759/2.746, 1:2:1 |
| 2.444 | 2.28 – 2.70 | br s | – | 4.0 | Δν½ ≈ 13 Hz, exchangeable; area from deconvolution |
| 2.402 | 2.35 – 2.44 | t | 7.4 | 2.0 | sits on the 2.44 hump; area from deconvolution |
| 1.642 | 1.60 – 1.70 | quint | 7.2 | 2.0 | true pattern tt (7.4, 6.8) → 1:4:6:4:1 quintet |
| 1.322 | 1.08 – 1.56 | br s | – | 1.9 | Δν½ ≈ 55 Hz, exchangeable |
| 0.000 | −0.04 – 0.04 | s | – | 0.30 | TMS reference |

Also present but not tabulated: ¹³C satellites of the 2.759 triplet at 2.89/2.64 (±62 Hz, ~0.5 % each) and traces <0.05 H at 3.58, 1.26, 0.85.

**Structural read‑out (free of charge):** the two triplets at 2.402 (J = 7.4) and 2.759 (J = 6.8) plus the pseudo‑quintet at 1.642 (J = 7.2 = average of the two) are one mutually coupled **–CH₂CH₂CH₂–** unit (2H+2H+2H). The 4H triplet at 3.718 (J = 4.7, slightly broadened lines) has no sharp coupling partner but tracks the 4H broad singlet at 2.44 — the classic signature of CH₂ groups coupled to exchangeable OH (glycol/alcohol + water). The 1.32 broad 2H is a second exchangeable (SH/NH₂‑type). Integrals are good to ±5 %; the two broad lines are the least certain because their Lorentzian tails run under neighbouring peaks.

```json
{"peaks": [{"shift": 7.279, "range": [7.22, 7.34], "mult": "s", "J": [], "integral": 0.19},
           {"shift": 3.718, "range": [3.60, 3.85], "mult": "t", "J": [4.7], "integral": 3.8},
           {"shift": 2.759, "range": [2.715, 2.82], "mult": "t", "J": [6.8], "integral": 1.9},
           {"shift": 2.444, "range": [2.28, 2.70], "mult": "br s", "J": [], "integral": 4.0},
           {"shift": 2.402, "range": [2.35, 2.44], "mult": "t", "J": [7.4], "integral": 2.0},
           {"shift": 1.642, "range": [1.60, 1.70], "mult": "quint", "J": [7.2], "integral": 2.0},
           {"shift": 1.322, "range": [1.08, 1.56], "mult": "br s", "J": [], "integral": 1.9},
           {"shift": 0.000, "range": [-0.04, 0.04], "mult": "s", "J": [], "integral": 0.30}]}
```