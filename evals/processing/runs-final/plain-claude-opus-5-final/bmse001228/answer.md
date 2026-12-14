## Processing

| step | what I did |
|---|---|
| read | Bruker `fid` + `acqus`: TD = 32768 (16384 complex), SW = 8012.8 Hz (16.03 ppm), SFO1 = 499.8424 MHz, `zgcppr`, DMSO‑d6, 16 scans, 298 K |
| digital filter | `GRPDLY = 67.98` → group‑delay/DSP filter removed before FT (otherwise you get a huge first‑order phase/baseline roll) |
| window | exponential, LB = 0.5 Hz (lines are 1–3 Hz wide, so only mild) |
| zero‑fill + FT | 16 k → 64 k complex, complex FT, reverse |
| phase | fitted PH0/PH1 by forcing absorption‑mode symmetry on 7 isolated lines → **PH0 = −111.0°, PH1 = −168.6°** (ACME auto‑phase converged to a worse minimum, −63/−240, which left dispersion on the 8.07 line) |
| baseline | robust 5th‑order polynomial over signal‑free points (iterative outlier rejection). Residual baseline is flat to ±0.03 % of the tallest peak |
| reference | DMSO‑d6 residual quintet set to 2.500 ppm (correction −0.009 ppm) |
| noise / dynamic range | σ = 3.2 × 10⁵, S/N(1.658) ≈ 3300 |

## Spectrum

Saved: **`spectrum.png`** (full + ×35 expansion, integral regions shaded) and **`multiplets.png`** (10 expansions). Inline preview:

```
FULL SCALE  (tallest = 1.658 ppm)
                         ^
                         |                    ^
                         |                    |
                         |                    |
                         |                    |          (3.36 = H2O)
                         |                    |    ^
                         |         ^          |    |                    ^^              ^
                         |         |         ^|    |                    ||          ^   |^
  +            +           +           +           +           +            +           +           +           +
 9            8           7           6           5           4            3           2           1           0  ppm

25x VERTICAL EXPANSION
                         ^         ^         ^^    ^                    ^^              ^
                         |         |         ||    |                    ||              |^
                         |  ^      |         ||    |   ^                ||          ^   ||
                 ^     ^||  |      |         ||   ^|^  |                ||         ^|^ ^||^
               ^^||^^^^|||| |^   ^^||     ^|^||  ^||| ||^ ^           ^^||        ^|^^^||||^
  +            +           +           +           +           +            +           +           +           +
 9            8           7           6           5           4            3           2           1           0  ppm
```

Notes from the lineshape analysis (Lorentzian deconvolution of each region):
- 8.175 (FWHM 19 Hz), 7.744 (28 Hz), 4.105 (21 Hz), 8.073 (5.7 Hz) are **exchange‑broadened (NH/OH‑type)** singlets — no resolvable J.
- 5.526 is a genuine **1:2:1 triplet**, line spacings 6.65 / 6.73 Hz.
- 3.778 fits two equal lines 5.7 Hz apart (**doublet**), each 6–7 Hz wide.
- 1.658 is a sharp singlet (3.0 Hz) with ¹³C satellites at 1.783/1.530 ppm (¹J_CH = 126 Hz, 0.55 % each → a C‑bound CH₃/CH₂). Its Lorentzian/broad wings are what fills 1.2–1.6 and 3.0–3.2 ppm; those are **not** separate peaks.
- 1.907 (sharp s) = trace acetic acid; 1.05 (t, 7.0), 0.92 (two t, 6.9), 1.22 = trace aliphatic impurities; 3.359 = H₂O; 2.500 (quint, 1.7 Hz) = DMSO‑d5.

## Peak table

Integrals normalised to the δ 8.073 line = 1.00 H (the 7 compound resonances sum to ≈ 11 H).

| δ (ppm) | region (ppm) | mult | J (Hz) | integral | assignment |
|---|---|---|---|---|---|
| 8.175 | 8.125–8.330 | br s | – | 0.72 | NH/OH (broad) |
| 8.073 | 8.015–8.125 | br s | – | 1.00 | CH/NH |
| 7.744 | 7.630–7.900 | br s | – | 1.11 | NH/OH (broad) |
| 5.526 | 5.440–5.600 | t | 6.7 | 1.28 | NH (coupled to CH₂) |
| 4.105 | 4.000–4.210 | br s | – | 0.44 | OH/NH (broad) |
| 3.778 | 3.700–3.860 | d | 5.7 | 2.70 | CH/CH₂ |
| 3.359 | 3.310–3.410 | s | – | 2.11 | **H₂O** |
| 2.500 | 2.440–2.570 | quint | 1.7 | 0.66 | **DMSO‑d5** |
| 1.907 | 1.885–1.930 | s | – | 0.02 | impurity (AcOH) |
| 1.658 | 1.600–1.720 | s | – | 3.69 | CH₃/CH₂ (¹J_CH 126 Hz) |
| 1.224 | 1.190–1.260 | s | – | 0.04 | impurity |
| 1.050 | 1.000–1.100 | t | 7.0 | 0.05 | impurity (ethyl) |
| 0.922 | 0.850–0.990 | m (2 × t) | 6.9 | 0.04 | impurity |

```json
{"peaks": [
 {"shift": 8.175, "range": [8.125, 8.330], "mult": "br s", "J": [], "integral": 0.72},
 {"shift": 8.073, "range": [8.015, 8.125], "mult": "br s", "J": [], "integral": 1.00},
 {"shift": 7.744, "range": [7.630, 7.900], "mult": "br s", "J": [], "integral": 1.11},
 {"shift": 5.526, "range": [5.440, 5.600], "mult": "t", "J": [6.7], "integral": 1.28},
 {"shift": 4.105, "range": [4.000, 4.210], "mult": "br s", "J": [], "integral": 0.44},
 {"shift": 3.778, "range": [3.700, 3.860], "mult": "d", "J": [5.7], "integral": 2.70},
 {"shift": 3.359, "range": [3.310, 3.410], "mult": "s", "J": [], "integral": 2.11},
 {"shift": 2.500, "range": [2.440, 2.570], "mult": "quint", "J": [1.7], "integral": 0.66},
 {"shift": 1.907, "range": [1.885, 1.930], "mult": "s", "J": [], "integral": 0.02},
 {"shift": 1.658, "range": [1.600, 1.720], "mult": "s", "J": [], "integral": 3.69},
 {"shift": 1.224, "range": [1.190, 1.260], "mult": "s", "J": [], "integral": 0.04},
 {"shift": 1.050, "range": [1.000, 1.100], "mult": "t", "J": [7.0], "integral": 0.05},
 {"shift": 0.922, "range": [0.850, 0.990], "mult": "m", "J": [6.9], "integral": 0.04}
]}
```