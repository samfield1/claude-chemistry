## 1. What was in the file

`acqus`: Bruker 500 MHz (SFO1 = 499.8424 MHz), **1H**, solvent **CDCl₃**, pulprog `zgcppr`, TD = 32768 (16384 complex pts), SW = 8012.8 Hz (16.03 ppm), O1 = 2374.1 Hz (4.75 ppm), NS = 8, GRPDLY = 67.98, DTYPA = int32/BYTORDA = 0.

## 2. Processing applied

| step | setting |
|---|---|
| digital-filter / group delay | discarded first 68 complex points (GRPDLY = 67.98) |
| apodisation | exponential, LB = 0.3 Hz (lines are 0.7–1.0 Hz wide, so almost no broadening) |
| zero-fill | 16 k → 64 k (0.12 Hz/pt), FT, spectrum reversed (Bruker convention) |
| phase | PH0 = +154°, PH1 = 0° — fixed from the complex phase of 5 isolated lines (0.0, 2.27, 3.09, 4.03 ppm all gave −150 ± 4°, no frequency dependence ⇒ no first-order term) |
| baseline | cubic smoothing spline through 9 signal-free windows, subtracted (residual flatness ≈ 2 × noise) |
| referencing | internal **TMS line set to 0.000 ppm** (CHCl₃ then falls at 7.279) |
| S/N | singlet at 2.265 ppm: 8 × 10⁴ : 1 (noise σ = 8.3 × 10³ a.u.) |

Figure written to **`spectrum.png`** (full spectrum with shaded integral regions + 8 zoom panels). Inline preview:

```
FULL SPECTRUM (clipped at 25 % of tallest peak; # = clipped top)
                                                                      #
                                                                      |
                                                                      |
                                                                      | |
                                                                      | |    |
                                                                      | |    |                   |
                                                            |         | ||   |                   |
          |                                      |          |         | ||   |                   |
          |                                      |          |        || ||   |                   |
          |                                     ||          |       ||||||  ||                   |
  ----------------------------------------------------------------------------------------------------
  8          7           6           5           4          3           2           1           -0   ppm
   (CHCl3)                                     4.03       3.09      2.27 2.0  1.67             (TMS)
```

```
ZOOM 2.20–1.90                                 ZOOM 1.80–1.56
            |                                              |||
            ||       ||                                    |||        ||
           ||||      ||                                   |||||  ||||||||
       ||||||||||  ||||| |                              |||||||||||||||||
    |||||||||||||||||||||||||    ||||||||||          |||||||||||||||||||||
 2.20        2.10        2.00                     1.80      1.70      1.60
```

## 3. Peak table

Integrals normalised to the sharp 3H singlet (2.265 ppm = 3.00 H). Lines in the ring multiplets are intrinsically broad (5–11 Hz apparent width vs 1.0 Hz for the singlets), so the couplings are **not resolved** — no J can be quoted honestly for them.

| # | δ (ppm) | integrated range (ppm) | mult. | J (Hz) | integral (H) | apparent line spacings / notes |
|---|---|---|---|---|---|---|
| 1 | 7.279 | 7.22 – 7.34 | s | – | 0.13 | residual **CHCl₃** (solvent) |
| 2 | 4.027 | 3.95 – 4.11 | m (br) | – | **0.93 → 1 H** | single unresolved hump, FWHM 10.8 Hz; best fit as t, J ≈ 4 Hz (not reliable) |
| 3 | 3.085 | 3.03 – 3.14 | m (br) | – | **1.77 → 2 H** | FWHM 11.0 Hz, shoulders at 2.6 / 4.3 Hz |
| 4 | 2.313 | 2.302 – 2.324 | s | – | 0.14 | sharp (1.3 Hz) minor/trace line |
| 5 | 2.265 | 2.246 – 2.284 | s | – | **3.00 → 3 H** | FWHM 1.3 Hz; ¹³C satellites at 2.395/2.130 (±66 Hz, 1.1 % total) |
| 6 | 2.04 (2.15–1.92) | 1.92 – 2.15 | m | – | **6.21 → 6 H** | ≥15 lines; recurring spacings ≈ 7.3, 5.9, 4.3 Hz |
| 7 | 1.67 (1.73–1.60) | 1.59 – 1.77 | m | – | **2.94 → 3 H** | 4 maxima: 1.686/1.672/1.667/1.658 (Δ = 7.1, 2.5, 4.5 Hz) |
| 8 | 0.000 | −0.03 – 0.03 | s | – | 0.26 | **TMS** (reference) |

Total analyte H (rows 2,3,5,6,7) = **14.9 ≈ 15 H**, i.e. a clean 1 : 2 : 3 : 6 : 3 pattern — fully consistent with a *N*-methyl-tropane alcohol (tropine, C₈H₁₅NO: H-3 4.03; H-1/H-5 3.09; N-CH₃ 2.27 s; 6 H at 2.0; 2 CH + OH at 1.67).

Caveats: (i) the intense 2.265 singlet carries a broad, one-sided "pedestal" (≈0.3 % of its height, extending ~80 Hz to low field — the classic Bruker first-point/digital-filter distortion). Integrating 2.28–2.44 ppm gives an apparent extra 0.7 H that is **mostly this artefact**, so I excluded it and report only the genuine sharp line at 2.313. (ii) The same pedestal makes CHCl₃ look slightly dispersive and limits integral accuracy to ≈ ±5 %.

## 4. JSON

```json
{"peaks": [{"shift": 7.279, "range": [7.22, 7.34], "mult": "s", "J": [], "integral": 0.13}, {"shift": 4.027, "range": [3.95, 4.11], "mult": "m", "J": [], "integral": 0.93}, {"shift": 3.085, "range": [3.03, 3.14], "mult": "m", "J": [], "integral": 1.77}, {"shift": 2.313, "range": [2.302, 2.324], "mult": "s", "J": [], "integral": 0.14}, {"shift": 2.265, "range": [2.246, 2.284], "mult": "s", "J": [], "integral": 3.0}, {"shift": 2.04, "range": [1.92, 2.15], "mult": "m", "J": [], "integral": 6.21}, {"shift": 1.67, "range": [1.59, 1.77], "mult": "m", "J": [], "integral": 2.94}, {"shift": 0.0, "range": [-0.03, 0.03], "mult": "s", "J": [], "integral": 0.26}]}
```