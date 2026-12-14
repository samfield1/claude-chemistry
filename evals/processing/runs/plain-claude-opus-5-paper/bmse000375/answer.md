## Processing

| step | what I did |
|---|---|
| read | Bruker `fid` + `acqus`: TD 32768 (16384 complex), SW 7002.8 Hz (14.01 ppm), SFO1 499.8423 MHz, NS 4, `zgpr` (presat), DECIM 24 / DSPFVS 12 |
| digital filter | group delay 70.167 pts removed as an exact frequency‑domain linear phase (checked: it puts the echo top at t = 0) |
| window | exponential, LB = 0.5 Hz (natural lines are ~1–2 Hz) |
| zero fill | 16384 → 65536 (0.107 Hz/pt) |
| FT | complex FT + reverse |
| phase | PH0 = −7.2°, PH1 = −13.3°. I set it by forcing the *real* baseline to zero in all signal‑free windows (the dispersion tails of the huge methyl lines give Re/Im = tan ε, which was beautifully linear in frequency). Check: the 7.27 line is now a symmetric absorption line with an antisymmetric imaginary part. |
| baseline | cubic spline through medians of signal‑free 0.1 ppm windows. Residual baseline < 0.3 % of peak height; noise σ ≈ 600 (peak max 1.0 × 10⁷) |
| referencing | the sharp singlet at +0.035 ppm (raw axis) set to 0.000 → the other sharp singlet lands at **7.270** (residual CHCl₃, lit. 7.26) — two independent references agree, so the calibration is solid |

Figure written to **`spectrum.png`** (full spectrum with integral regions + integrals shown, plus six expansions: 7.27, 2.35, 2.2–1.8, 1.45–1.25, 1.06–0.95, 0.94–0.80 ppm).

Nothing at all appears between 2.45 and 7.24 ppm or above 7.3 (no residual HDO, flat noise at 4.70) — all the sample signal is in 0.8–2.4 ppm.

## Peak table

Integrals normalised so the three CH₃ doublets average 3.00 H.

| δ (ppm) | region (ppm) | mult | J (Hz) | integral (H) | note |
|---|---|---|---|---|---|
| 7.270 | 7.240 – 7.300 | s | – | 0.13 | residual CHCl₃ |
| 2.351 | 2.300 – 2.400 | ddd | 13.0, 3.9, 2.2 | 0.92 | 8 lines, fit rms 0.04 Hz |
| 1.996 | 1.775 – 2.200 | m | – | 5.59 | one contiguous, strongly overlapped block (never returns to baseline) |
| 1.361 | 1.265 – 1.448 | m | – | 1.94 | |
| 1.010 | 0.995 – 1.028 | d | 6.4 | 2.97 | CH₃ |
| 0.913 | 0.898 – 0.930 | d | 6.8 | 2.92 | CH₃ |
| 0.852 | 0.838 – 0.870 | d | 6.8 | 3.11 | CH₃ |
| 0.000 | −0.020 – 0.020 | s | – | 0.13 | reference (TMS) |

Additional weak, interleaved lines (~8–10 % of a minor diastereomer): extra CH₃ doublets at 0.825, 0.886, 0.943, 0.984 (≈0.25–0.33 H each, J ≈ 6.5–6.7) and multiplets at 1.56–1.70 (0.26 H) and 2.27–2.32 (0.06 H). They are not separable from the major doublets by integration, so I kept them out of the main rows.

Sanity check: 0.92 + 5.59 + 1.94 + 9.0 ≈ 17.5 ≈ **18 H** — i.e. three CH₃ doublets (J ≈ 6.4–6.8), one H as a ddd (13.0, 3.9, 2.2 Hz) α to a carbonyl, 2 H at 1.36 and ~5–6 H at 1.8–2.2, nothing O/N‑bound. That is exactly the menthone (2‑isopropyl‑5‑methylcyclohexan‑1‑one) pattern, with isomenthone as the minor diastereomer.

```json
{"peaks": [{"shift": 7.270, "range": [7.240, 7.300], "mult": "s", "J": [], "integral": 0.13}, {"shift": 2.351, "range": [2.300, 2.400], "mult": "ddd", "J": [13.0, 3.9, 2.2], "integral": 0.92}, {"shift": 1.996, "range": [1.775, 2.200], "mult": "m", "J": [], "integral": 5.59}, {"shift": 1.361, "range": [1.265, 1.448], "mult": "m", "J": [], "integral": 1.94}, {"shift": 1.010, "range": [0.995, 1.028], "mult": "d", "J": [6.4], "integral": 2.97}, {"shift": 0.913, "range": [0.898, 0.930], "mult": "d", "J": [6.8], "integral": 2.92}, {"shift": 0.852, "range": [0.838, 0.870], "mult": "d", "J": [6.8], "integral": 3.11}, {"shift": 0.000, "range": [-0.020, 0.020], "mult": "s", "J": [], "integral": 0.13}]}
```