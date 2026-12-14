## Processing

| step | what I did |
|---|---|
| read | Bruker `fid`, TD = 32768 (16384 complex), SW = 4006.4 Hz, SFO1 = 399.9538 MHz, CDCl₃, NS = 1 |
| digital filter | removed group-delay (DECIM 32 / DSPFVS 12) → 16310 pts |
| window | exponential, LB = 0.3 Hz (lines are 0.6 Hz FWHM, so very light) |
| zero-fill | → 64 k; first point × 0.5 |
| FT | complex FT + reverse (Bruker convention) |
| phase | PH0 = **+113.0°**, PH1 = **−30.0°**, found by driving the dispersive component of the two isolated singlets (5.52, 3.87 ppm) to zero |
| baseline | 5th-order polynomial fit to the ~72 % signal-free points; residual baseline ≤ 1·10⁻⁴ of the tallest peak in every 0.5 ppm window |
| reference | TMS singlet set to 0.000 ppm (residual CHCl₃ then falls at 7.247) |

**Spectrum** (saved as `spectrum.png` – full view with shaded integral regions + 4 expansion insets; `overview.png` also written). Text overview (√-scaled heights, OMe clipped):

```
                                                       |
                                                       |
                                 |                     |
               |                 |                     |      |
               | |               |                     |      |
          |    | |         |     |    ||               |      |
          |    | |        |||   ||    ||            | || |    |
         || | ||||| |     |||   ||  | ||            |||| |  ||| |          | |||    || |||| ||||         ||
----------------------------------------------------------------------------------------------------------
8            7             6            5            4             3            2            1          0  ppm
```

The pattern is **eugenol** (4-allyl-2-methoxyphenol) — 1:2:1:1:2:3:2 fits perfectly.

## Peak table

Integrals normalised to the OCH₃ singlet = 3.00 H.

| # | δ (ppm) | region (ppm) | mult. | J (Hz) | integral (H) | assignment |
|---|---|---|---|---|---|---|
| 1 | 7.247 | 7.215–7.280 | s | – | 0.11 | residual CHCl₃ (solvent) |
| 2 | 6.844 | 6.805–6.885 | d | 8.5 | 1.00 | H-5 (ArH) |
| 3 | 6.683 | 6.650–6.720 | m | – | 1.97 | H-6 (dd, 8.4, 1.9) + H-2 (d, 1.9), fully overlapped |
| 4 | 5.947 | 5.880–6.015 | ddt | 16.9, 10.1, 6.7 | 0.98 | CH=CH₂ |
| 5 | 5.518 | 5.440–5.590 | s | – | 0.98 | ArOH |
| 6 | 5.062 | 5.010–5.115 | m | – | 1.98 | =CH₂ (two overlapping ddt, ~17.0/1.6 and ~10.1/1.6) |
| 7 | 3.868 | 3.800–3.925 | s | – | 3.00 | OCH₃ |
| 8 | 3.318 | 3.280–3.355 | d | 6.7 | 1.97 | ArCH₂ |
| 9 | 1.629 | 1.550–1.700 | s (br) | – | 0.23 | H₂O |
| 10 | 0.005 | −0.040–0.060 | s | – | 0.03 | TMS (reference) |

Notes:
- Peak 2 shows the expected second-order "roofing" with the 6.68 multiplet (inner line 1.31× the outer, J/Δν ≈ 0.12) plus a weak combination line at 6.845 — all of it integrates to exactly 1 H, so it is reported as a single doublet.
- Peak 4: the 10 resolved lines give ±20.2, ±13.5, ±10.1, ±6.8, ±3.4 Hz from the centre, i.e. Jtrans = 16.9, Jcis = 10.1, Jallylic(t) = 6.7 Hz (the ±3.4 lines are the doubly-degenerate, most intense pair).
- Peak 8 is an apparent doublet (J = 6.68 Hz); its further allylic couplings (~1.5 Hz) are not resolved at this line width.

```json
{"peaks": [{"shift": 7.247, "range": [7.215, 7.280], "mult": "s", "J": [], "integral": 0.11},
 {"shift": 6.844, "range": [6.805, 6.885], "mult": "d", "J": [8.5], "integral": 1.00},
 {"shift": 6.683, "range": [6.650, 6.720], "mult": "m", "J": [], "integral": 1.97},
 {"shift": 5.947, "range": [5.880, 6.015], "mult": "ddt", "J": [16.9, 10.1, 6.7], "integral": 0.98},
 {"shift": 5.518, "range": [5.440, 5.590], "mult": "s", "J": [], "integral": 0.98},
 {"shift": 5.062, "range": [5.010, 5.115], "mult": "m", "J": [], "integral": 1.98},
 {"shift": 3.868, "range": [3.800, 3.925], "mult": "s", "J": [], "integral": 3.00},
 {"shift": 3.318, "range": [3.280, 3.355], "mult": "d", "J": [6.7], "integral": 1.97},
 {"shift": 1.629, "range": [1.550, 1.700], "mult": "br s", "J": [], "integral": 0.23},
 {"shift": 0.005, "range": [-0.040, 0.060], "mult": "s", "J": [], "integral": 0.03}]}
```