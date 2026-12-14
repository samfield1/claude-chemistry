## Processing

| step | what I did |
|---|---|
| read | Bruker `fid` + `acqus`: TD 32768 (16 384 complex), SW 4807.7 Hz (12.02 ppm), SFO1 400.1319 MHz, `zgpr` (presat), D₂O, NS 4, D1 2 s, AQ 3.41 s |
| digital filter | removed Bruker group delay (DSPFVS 12 / DECIM 32) before FT — otherwise you get a huge baseline roll |
| window / ZF / FT | EM 0.3 Hz, zero-fill to 64 k, first point ×0.5, FFT (→ 0.073 Hz/pt) |
| phase | PH0 = +161.1°, PH1 = −55.3° (pivot = left edge). Found by minimising negative-lobe area; an independent ACME entropy minimisation gave the same answer to <1°, so the phase is solid. |
| baseline | airPLS (λ = 1e10) on the real part; residual offset in a signal-free window = 22 vs noise 365 → flat |
| referencing | internal DSS/TSP singlet set to 0.000 ppm (applied −0.018 ppm) |
| quality | noise 365, tallest peak 1.6e6 → S/N ≈ 4400; singlet linewidth 1.3 Hz |

Figure saved as **`spectrum.png`** (full spectrum + aromatic and CH₂ zooms, with shaded integral regions). Text rendering:

```
  full spectrum, -0.4 .. 8.6 ppm (max 1.61e6)
                                                                      |                                   
                                                                      |                                   
                                                                      |                                   
                                                                ||    |                                   
                                                                ||    |                                   
              |                                                 ||    |                                   
           | || |                                               ||    |                                   
           | |||||                                              ||    |          ||                  |    
           | |||||                                              ||   ||          ||   |              |    
  ________________________________________________________________________________________________________
        8.0         7.0         6.0        5.0         4.0        3.0         2.0        1.0         -0.0

  aromatic 7.88 -> 7.20 ppm                        CH2 region 3.24 -> 2.62 ppm
            d       t          d        t     s         t                    t
          ||||    |||||      |||||   |||||    ||      |||||                |||||||
```

## Peak table

Integrals normalised so that the four aromatic multiplets = 1 H each (they agree with each other to ±5 %).

| δ (ppm) | region (ppm) | mult | J (Hz) | integral | note |
|---|---|---|---|---|---|
| 7.765 | 7.700–7.850 | d | 7.7 | 0.95 | lines 3.1 Hz wide → unresolved meta J ≈ 1 Hz (really dd) |
| 7.590 | 7.541–7.700 | t | 7.4 | 1.08 | 1:2:1 distorted (roofing) |
| 7.483 | 7.446–7.541 | d | 7.7 | 0.98 | ditto dd |
| 7.372 | 7.329–7.446 | t | 7.4 | 1.00 | |
| 7.266 | 7.222–7.329 | s | – | 0.16 | minor component/impurity |
| 3.152 | 3.100–3.215 | t | 5.9 | 2.29 | CH₂, valleys filled in (second-order AA′BB′) |
| 2.696 | 2.640–2.745 | t | 5.9 | 2.26 | CH₂, coupled to the 3.152 CH₂ |
| 1.677 | 1.650–1.705 | s | – | 0.19 | impurity |
| 1.255 | 1.235–1.275 | s | – | 0.06 | impurity |
| 0.000 | −0.030–0.035 | s | – | 0.13 | DSS/TSP chemical-shift reference |

Also present at <0.05 H: ~2.98, 2.86, 2.53, 2.35, 0.88 and 7.17 ppm (trace impurities / DSS side-chain). Water is suppressed at 4.68 ppm, so that region is blank.

**Reading of the pattern:** d / t / t / d with J ≈ 7.7 Hz and strong roofing = a 1,2-disubstituted (ortho) benzene, 4 H; plus a mutually coupled –CH₂CH₂– pair (3.15 / 2.70, J ≈ 5.9 Hz). So the stoichiometry is almost certainly 4 H : 2 H : 2 H. The CH₂ integrals read 2.3 rather than 2.0 because this is a presaturation experiment with only 2 s relaxation delay — the aromatic CH protons have the longer T₁ and are ~10–15 % saturated. Keep that caveat in mind if you want truly quantitative numbers (re-run with D1 ≥ 5×T₁).

```json
{"peaks": [
  {"shift": 7.765, "range": [7.700, 7.850], "mult": "d", "J": [7.7], "integral": 0.95},
  {"shift": 7.590, "range": [7.541, 7.700], "mult": "t", "J": [7.4], "integral": 1.08},
  {"shift": 7.483, "range": [7.446, 7.541], "mult": "d", "J": [7.7], "integral": 0.98},
  {"shift": 7.372, "range": [7.329, 7.446], "mult": "t", "J": [7.4], "integral": 1.00},
  {"shift": 7.266, "range": [7.222, 7.329], "mult": "s", "J": [], "integral": 0.16},
  {"shift": 3.152, "range": [3.100, 3.215], "mult": "t", "J": [5.9], "integral": 2.29},
  {"shift": 2.696, "range": [2.640, 2.745], "mult": "t", "J": [5.9], "integral": 2.26},
  {"shift": 1.677, "range": [1.650, 1.705], "mult": "s", "J": [], "integral": 0.19},
  {"shift": 1.255, "range": [1.235, 1.275], "mult": "s", "J": [], "integral": 0.06},
  {"shift": 0.000, "range": [-0.030, 0.035], "mult": "s", "J": [], "integral": 0.13}
]}
```