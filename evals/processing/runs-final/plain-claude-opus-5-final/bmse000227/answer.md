# Processed ¹H spectrum — `./bmse000227/1H`

**Spectrum image:** `spectrum.png` (full spectrum + 8 expansions + ×20 baseline/noise trace)

### Acquisition (from `acqus`)
400.13 MHz, `zg`, **NS = 1**, TD = 32768 (16384 complex), SW = 4807.7 Hz (12.02 ppm), AQ = 3.4 s, D₂O, TE 306 K, DIGMOD digital, DECIM 32 / DSPFVS 12 → GRPDLY 72.125.

### Processing actually applied
1. **Group delay**: fractional Fourier time-shift of the FID by 72.125 points (wrapped tail zeroed) — this removes the digital-filter pre-ramp *exactly*, so no residual 45° first-order phase is left.
2. **Apodisation / ZF**: exponential LB = 0.5 Hz, zero-fill 16 k → 64 k, first point ×0.5, FT.
3. **Phase**: p0 = −63°, p1 = +10° (grid + simplex minimisation of negative lobe area over the signal mask; validated independently by the complex-integral phase of 7 isolated lines → residual |Δφ| < 20°, mean ≈ 0). Final linewidths 1.7–2.2 Hz (DSS singlet FWHM 1.69 Hz) — good phase/shim.
4. **Baseline**: the sample is a 1-scan spectrum with **unsuppressed HDO** (4.7 M counts, ~2700× the largest solute line) sitting exactly on the carrier, which puts a broad pedestal under everything. Corrected with a rolling 12th-percentile baseline (0.12 ppm window, Gaussian-smoothed) plus a signal-masked offset refinement. Residual baseline offsets are now ≤0.15 × noise σ across 10 → −1 ppm (checked region-by-region).
5. **Referencing**: there is no `procs`/SR, so the acqus scale (0 ppm ≡ BF1) is arbitrary. The sample contains **DSS**: a sharp 9H singlet at −0.0930 ppm raw, and a 2H multiplet at 0.537 raw whose integral is 14.4 vs 61.8 for the singlet (= 2.1 H : 9 H ✓). Setting the DSS methyls to 0.000 (**+0.093 ppm**) puts its Si–CH₂ at 0.630 ppm, the literature value. All shifts below are on that DSS scale.
6. **Integration**: region sums with a local linear baseline taken from 0.012 ppm windows on either side; normalised so the 9 solute multiplets sum to 13 H. The 4.57–4.95 ppm HDO region is excluded (no peaks there other than water).

### Peak table

| # | δ (ppm) | range (ppm) | mult. | J (Hz) | integral (H) | assignment (biotin) |
|---|---------|-------------|-------|--------|--------------|---------------------|
| 1 | 4.601 | 4.569–4.629 | dd | 7.9, 4.9 | 1.01 | N–CH (C6a–H) |
| 2 | 4.436 | 4.403–4.463 | dd | 7.9, 4.5 | 1.00 | N–CH (C3a–H) |
| 3 | 3.348 | 3.305–3.383 | ddd | 8.7, 6.2, 4.5 | 1.00 | S–CH (C4–H) |
| 4 | 2.996 | 2.953–3.029 | dd | 13.1, 5.0 | 1.00 | S–CH₂ (H6′) |
| 5 | 2.770 | 2.733–2.801 | d | 13.0 | 0.99 | S–CH₂ (H6) |
| 6 | 2.185 | 2.119–2.251 | t | 7.5 | 2.03 | CH₂COO⁻ |
| 7 | 1.717 | 1.659–1.779 | m | ~7 | 0.95 | chain CH₂ (1 of 2) |
| 8 | 1.593 | 1.519–1.651 | m | — | 3.00 | chain CH₂ + 1H |
| 9 | 1.404 | 1.341–1.467 | m (quintet-like) | 7.6 | 2.02 | chain CH₂ |
| ref | 0.000 | −0.022–0.023 | s | — | 0.04 | DSS (CH₃)₃Si, 9H, reference |

Total solute integral = 13.0 H in the ratio **1:1:1:1:1:2:1:3:2** — exactly the 13 non-exchangeable protons of **biotin** (vitamin B7), and the J pattern is self-consistent (7.9 Hz ring CH–CH; the 4.5 Hz of peak 2 reappears in the ddd of peak 3; the 13.0–13.1 Hz geminal pair at 2.77/3.00). COOH/NH are not seen (D₂O exchange). J values come from parabolic line-position fits plus full Lorentzian multiplet least-squares fits (e.g. peak 3 fitted as ddd, 8.65/6.15/4.48 Hz).

Caveats: single scan, so S/N is modest (σ ≈ 110 on a 146 000 tallest line); peaks 7–9 are overlapping diastereotopic chain CH₂ protons, so only their combined regions are meaningful, and the 4.601 multiplet sits on the HDO shoulder (its integral carries the largest uncertainty, ~±3%).

```json
{"peaks": [{"shift": 4.601, "range": [4.569, 4.629], "mult": "dd", "J": [7.9, 4.9], "integral": 1.01}, {"shift": 4.436, "range": [4.403, 4.463], "mult": "dd", "J": [7.9, 4.5], "integral": 1.0}, {"shift": 3.348, "range": [3.305, 3.383], "mult": "ddd", "J": [8.7, 6.2, 4.5], "integral": 1.0}, {"shift": 2.996, "range": [2.953, 3.029], "mult": "dd", "J": [13.1, 5.0], "integral": 1.0}, {"shift": 2.77, "range": [2.733, 2.801], "mult": "d", "J": [13.0], "integral": 0.99}, {"shift": 2.185, "range": [2.119, 2.251], "mult": "t", "J": [7.5], "integral": 2.03}, {"shift": 1.717, "range": [1.659, 1.779], "mult": "m", "J": [], "integral": 0.95}, {"shift": 1.593, "range": [1.519, 1.651], "mult": "m", "J": [], "integral": 3.0}, {"shift": 1.404, "range": [1.341, 1.467], "mult": "m", "J": [7.6], "integral": 2.02}, {"shift": 0.0, "range": [-0.022, 0.023], "mult": "s", "J": [], "integral": 0.04}]}
```