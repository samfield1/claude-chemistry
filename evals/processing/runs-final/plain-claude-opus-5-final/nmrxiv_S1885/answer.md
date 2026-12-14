## Processing (what I did)

| step | detail |
|---|---|
| read | Bruker `fid`, TD = 65536 (32768 complex), SW = 10822.5 Hz, SFO1 = 600.1748 MHz, DMSO‑d6, 32 scans, `zg30` |
| digital filter | group‑delay (GRPDLY 68.0) removed before FT |
| window | exponential, LB = 0.3 Hz |
| zero‑fill / FT | → 128 K points, complex FT (0.083 Hz/pt digital resolution) |
| phase | PH0 = +59.8°, PH1 = −361.5° — fitted iteratively on 6 isolated lines spread over the sweep (residual phase ≤ 4°, negative lobes < 1 % of peak height) |
| baseline | signal masked at 5σ + dilation, cubic smoothing spline through the signal‑free nodes; residual baseline offsets ≈ 4σ |
| reference | TMS line set to 0.000 ppm → residual DMSO falls at 2.501 ppm ✓ |
| quality | noise σ = 2.5·10⁵; LW(TMS) = 0.74 Hz, LW(H‑6) = 0.96 Hz |

**Spectrum** (saved: `spectrum.png` = full + annotated OH/aromatic and aliphatic insets, `zooms.png` = per‑multiplet zooms). Quick look (√‑scaled intensity, DMSO/H₂O/TMS truncated):

```
                                                                                █
                                                                                █
                                                                                █
                                                                                █                         █
        █  █                                                           █        █                         █
        █  ██                      █       █  █                        █        █                         █
        █  ██                      ██      █  █       ██  ██           █      █ █                         █
        ██ ██                     ███      ██ █       ██  ██     ██    █      █████                       █
        █████  █                 ████      ████  █ █  ██  ██    ███    █      ██████ █     ███   █        ██
|         |          |          |         |          |          |         |          |          |         |
10        9          8          7         6          5          4         3          2          1         0   ppm
```

The pattern is **(+)-catechin** (or its 2,3‑*cis* epimer) in DMSO‑d6: 14 exchangeable+C–H protons, all integrating 1 H.

## Peak table

J values from Lorentzian multiplet fits (±0.15 Hz); integrals normalised so Σ = 14 H.

| # | δ (ppm) | range (ppm) | mult | J (Hz) | integral | assignment |
|---|---|---|---|---|---|---|
| 1 | 9.169 | 9.110–9.215 | s | – | 1.03 | 5‑OH |
| 2 | 8.924 | 8.883–8.960 | s | – | 1.04 | Ar‑OH |
| 3 | 8.847 | 8.822–8.883 | s | – | 1.05 | Ar‑OH |
| 4 | 8.799 | 8.760–8.822 | s | – | 0.98 | Ar‑OH |
| 5 | 6.717 | 6.700–6.740 | d | 2.1 | 1.05 | H‑2′ |
| 6 | 6.680 | 6.655–6.700 | d | 8.1 | 1.01 | H‑5′ |
| 7 | 6.589 | 6.558–6.622 | dd | 8.1, 2.1 | 1.05 | H‑6′ |
| 8 | 5.884 | 5.864–5.903 | d | 2.3 | 1.03 | H‑6 |
| 9 | 5.681 | 5.662–5.701 | d | 2.3 | 0.98 | H‑8 |
| 10 | 4.849 | 4.830–4.868 | d | 5.1 | 0.94 | 3‑OH |
| 11 | 4.472 | 4.450–4.494 | d | 7.5 | 1.01 | H‑2 |
| 12 | 3.808 | 3.768–3.848 | dddd (app. m) | 8.0, 7.5, 5.4, 4.8 | 1.02 | H‑3 |
| 13 | 2.651 | 2.620–2.690 | dd | 16.0, 5.3 | 0.96 | H‑4eq |
| 14 | 2.345 | 2.310–2.382 | dd | 16.0, 8.1 | 0.86 | H‑4ax |

Internal consistency: J(H2–H3) 7.5 = 7.5; J(H3–H4ax) 8.0 ≈ 8.1; J(H3–H4eq) 5.4 ≈ 5.3; J(H3–OH) 4.8 ≈ 5.1; J_gem(H4) 16.0. 

Not analyte (excluded from the table): TMS 0.000 (s, ref), residual DMSO‑d5 2.501 with its ¹³C satellites at 2.613/2.385, H₂O 3.327 (≈1.9 H), plus trace impurities (1.236 s ≈ 0.27 H; <0.07 H each at 7.0–7.2, 4.5–4.7, 3.94, 1.46, 0.85).

```json
{"peaks": [{"shift": 9.169, "range": [9.110, 9.215], "mult": "s", "J": [], "integral": 1.03}, {"shift": 8.924, "range": [8.883, 8.960], "mult": "s", "J": [], "integral": 1.04}, {"shift": 8.847, "range": [8.822, 8.883], "mult": "s", "J": [], "integral": 1.05}, {"shift": 8.799, "range": [8.760, 8.822], "mult": "s", "J": [], "integral": 0.98}, {"shift": 6.717, "range": [6.700, 6.740], "mult": "d", "J": [2.1], "integral": 1.05}, {"shift": 6.680, "range": [6.655, 6.700], "mult": "d", "J": [8.1], "integral": 1.01}, {"shift": 6.589, "range": [6.558, 6.622], "mult": "dd", "J": [8.1, 2.1], "integral": 1.05}, {"shift": 5.884, "range": [5.864, 5.903], "mult": "d", "J": [2.3], "integral": 1.03}, {"shift": 5.681, "range": [5.662, 5.701], "mult": "d", "J": [2.3], "integral": 0.98}, {"shift": 4.849, "range": [4.830, 4.868], "mult": "d", "J": [5.1], "integral": 0.94}, {"shift": 4.472, "range": [4.450, 4.494], "mult": "d", "J": [7.5], "integral": 1.01}, {"shift": 3.808, "range": [3.768, 3.848], "mult": "dddd", "J": [8.0, 7.5, 5.4, 4.8], "integral": 1.02}, {"shift": 2.651, "range": [2.620, 2.690], "mult": "dd", "J": [16.0, 5.3], "integral": 0.96}, {"shift": 2.345, "range": [2.310, 2.382], "mult": "dd", "J": [16.0, 8.1], "integral": 0.86}]}
```