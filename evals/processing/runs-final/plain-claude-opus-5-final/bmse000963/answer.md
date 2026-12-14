## Processing

| step | what I did |
|---|---|
| read | Bruker `fid`, TD 32768 (16384 complex), SW 8012.8 Hz (16.03 ppm), SFO1 499.8424 MHz, CDCl₃, NS 8, `zgcppr` |
| group delay | DSP group delay removed in the time domain (shift 70.11 pts, fractional part applied as an FFT phase ramp) — this is what left the big residual linear phase in the naive `remove_digital_filter` route |
| window / ZF | exponential, LB = 0.5 Hz; zero-fill to 64 k; first point ×0.5 |
| FT | complex FT, reverse (Bruker convention) |
| phase | PH0 = +7.5°, PH1 = +806° total (≈50.3°/ppm). I fixed PH1 by fitting complex Lorentzians to **three** isolated lines (CHCl₃ 7.27, the 1.339 line, TMS) — two references alone leave a 360° (≈49.5°/ppm) ambiguity, which is what fooled the automatic ACME phasing. After correction all isolated lines fit with φ = 0 ± 3°, residual negative intensity < 1 % of max |
| baseline | 5th-order polynomial fitted to signal-free points (signal mask = max-filtered \|S\| > 6σ_noise) → residual offset ~1e-8, blank-region σ = 2.1e5 |
| reference | TMS line set to 0.000 ppm (CHCl₃ then falls at 7.270) |

Spectrum written to **`spectrum.png`** (full spectrum + expansions of 4.60–4.74, 2.96–3.12 and 1.10–2.25 ppm, integral regions shaded). Text preview:

```
                                          |                       
                                          |                       
                                     |    |                       
                                    ||    |                       
                                    ||    |                       
                                    ||    |                 |     
       |       |          ||    | | ||   ||                 |     
       |       |          ||   || ||||   ||                 |     
       |       |          ||   || ||||   ||                 |     
       |       ||         ||  ||| ||||   ||||               |     
       ||      ||         ||  ||| |||||| ||||               |     
       || |||||||  |      ||  ||| |||||||||||               |     
     | ||||||||||||| ||   || |||  |||||||||||               |     
  ----------------------------------------------------------------
       7       6     5     4   3       2       1       0   ppm
```

## Peak table

Integrals normalised to the 4.668 ppm signal = 1.00 H (areas = Σ intensity over the shaded range, baseline-corrected).

| # | δ (ppm) | range (ppm) | mult | J (Hz) | integral |
|---|---|---|---|---|---|
| 1 | 4.668 | 4.648–4.692 | br s (Δν½ 4.4 Hz) | – | 1.00 |
| 2 | 3.060 | 3.042–3.078 | br s (Δν½ 5.0 Hz) | – | 0.75 |
| 3 | 3.000 | 2.982–3.022 | d (1:1, lines 3.0057/2.9949) | 5.4 | 1.02 |
| 4 | 2.155 | 2.142–2.182 | m | – | 0.30 |
| 5 | 2.127 | 2.112–2.142 | m | – | 0.66 |
| 6 | 2.045 | 1.995–2.112 | m | – | 3.27 |
| 7 | 1.857 | 1.805–1.925 | m | – | 3.12 |
| 8 | 1.689 | 1.628–1.752 | m (dominant pair 1.697/1.674) | ~11.7 (app.) | 11.83 |
| 9 | 1.539 | 1.485–1.585 | m (fine ~1.9 Hz lines) | – | 0.72 |
| 10 | 1.376 | 1.345–1.425 | m | – | 2.75 |
| 11 | 1.318 | 1.292–1.345 | d (lines 1.3252/1.3094) | 7.9 | 8.12 |
| 12 | 1.211 | 1.165–1.262 | m | – | 0.86 |
| – | 7.270 | 7.260–7.282 | s — CHCl₃ solvent | – | 0.34 |
| – | 0.000 | −0.020–0.030 | s — TMS reference | – | 0.37 |

Notes / caveats:
- Only two clean first-order patterns exist: the 1:1 doublet at 3.000 (J = 5.4 Hz, fitted areas 0.498/0.502) and the doublet at 1.318 (J = 7.9 Hz). The 1.318 pair fits 0.57/0.43 in area, i.e. it sits on the tail of the 1.376 multiplet, so its integral is slightly region-dependent.
- 1.63–1.75 and 1.99–2.18 are continuous overlapped envelopes with no baseline-level valleys; I split them at local minima, so individual integrals there carry ±10 % region-choice error. Total non-solvent integral = 34.4 "H" on this normalisation, and no common scale factor makes all regions integers (best candidates 2.90 or 1.57 leave 0.18 H rms error), consistent with heavy overlap and/or more than one species in the tube.
- Everything is aliphatic (nothing between 3.1 and 4.6 ppm, nothing below 1.16 ppm except TMS).

```json
{"peaks": [{"shift": 7.270, "range": [7.260, 7.282], "mult": "s", "J": [], "integral": 0.34, "assign": "CHCl3 solvent"}, {"shift": 4.668, "range": [4.648, 4.692], "mult": "br s", "J": [], "integral": 1.00}, {"shift": 3.060, "range": [3.042, 3.078], "mult": "br s", "J": [], "integral": 0.75}, {"shift": 3.000, "range": [2.982, 3.022], "mult": "d", "J": [5.4], "integral": 1.02}, {"shift": 2.155, "range": [2.142, 2.182], "mult": "m", "J": [], "integral": 0.30}, {"shift": 2.127, "range": [2.112, 2.142], "mult": "m", "J": [], "integral": 0.66}, {"shift": 2.045, "range": [1.995, 2.112], "mult": "m", "J": [], "integral": 3.27}, {"shift": 1.857, "range": [1.805, 1.925], "mult": "m", "J": [], "integral": 3.12}, {"shift": 1.689, "range": [1.628, 1.752], "mult": "m", "J": [11.7], "integral": 11.83}, {"shift": 1.539, "range": [1.485, 1.585], "mult": "m", "J": [], "integral": 0.72}, {"shift": 1.376, "range": [1.345, 1.425], "mult": "m", "J": [], "integral": 2.75}, {"shift": 1.318, "range": [1.292, 1.345], "mult": "d", "J": [7.9], "integral": 8.12}, {"shift": 1.211, "range": [1.165, 1.262], "mult": "m", "J": [], "integral": 0.86}, {"shift": 0.000, "range": [-0.020, 0.030], "mult": "s", "J": [], "integral": 0.37, "assign": "TMS reference"}]}
```