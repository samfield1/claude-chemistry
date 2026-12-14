## Processing

**Acquisition (from `acqus`):** Bruker XWIN‑NMR, 5 mm TXO probe, `zgpr` (water presaturation), ¹H at SFO1 = 499.84235 MHz, SW = 7002.80 Hz (14.01 ppm), O1 = 2349.75 Hz (carrier = 4.701 ppm ≈ H₂O), TD = 32768 (16384 complex), NS = 4, solvent D₂O, DECIM 24 / DSPFVS 12.

**Pipeline**

| step | what I did |
|---|---|
| digital filter | removed Bruker group delay (72 pts, DECIM 24/DSPFVS 12) |
| apodisation | exponential, LB = 0.3 Hz |
| zero‑fill | 16 384 → 65 536 complex (0.107 Hz/pt), first point ×0.5 |
| FT | complex FFT + reverse |
| phase | **p0 = +43.5°, p1 = −52.7°** — obtained by fitting complex Lorentzians to the two isolated lines (7.267 and 0.000 ppm) and solving for the linear phase ramp; cross‑checked against region complex‑integral phases and a negative‑area grid search (all three agree to ±2°) |
| baseline | signal‑masked (local max–min detector), median‑smoothed baseline of the signal‑free points, interpolated + smoothed, subtracted. Residual baseline offset = 25 vs noise σ = 740 (i.e. flat) |
| referencing | the sharp singlet at raw δ 0.037 (DSS internal standard) set to **0.000 ppm**; this is self‑consistent with the carrier‑derived scale (water at 4.701 ppm) |

Note: the raw data had a large **rolling offset in the imaginary channel**, which in the unphased real part masqueraded as a huge "broad hump" from 0.2–0.9 ppm. It is an artefact and disappears on correct phasing + baseline correction — worth knowing if you reprocess.

## Spectrum

Full figure (overview + 8 zoom panels with the integral regions shaded): **`spectrum.png`** in the work dir. Quick inline view:

```
   intensity (sqrt scale)
                                                                                  ^^
                                                                                  ||
                                                                                  ||
                                                                                  ||
                                                                                  ||
                                                                                  ||
                                                                                  ||
                                                                                  ||
                                                                                  ||
                                                                               ^  ||
                                                                               |  ||
                                                  ^                            | ^||
                                                  |^                     ^^^   | |||
                   ^                              ||                     |||^  |^|||       ^^
                   |                              ||                     ||||  |||||       ||
                   |                              ||                     |||| ^|||||       ||
                   |                              ||                     ||||^||||||       ||
                   |                              ||                     |||||||||||^      ||
                   |                             ^||^               ^ ^^^||||||||||||      ||
  ^^^^^^^^^^^^^^^^^|^^^^^^^^^^^^^^^^^^^^^^^^^^^^^||||^^^^^^^^^^^^^^^|^|||||||||||||||^^^^^^||^^^^^
  ----------+---------+---------+---------+---------+---------+---------+---------+---------+-----
            8         7         6         5         4         3         2         1         0   ppm
```

Nothing above noise between 2.1 and 4.0 ppm or 4.2–7.2 ppm (presat hole at ~4.70 ppm). Noise σ ≈ 7.4 × 10², tallest line 1.8 × 10⁷ (S/N ≈ 24 000).

## Peak table

Normalisation: 1 H = 2.511 × 10⁸ (area units), taken as ⅓ of the mean of the two clean CH₃ doublets at 0.959/0.920 ppm.

