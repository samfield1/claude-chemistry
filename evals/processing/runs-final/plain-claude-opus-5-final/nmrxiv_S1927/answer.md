## Processing

| step | what I did |
|---|---|
| Read | Bruker `fid`, TD = 65536 (32768 complex), SW = 10822.5 Hz (18.03 ppm), SFO1 = 600.1748 MHz, `zg30`, NS = 32, solvent MeOD |
| Digital filter | removed group delay (GRPDLY = 67.99 pts) |
| Window / ZF / FT | exponential, LB = 0.3 Hz → zero-fill to 64 k → complex FT |
| Phase | PH0 = +213.4°, PH1 = −314.9°. The large PH1 is the residual (≈0.9 pt) group-delay ramp — I fitted it from the complex peak-area phases of 8 isolated lines across the whole sweep (residual scatter ±8°, no trend). An ACME autophase got stuck in a local minimum and left all lines dispersive, so I rejected it. |
| Baseline | asymmetric least-squares (λ = 5×10⁸, p = 5×10⁻⁴); residual baseline < 0.1 % of the tallest line |
| Referencing | CD₃OD quintet centre → 3.31 ppm (the sharp reference line then lands at 0.004 ppm ✓) |
| Quality | FWHM (6.40 singlet) = 1.5 Hz; noise σ = 1.6×10⁵ (peak/noise ≈ 2.6×10⁴) |

```
  1H NMR 600 MHz, CD3OD  —  6.6-2.3 ppm   (^ = clipped: HDO 4.86, CD3OD 3.31)
       ^           ^                          ^^                                       ^
       |           |                          ||                                       |
       |           | #                        ||                                       |
       |           | |                        ||                                       |
       |           | |                        ||                                       |
       |           | |                        ||                                       |
       |           | |                        ||                                       |
       |           | |                        ||                                       |
       |           | |                        ||                                       |
       |           | |                        ||       ##                              |
       |           | |                        ||       ||                              |
       |           | |                        ||       ||                              |
       |           | |                        ||       ||                              |
       |           | |                        ||       ||                              |            #
       |           | |                        ||       ||             #                |            |#      #
       |           | |                        ||#      ||             |                |            ||      |#
       |           | |                        |||      ||             |                |            ||      ||
       |           | |                        |||      ||             |#               |            ||      ||
       |           | |                        |||      ||             ||               |            ||      ||
       |           | |                       #|||      ||             ||               |            ||      ||
      #|           | |                       ||||#     ||             ||            #  |#           ||      ||
      ||           | |                       |||||     ||             ||            |  ||           ||      ||
  +       +       +       +       +       +       +       +       +       +       +       +       +       +
  6.6     6.3     6.0     5.7     5.4     5.0     4.7     4.4     4.1     3.8     3.5     3.2     2.9     2.6  ppm
```
(Full-width view: nothing above 6.45 ppm — phenolic OH are exchanged in CD₃OD; only solvent/water/reference plus trace impurities at 1.29 and 0.90 ppm below 2.3 ppm.)

## Peak table

Integrals normalised to the H-2 doublet = 1.00 H. Multiplicities/J from parabola-refined line positions (±0.05 Hz digital resolution after ZF).

| δ (ppm) | region (ppm) | mult | J (Hz) | integral (H) | assignment |
|---|---|---|---|---|---|
| 6.400 | 6.435–6.365 | s | – | 2.00 | H-2′/H-6′ (pyrogallol B-ring) |
| 5.920 | 5.940–5.900 | d | 2.3 | 0.93 | H-6 (or H-8) |
| 5.860 | 5.881–5.841 | d | 2.3 | 0.94 | H-8 (or H-6) |
| 4.526 | 4.552–4.500 | d | 7.2 | 1.00 | H-2 (2,3-*trans*) |
| 3.964 | 3.998–3.931 | ddd | 7.8, 7.2, 5.3 | 1.01 | H-3 |
| 2.809 | 2.848–2.773 | dd | 16.1, 5.3 | 0.99 | H-4 (eq) |
| 2.502 | 2.542–2.463 | dd | 16.1, 7.8 | 1.00 | H-4 (ax) |

Consistency checks: ΣJ(H-3) = 7.8 + 7.2 + 5.3 = 20.3 Hz = measured total width of the H-3 multiplet (20.28 Hz); J_gem(H-4) = 16.1 Hz in both dd's; J(2,3) = 7.2 Hz matches in both H-2 and H-3. Total analyte integral = 8 H, i.e. the 8 C–H protons of **gallocatechin** (C₁₅H₁₄O₇) — matching the dataset title.

Not integrated as analyte: HDO 4.86 (≈17 H-equiv), CD₃OD 3.31 (quintet, J = 1.7 Hz), reference line 0.004, trace impurities 1.29 (≈0.3 H) and 0.90.

```json
{"peaks": [{"shift": 6.400, "range": [6.365, 6.435], "mult": "s", "J": [], "integral": 2.00}, {"shift": 5.920, "range": [5.900, 5.940], "mult": "d", "J": [2.3], "integral": 0.93}, {"shift": 5.860, "range": [5.841, 5.881], "mult": "d", "J": [2.3], "integral": 0.94}, {"shift": 4.526, "range": [4.500, 4.552], "mult": "d", "J": [7.2], "integral": 1.00}, {"shift": 3.964, "range": [3.931, 3.998], "mult": "ddd", "J": [7.8, 7.2, 5.3], "integral": 1.01}, {"shift": 2.809, "range": [2.773, 2.848], "mult": "dd", "J": [16.1, 5.3], "integral": 0.99}, {"shift": 2.502, "range": [2.463, 2.542], "mult": "dd", "J": [16.1, 7.8], "integral": 1.00}]}
```