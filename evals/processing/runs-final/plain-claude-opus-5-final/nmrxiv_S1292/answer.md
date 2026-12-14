## Processing

| step | what I did |
|---|---|
| read | Bruker 1D, TD = 65536 (32768 complex), SW = 5387.93 Hz (8.98 ppm), SFO1 = 600.1324 MHz, CDCl₃, NS = 4, zg, 90° pulse, AQ 6.08 s + D1 1 s |
| digital filter | group delay from DECIM 32 / DSPFVS 12 → 72.125 pts removed (freq.-shift method) |
| window / ZF | exponential, LB = 0.3 Hz; zero-filled to 128 k |
| FT | complex FT, spectrum reversed to normal ppm order |
| phase | PH0 = −44.3°, PH1 = +36.2°. Determined objectively by forcing the **complex integral** of 5 reference multiplets (TMS, CH₃, 1.78 m, 4.72 m, CHCl₃) to be real; residual phase error ≤ 4° across the whole sweep |
| baseline | 5th-order polynomial fitted to signal-free points only (signal mask = |env| > 8σ, dilated), subtracted |
| reference | TMS set to 0.000 ppm (residual CHCl₃ then falls at 7.267 ppm — internally consistent) |
| resolution | measured line width (FWHM) 1.7 Hz on TMS/CHCl₃, 2.0 Hz on the CH₃ singlet; digital resolution 0.04 Hz/pt |

Spectrum (full + 6 zooms, integrated regions shaded, integrals annotated): **`spectrum.png`**

```
   ↓1.24 (6H)
   │                                         integrals (rel. to CH3 = 6.00 H)
   │        ┌4.72        ┌1.78
───┴────────┴────────────┴──────  8.4 ────────────────────────── −0.5 ppm
 7.27 CHCl3   4.72 (1.61)   1.78 (3.93)   1.58 H2O   1.24 (6.00)   0.00 TMS
```

## Peak table

| # | δ (ppm) | region (ppm) | mult. | J (Hz) | integral (rel., CH₃ = 6.00) | assignment |
|---|---|---|---|---|---|---|
| 1 | 7.266 | 7.21 – 7.32 | s | – | 0.15 | residual CHCl₃ |
| 2 | 4.724 | 4.69 – 4.77 | m (3 lines, apparent t) | 2.5 (line spacing 2.46 / 2.55) | 1.61 → **2 H** | 2 × O–CH (H1/H4) |
| 3 | 1.778 | 1.69 – 1.845 | m (second-order AA′BB′, ≥11 lines, 1.83–1.72) | not extractable | 3.93 → **4 H** | 2 × CH₂ |
| 4 | 1.585 | 1.55 – 1.62 | s (br) | – | 0.24 | H₂O |
| 5 | 1.243 | 1.185 – 1.30 | s | – | 6.00 → **6 H** | 2 × CH₃ |
| 6 | 0.000 | −0.03 – 0.03 | s | – | 0.82 | TMS (reference) |

Notes:
- The pattern **2 H (4.72) : 4 H (1.78) : 6 H (1.24)**, with a 6 H singlet and a symmetric AA′BB′ 4 H multiplet, is exactly cantharidin (2,3-dimethyl-7-oxabicyclo[2.2.1]heptane-2,3-dicarboxylic anhydride) — consistent with the dataset metadata.
- Integral caveat: the CH₂/CH₃ ratio is 3.93 : 6.00 = 0.655 (theory 0.667, 2 % error), but the 4.72 methine integrates 1.61 instead of 2.00. Phase/baseline were checked and cannot explain this (residual phase there ≈ 4°, baseline contribution < 1 %); it is almost certainly incomplete T₁ relaxation of the two O–CH protons (90° pulse, recycle time only 7.1 s, no dummy scans). So treat it as 2 H.
- The 4.72 signal is the X part of an AA′BB′XX′ spin system — the three evenly spaced lines (2.5 Hz) look like a triplet but the intensity ratio (1.1 : 1.2 : 1.0) is not 1:2:1, so the 2.5 Hz value is a line spacing, not a clean J.
- Trace peaks not tabulated (each ≤ 0.03 H): δ 1.391, 1.350, 1.133 and weak shoulders at 1.19–1.27.

```json
{"peaks": [{"shift": 7.266, "range": [7.21, 7.32], "mult": "s", "J": [], "integral": 0.15},
           {"shift": 4.724, "range": [4.69, 4.77], "mult": "m", "J": [2.5], "integral": 1.61},
           {"shift": 1.778, "range": [1.69, 1.845], "mult": "m", "J": [], "integral": 3.93},
           {"shift": 1.585, "range": [1.55, 1.62], "mult": "s", "J": [], "integral": 0.24},
           {"shift": 1.243, "range": [1.185, 1.30], "mult": "s", "J": [], "integral": 6.00},
           {"shift": 0.000, "range": [-0.03, 0.03], "mult": "s", "J": [], "integral": 0.82}]}
```