| δ (ppm) | region (ppm) | mult | J (Hz) | integral | nominal H |
|---|---|---|---|---|---|
| 7.266 | 7.240 – 7.295 | s | – | 0.10 | trace impurity |
| 4.105 | 4.082 – 4.128 | m (narrow, W½ ≈ 9 Hz; app. 2.4) | – | 0.76 | 1 |
| 1.835 | 1.800 – 1.872 | ddd | 13.8, 6.1, 3.4 | 0.94 | 1 |
| 1.698 | 1.630 – 1.775 | m (≥3 overlapping spins) | – | 2.79 | 3 |
| 1.523 | 1.462 – 1.588 | m (octet‑like) | ≈ 6.9 | 0.81 | 1 |
| 1.277 | 1.215 – 1.330 | m (2 × td, app. 13, 3.2) | – | 1.77 | 2 |
| 1.088 | 1.045 – 1.130 | td | 13.0, 2.4 | 1.00 | 1 |
| 0.959 | 0.940 – 0.978 | d | 6.73 | 2.86 | 3 |
| 0.920 | 0.900 – 0.940 | d | 6.63 | 3.14 | 3 |
| 0.872 | 0.838 – 0.900 | d (+ overlapped 1 H m underneath) | 6.30 | 4.60 | 3 + ~1.5 |
| 0.000 | −0.025 – 0.025 | s | – | 0.09 | DSS reference (9 H of DSS) |

**Comments**

- Total for the analyte = **18.7 H**, and the pattern (3 × CH₃ d with J ≈ 6.3–6.7 Hz, a narrow 1 H CH–O at 4.105 ppm with W½ ≈ 9 Hz, and 7–8 H of ring/CH₂ between 1.0 and 1.9 ppm) is fully consistent with a **C₁₀H₂₀O monoterpene alcohol of the menthol family** (19 C‑H protons; the narrow 4.10 ppm multiplet implies an equatorial H–C–O, i.e. a neo/iso‑menthol type stereochemistry). Treat the ID as tentative — no 2D data here.
- The 0.838–0.900 ppm window unavoidably contains an extra ~1.5 H of overlapped ring CH (visible as the line at 0.889 ppm and the raised "floor" between 0.84 and 0.90), so that integral is high; the doublet itself is 3 H by comparison with its two partners (equal peak heights, 17.6–18.2 × 10⁶).
- Small lines at 0.75–0.81 and 0.99–1.05 ppm are the **¹³C satellites** of the methyl doublets (±62.5 Hz, ~1.1 % total) — not reported as peaks. Genuine trace impurities at ~2.05 and ~2.35 ppm (≤0.04 H each).
- Caveat on absolute integrals: D1 = 1 s with AQ = 2.34 s (TR ≈ 3.3 s), so slowly relaxing CH's (4.105, 1.523 ppm) read slightly low (0.76–0.81 instead of 1.00). Use a longer recycle delay if you need quantitative numbers.

```json
{"peaks": [{"shift": 7.266, "range": [7.240, 7.295], "mult": "s", "J": [], "integral": 0.10}, {"shift": 4.105, "range": [4.082, 4.128], "mult": "m", "J": [], "integral": 0.76}, {"shift": 1.835, "range": [1.800, 1.872], "mult": "ddd", "J": [13.8, 6.1, 3.4], "integral": 0.94}, {"shift": 1.698, "range": [1.630, 1.775], "mult": "m", "J": [], "integral": 2.79}, {"shift": 1.523, "range": [1.462, 1.588], "mult": "m", "J": [6.9], "integral": 0.81}, {"shift": 1.277, "range": [1.215, 1.330], "mult": "m", "J": [], "integral": 1.77}, {"shift": 1.088, "range": [1.045, 1.130], "mult": "td", "J": [13.0, 2.4], "integral": 1.00}, {"shift": 0.959, "range": [0.940, 0.978], "mult": "d", "J": [6.73], "integral": 2.86}, {"shift": 0.920, "range": [0.900, 0.940], "mult": "d", "J": [6.63], "integral": 3.14}, {"shift": 0.872, "range": [0.838, 0.900], "mult": "d", "J": [6.30], "integral": 4.60}, {"shift": 0.000, "range": [-0.025, 0.025], "mult": "s", "J": [], "integral": 0.09}]}
```