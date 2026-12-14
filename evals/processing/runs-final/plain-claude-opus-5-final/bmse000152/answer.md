## Processing

| step | what I did |
|---|---|
| read | Bruker `fid` + `acqus`: TD 32768 (16384 cplx), SW 4807.7 Hz, SFO1 400.1319 MHz, D₂O, 306 K, zg, NS 1 |
| digital filter | removed DSP group delay (DECIM 32 / DSPFVS 12 → 74 pts) |
| window / ZF | exponential LB = 0.3 Hz, zero-fill to 64 k, first point ×0.5 |
| FT | complex FT, reversed |
| phase | PH0 = −29.4°, PH1 = −33.1° (fitted by minimising the antisymmetry of the three isolated multiplets at 9.12 / 7.99 / 4.35 — the residual PH1 is the fractional part of the group delay) |
| baseline | robust (IRLS) 6th-order polynomial through signal-free regions; residual baseline < 0.5 σ_noise |
| referencing | internal standard singlet set to 0.000 ppm (SR = +0.097 ppm). Cross-check: HDO then falls at 4.80 ppm |

Spectrum written to **`spectrum.png`** (full view + zooms on each multiplet, the ¹³C satellite and the 0 ppm reference). Inline preview (√-intensity, max-per-bin):

```
                                                        |                        <- HDO 4.80 (truncated)
                                                        |
                                                        |
                                                        |
                                                        |   ^  <- N-CH3 4.44
                                                        |   |
         ^  ^                                           |   |
         |  |       ^                                   |   |
         |  |       |^                                  |^  |                                                ^
^^^^^^^^^|^^|^^^^^^^||^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^||^^|^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^|^^^^^^^^
|---------|---------|---------|---------|---------|---------|---------|---------|---------|---------|---------|-------
10.0      9.1       8.2       7.3       6.3       5.4       4.5       3.6       2.7       1.8       0.8       -0.1  ppm
```

Linewidths: HDO 1.3 Hz, N-CH₃ 1.8 Hz, aromatics ~2.1 Hz, so the 2.2 Hz-separated H4/H6 doublets are not baseline-resolved — I deconvoluted that region with a 2 × (Lorentzian doublet) model to extract the J's (residual 2 % of peak height).

## Peak table (integrals normalised to the 3H methyl)

| # | δ (ppm) | range (ppm) | mult. | J (Hz) | integral (H) | assignment |
|---|---|---|---|---|---|---|
| 1 | 9.124 | 9.17 – 9.08 | s (br, unresolved ddd; fit gives ≈1.8, 1.1) | – | 0.98 → **1** | H2 |
| 2 | 8.838 | 8.90 – 8.78 | m = two overlapping d (8.841, d, J 6.1 + 8.836, d, J 8.0) | 8.0, 6.1 | 1.99 → **2** | H6 + H4 |
| 3 | 8.084 | 8.14 – 8.03 | dd (looks like t, J_app ≈ 7.1) | 8.0, 6.2 | 0.98 → **1** | H5 |
| 4 | 4.444 | 4.51 – 4.38 | s | – | **3.00** (ref) | N–CH₃ |
| 5 | 0.000 | 0.06 – −0.06 | s | – | 0.04 | internal reference (DSS/TSP) |

Not integrated as analyte signals: HDO at 4.80 ppm (huge, FWHM 1.3 Hz) and the ¹³C satellite of the N-CH₃ at 4.26 ppm (= 4.444 − ¹J_CH/2, ¹J_CH ≈ 145 Hz, 0.5 % of the methyl; its partner at 4.62 is buried under water).

Pattern 1 : 2 : 1 : 3 with these shifts/J's = **trigonelline (1-methylpyridinium-3-carboxylate)**, consistent with BMRB bmse000152.

```json
{"peaks": [{"shift": 9.124, "range": [9.08, 9.17], "mult": "s", "J": [], "integral": 1.0}, {"shift": 8.838, "range": [8.78, 8.90], "mult": "m", "J": [8.0, 6.1], "integral": 2.0}, {"shift": 8.084, "range": [8.03, 8.14], "mult": "dd", "J": [8.0, 6.2], "integral": 1.0}, {"shift": 4.444, "range": [4.38, 4.51], "mult": "s", "J": [], "integral": 3.0}, {"shift": 0.0, "range": [-0.06, 0.06], "mult": "s", "J": [], "integral": 0.04}]}
```