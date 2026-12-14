## Processing

**Pipeline** (nmrglue, from the raw Bruker `fid` + `acqus`):

| step | detail |
|---|---|
| read | TD = 32768 → 16384 complex points, BF1 = 499.84 MHz, SW = 8012.8 Hz, NS = 32, CDCl₃, `zgcppr` (presat @ 4.66 ppm) |
| digital filter | group-delay removal (GRPDLY = 67.98) |
| window | exponential, LB = 0.3 Hz (lines are 1.5–2.5 Hz, so only light broadening) |
| zero-fill / FT | 16 k → 64 k, complex FT, reverse |
| phase | ACME entropy minimisation → **PH0 = −94.1°, PH1 = −175.8°**; real/magnitude ratio at every peak = 0.96–1.00, so phasing is good across the whole width |
| baseline | airPLS (λ = 5·10⁹) on the real spectrum; residual baseline < 0.15 % of tallest peak |
| reference | TMS singlet set to 0.000 ppm (CHCl₃ then falls at 7.263 ✓) |

Spectrum written to **`spectrum.png`** (full view with integral regions shaded + two expansions: 7.85–6.60 ppm and 4.65–1.30 ppm).

```
 1H NMR  499.84 MHz  CDCl3
                                        3.83 3.75
                                          ||  ||
                                          ||  ||                 1.40
  7.70  7.56  7.32 6.79/6.74    4.50      ||  ||   3.32  2.4-3.1  /\
   |     |     ||    |||         /\        ||  ||    |   /\/\/\/\  ||
___|_____|_____||____|||_________||________||__||____|___||||||||__||___  TMS
  8     7           6      5      4         3        2       1       0  ppm
```

## Peak table

Integrals normalised to the 1.40 ppm doublet = 3.00 H.

| # | δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|---|
| 1 | 7.703 | 7.655–7.745 | br s (fwhm 5.9 Hz) | – | 0.94 |
| 2 | 7.561 | 7.520–7.600 | s | – | 0.69 |
| 3 | 7.317 | 7.286–7.356 | d | 8.5 | 0.93 |
| 4 | 6.787 | 6.765–6.806 | d | 2.1 | 0.89 |
| 5 | 6.742 | 6.712–6.765 | dd | 8.5, 2.2 | 0.81 |
| 6 | 4.497 | 4.440–4.572 | dq | 10.4, 6.1 | 0.60 |
| 7 | 3.827 | 3.800–3.862 | s | – | 2.90 |
| 8 | 3.747 | 3.712–3.788 | s | – | 2.74 |
| 9 | 3.318 | 3.258–3.362 | br d | 11.6 | 0.98 |
| 10 | 3.092 | 3.015–3.148 | dd | 12.3, 1.5 | 1.04 |
| 11 | 2.916 | 2.830–3.015 | m | – | 2.10 |
| 12 | 2.742 | 2.695–2.830 | m | – | 2.11 |
| 13 | 2.653 | 2.593–2.695 | m | – | 1.05 |
| 14 | 2.542 | 2.500–2.593 | m | – | 1.07 |
| 15 | 2.469 | 2.420–2.500 | ddd | 12.9, 3.7, 3.0 | 0.97 |
| 16 | 1.697 | 1.652–1.762 | m | – | 1.20 |
| 17 | 1.519 | 1.450–1.592 | q (app., 3 × ~12 Hz) | 12.2 | 1.32 |
| 18 | 1.399 | 1.355–1.435 | d | 6.2 | 3.00 |

**Total = 25.3 H** (≈ 26 H).

Not in the table (solvent/reference/artefacts): CHCl₃ 7.263 (s, 0.49 H, with its ¹³C satellites at 7.467/7.059, ±104 Hz), H₂O 1.620 (s, 0.89 H), TMS 0.009 (s). Several 1–3 % impurity lines (7.747, 3.97–3.89, 1.25, 0.86–0.90).

**Notes / caveats**

- Peaks 2 (7.561) and 6 (4.497) read low (0.69, 0.60 H). These are almost certainly 1 H each: the recycle time is short (D1 = 2 s, AQ = 2.0 s) so slowly-relaxing isolated protons are partly saturated, and 4.50 ppm sits only 77 Hz from the `zgcppr` presaturation frequency (4.66 ppm). Don't over-interpret those two integrals.
- Peaks 4/5 (0.89 + 0.81 = 1.70) are one 2 H pair split at the 6.774 ppm minimum; the pair integrates slightly low for the same relaxation reason.
- Self-consistent reading of the data: a 1,2,4-trisubstituted (11-substituted indole) ring — 7.317 d(8.5) / 6.742 dd(8.5, 2.2) / 6.787 d(2.1) — plus NH 7.70 br, a vinyl-ether CH 7.561 s, two OCH₃ (ArOMe 3.827, CO₂Me 3.747), CH₃–CH–O at 1.399 d(6.2)/4.497 dq(10.4, 6.1), and 11 CH/CH₂ H between 1.45 and 3.36. That is 26 H, i.e. C₂₂H₂₆N₂O₄ — a methoxy-heteroyohimbine (ajmalicine/reserpinine type) alkaloid.

```json
{"peaks": [{"shift": 7.703, "range": [7.655, 7.745], "mult": "br s", "J": [], "integral": 0.94}, {"shift": 7.561, "range": [7.520, 7.600], "mult": "s", "J": [], "integral": 0.69}, {"shift": 7.317, "range": [7.286, 7.356], "mult": "d", "J": [8.5], "integral": 0.93}, {"shift": 6.787, "range": [6.765, 6.806], "mult": "d", "J": [2.1], "integral": 0.89}, {"shift": 6.742, "range": [6.712, 6.765], "mult": "dd", "J": [8.5, 2.2], "integral": 0.81}, {"shift": 4.497, "range": [4.440, 4.572], "mult": "dq", "J": [10.4, 6.1], "integral": 0.60}, {"shift": 3.827, "range": [3.800, 3.862], "mult": "s", "J": [], "integral": 2.90}, {"shift": 3.747, "range": [3.712, 3.788], "mult": "s", "J": [], "integral": 2.74}, {"shift": 3.318, "range": [3.258, 3.362], "mult": "br d", "J": [11.6], "integral": 0.98}, {"shift": 3.092, "range": [3.015, 3.148], "mult": "dd", "J": [12.3, 1.5], "integral": 1.04}, {"shift": 2.916, "range": [2.830, 3.015], "mult": "m", "J": [], "integral": 2.10}, {"shift": 2.742, "range": [2.695, 2.830], "mult": "m", "J": [], "integral": 2.11}, {"shift": 2.653, "range": [2.593, 2.695], "mult": "m", "J": [], "integral": 1.05}, {"shift": 2.542, "range": [2.500, 2.593], "mult": "m", "J": [], "integral": 1.07}, {"shift": 2.469, "range": [2.420, 2.500], "mult": "ddd", "J": [12.9, 3.7, 3.0], "integral": 0.97}, {"shift": 1.697, "range": [1.652, 1.762], "mult": "m", "J": [], "integral": 1.20}, {"shift": 1.519, "range": [1.450, 1.592], "mult": "q", "J": [12.2], "integral": 1.32}, {"shift": 1.399, "range": [1.355, 1.435], "mult": "d", "J": [6.2], "integral": 3.00}]}
```