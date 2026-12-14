## Processing

**Raw data** (`acqus`): Bruker, `zgcppr`, 499.842 MHz, CD₃OD, 298 K, NS=16, TD = 19478 → 9739 complex points, SW = 6493.5 Hz (12.99 ppm), GRPDLY = 67.99.

Pipeline I ran:

| step | what I did |
|---|---|
| read | stripped the 1024‑word block zero‑padding (9856 → 9739 cplx pts) |
| digital filter | removed DSP group delay (69 pts, `remove_digital_filter`) |
| window / zf | exponential, LB = 0.5 Hz; zero‑fill to 32 k; first point ×0.5 |
| FT | complex FT, reversed to Bruker order (0.198 Hz/pt) |
| phase | p0/p1 fitted from 5 isolated lines (min. negative lobe per line, then linear fit vs. frequency — the fit was strictly linear, r≈1): **p0 = +248.1°, p1 = −225.7°** (residual ≈0.6 pt of group delay) |
| baseline | peak‑masked cubic B‑spline (150 knots) on signal‑free points; residual offset ≤ 3×10³ vs. 5.7×10⁸ tallest peak (~5 ppm of full height) |
| reference | residual CH₃OD set to 3.31 ppm (+0.0131 ppm vs. the raw SR = 0 axis) |

Noise (σ) = 1.3×10³ → S/N ≈ 4×10⁵ on the tallest line. Figure saved as **`spectrum.png`** (full + 20× vertical trace + multiplet insets). Text preview:

```
full scale (0.3 – 9.2 ppm)
                                                                               |
                                               |                               |
                                               |                               |
                                               |        |                      |
                |              |               |  |    ||                      |
----------------------------------------------------------------------------------
  +           +           +           +           +            +           +           +           +
 9           8           7           6           5            4           3           2           1

x25 vertical zoom
      |         |               |         |        |          |||||    ||                    ||| |
----------------------------------------------------------------------------------
```

Multiplet detail (each panel normalised to its own tallest line):

```
 3.74 (t, J=5.9)        3.31 (t)+3.25 (q)            1.33 (t, J=7.3)
      ###                       ##       #                 ##
     #####                      ###     ###               ####
    #######       #            ####     ####             ######
  ###########   #######     ##########  ######         #########
#########################  #########################  #############
```

## Peak table

Integrals normalised to the 3.937 singlet = 3.00 H (region integration of the baseline‑corrected real spectrum; ±3 % reproducibility on window choice).

| δ (ppm) | range (ppm) | mult. | J (Hz) | integral (H) | assignment / note |
|---|---|---|---|---|---|
| 7.829 | 7.798–7.868 | m | ≈2.4 (3 lines, 2.38 & 2.46) | 0.62 | unresolved, broader (FWHM 2.4 Hz) |
| 6.525 | 6.498–6.553 | s | – | 0.91 | sharp (FWHM 1.7 Hz), ¹J(CH) = 159 Hz from satellites |
| 3.937 | 3.903–3.973 | s | – | **3.00** | O/N–CH₃ (¹J(CH) = 145 Hz) — normalisation anchor |
| 3.741 | 3.705–3.779 | t | 5.95 | 2.02 | –CH₂– of an X–CH₂–CH₂–Y unit |
| 3.310 | 3.287–3.336 | t | 5.94 | 2.73 | partner CH₂ (2 H) **+ residual CH₃OD (~0.7 H) on top** |
| 3.254 | 3.215–3.287 | q | 7.27 | 4.09 | 2 × N–CH₂ (1:3:3:1) |
| 1.328 | 1.295–1.362 | t | 7.27 | 5.78 | 2 × CH₃ (1:2:1), ¹J(CH) = 128 Hz |
| 8.626 | 8.598–8.653 | t | 5.54 | 0.11 | minor component (NH‑type triplet) |
| 5.702 | 5.673–5.728 | s | – | 0.08 | minor component |
| 4.949 | 4.913–4.988 | s (br) | – | 0.09 | HDO |

Notes
- The 3.254 q / 1.328 t pair is a clean 4 H : 6 H ethyl pattern (two equivalent N‑ethyls, e.g. an amine‑salt counter‑ion); 3.741/3.310 are a mutually coupled CH₂CH₂ (identical J = 5.95 Hz).
- Deliberately **not** listed as peaks: ¹³C satellites (±64 Hz about 1.328, ±72 Hz about 3.937, ±70 Hz about 3.741, ±79 Hz about 6.525 — each 0.5 % of its parent) and ±22.7 Hz spinning sidebands (1.268/1.360, 3.879/3.971, 3.776, …). Each is ≤0.5 % and would otherwise pollute the table.
- The 3.31 integral is the only non‑stoichiometric one because the solvent line sits essentially on the triplet centre; the compound part is 2.0 H. Referencing rests on that solvent line, so the whole scale carries ≈±0.01 ppm systematic uncertainty (raw SR = 0 axis would put everything 0.013 ppm lower).

```json
{"peaks": [{"shift": 7.829, "range": [7.798, 7.868], "mult": "m", "J": [2.4], "integral": 0.62}, {"shift": 6.525, "range": [6.498, 6.553], "mult": "s", "J": [], "integral": 0.91}, {"shift": 3.937, "range": [3.903, 3.973], "mult": "s", "J": [], "integral": 3.0}, {"shift": 3.741, "range": [3.705, 3.779], "mult": "t", "J": [5.95], "integral": 2.02}, {"shift": 3.31, "range": [3.287, 3.336], "mult": "t", "J": [5.94], "integral": 2.73}, {"shift": 3.254, "range": [3.215, 3.287], "mult": "q", "J": [7.27], "integral": 4.09}, {"shift": 1.328, "range": [1.295, 1.362], "mult": "t", "J": [7.27], "integral": 5.78}, {"shift": 8.626, "range": [8.598, 8.653], "mult": "t", "J": [5.54], "integral": 0.11}, {"shift": 5.702, "range": [5.673, 5.728], "mult": "s", "J": [], "integral": 0.08}, {"shift": 4.949, "range": [4.913, 4.988], "mult": "br s", "J": [], "integral": 0.09}]}
```