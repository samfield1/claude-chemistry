## Processing

| step | what I did |
|---|---|
| read | Bruker `fid`, TD = 32768 (16384 complex), SW = 8012.8 Hz, SFO1 = 499.8424 MHz, CDCl₃, NS = 8, `zgcppr` |
| digital filter | group delay (GRPDLY = 67.98) removed before FT |
| window / zero-fill | exponential, LB = 0.3 Hz; zero-filled to 64 k (0.122 Hz/pt) |
| FT | complex FT, spectrum reversed |
| phase | automatic 0th/1st-order (minimising negative lobes): **p0 = +256.4°, p1 = −183.9°** |
| baseline | signal-masked piecewise baseline (block medians of signal-free points, interpolated) — residual offset ≈ 0 ± 1 × noise in all blank windows |
| referencing | TMS singlet set to 0.000 ppm (it sat at 0.0464 ppm → SR correction applied); residual CHCl₃ then falls at 7.258 ppm ✓ |
| S/N | ~68 000 : 1 on the tallest line; linewidth (FWHM) ≈ 1.2–1.4 Hz |

Spectrum written to **`spectrum.png`** (full + 4 expansions) and **`integrals.png`** (integrated regions shaded, integrals labelled). Quick-look ASCII version:

```
                                                                       |                      
                                                                       |    |                 
                        |                                              |    |             |   
         |||            |                      |   |                   |    |             |   
      || |||            |                      |  ||         |||       |||     || | |||   ||   
      || |||            |                     ||| ||         ||| ||   ||||    ||||| |||   ||   
      || ||||         | || |                  ||||||         ||| ||  |||||    ||||||||||||||||  
 |  ||||||||||||   |||| |||||||| | | |    | ||||||||||  | |||||||||||||||||||||||||||||||||||  
8            7            6            5            4            3            2            1            0  ppm
```

Non-analyte signals identified and excluded: **TMS 0.000 (s)**, **residual CHCl₃ 7.258 (s, FWHM 0.8 Hz — Lorentz-fitted and subtracted from the 7.21–7.29 integral)**, and ¹³C satellites (6.283/5.953 ppm, ¹J = 165 Hz, from the 6.120 singlet; ±0.118 ppm around TMS).

## Peak table

Integrals normalised so that the five clean one-proton multiplets (3.35, 3.25, 3.03, 2.51, 1.51) = 1.00. Total ≈ 24.8 H → ~25 H.

| δ (ppm) | range (ppm) | mult. | J (Hz) | integral |
|---|---|---|---|---|
| 7.466 | 7.433–7.500 | dd | 7.6, 1.5 | 0.84 (1H) |
| 7.243 | 7.210–7.292 | m | – | 0.84 (1H) |
| 7.141 | 7.088–7.200 | m (2 overlapping td) | ~7.5, ~1.2 | 1.82 (2H) |
| 6.120 | 6.098–6.142 | s | – | 0.89 (1H) |
| 4.425 | 4.358–4.494 | m | – | 1.61 (2H) |
| 4.146 | 4.104–4.188 | br s (FWHM 4.4 Hz, exchangeable) | – | 0.92 (1H) |
| 3.347 | 3.292–3.398 | dd | 13.7, 5.9 | 1.01 (1H) |
| 3.252 | 3.188–3.292 | m | – | 1.01 (1H) |
| 3.029 | 2.962–3.088 | m | – | 1.00 (1H) |
| 2.616 | 2.574–2.652 | m | – | 1.99 (2H) |
| 2.505 | 2.460–2.556 | ddd | 16.2, 5.2, 2.2 | 1.01 (1H) |
| 1.910 | 1.822–2.002 | m | – | 2.02 (2H) |
| 1.714 | 1.652–1.790 | m | – | 1.41 (1–2H) |
| 1.511 | 1.476–1.548 | m (br AB, Δ 13.7) | ~13.7 | 1.01 (1H) |
| 1.397 | 1.356–1.432 | t | 7.15 | 3.65 (3H + ~0.5H broad underneath) |
| 1.016 | 0.978–1.052 | t | 7.4 | 3.74 (3H + ~0.6H broad underneath) |

Notes / caveats:
- The two 1:2:1 triplets (deconvolution gives area ratio 1 : 1.9 : 1.0) are clean CH₃ groups; each sits on a weaker broad multiplet, which is why the raw region integral is ~3.6 rather than 3.0.
- Aromatic/olefinic lines (7.47, 7.24, 6.12) read ~0.85–0.9 H rather than 1.00 — expected partial saturation (d1 = 2 s, 90° pulse, long aromatic T₁), not a baseline/phase error.
- 4 aromatic H (1 + 1 + 2) in an *ortho*-disubstituted pattern; the 2.46–3.40 and 1.48–2.00 envelopes are genuinely second-order, so "m" is reported where the line pattern was not unambiguous.

```json
{"peaks": [{"shift": 7.466, "range": [7.433, 7.500], "mult": "dd", "J": [7.6, 1.5], "integral": 0.84}, {"shift": 7.243, "range": [7.210, 7.292], "mult": "m", "J": [], "integral": 0.84}, {"shift": 7.141, "range": [7.088, 7.200], "mult": "m", "J": [], "integral": 1.82}, {"shift": 6.120, "range": [6.098, 6.142], "mult": "s", "J": [], "integral": 0.89}, {"shift": 4.425, "range": [4.358, 4.494], "mult": "m", "J": [], "integral": 1.61}, {"shift": 4.146, "range": [4.104, 4.188], "mult": "br s", "J": [], "integral": 0.92}, {"shift": 3.347, "range": [3.292, 3.398], "mult": "dd", "J": [13.7, 5.9], "integral": 1.01}, {"shift": 3.252, "range": [3.188, 3.292], "mult": "m", "J": [], "integral": 1.01}, {"shift": 3.029, "range": [2.962, 3.088], "mult": "m", "J": [], "integral": 1.00}, {"shift": 2.616, "range": [2.574, 2.652], "mult": "m", "J": [], "integral": 1.99}, {"shift": 2.505, "range": [2.460, 2.556], "mult": "ddd", "J": [16.2, 5.2, 2.2], "integral": 1.01}, {"shift": 1.910, "range": [1.822, 2.002], "mult": "m", "J": [], "integral": 2.02}, {"shift": 1.714, "range": [1.652, 1.790], "mult": "m", "J": [], "integral": 1.41}, {"shift": 1.511, "range": [1.476, 1.548], "mult": "m", "J": [13.7], "integral": 1.01}, {"shift": 1.397, "range": [1.356, 1.432], "mult": "t", "J": [7.15], "integral": 3.65}, {"shift": 1.016, "range": [0.978, 1.052], "mult": "t", "J": [7.4], "integral": 3.74}]}
```