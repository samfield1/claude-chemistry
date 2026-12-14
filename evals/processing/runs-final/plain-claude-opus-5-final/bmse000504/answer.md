## Processing

**Acquisition (from `acqus`)** — Bruker 400 MHz (SFO1 = 400.131881 MHz), `zgpr` (presaturation), D₂O, 306 K, NS = 4, TD = 32768 (→ 16384 complex points), SW = 4807.69 Hz (12.015 ppm), carrier O1 at 4.700 ppm, DSPFVS 12 / DECIM 32.

**Pipeline**

| step | what I did |
|---|---|
| digital filter | removed group delay GRPDLY = 72.125 (DSPFVS/DECIM table) using the *exact fractional* shift (`truncate=False`) so no residual linear phase is introduced |
| window | exponential, LB = 0.3 Hz (checked against no-window: no real splitting is lost) |
| zero-fill / FT | 16384 → 131072, FFT, reversed to high→low ppm |
| phase | PH0 = +179.3°, PH1 = −115.5°. Obtained by maximising Re(∫S dν) over 9 isolated multiplets (background-subtracted); cross-checked with ACME entropy minimisation (188°/−122°). Residual phase error ≤ 10° on every strong multiplet |
| baseline | rolling 8th-percentile (0.6 ppm window) + Gaussian smooth, subtracted. Residual offsets ≤ 0.03 % of the tallest line; σ(noise) ≈ 1.5×10³ vs tallest peak 4.9×10⁶ (S/N ≈ 3000) |
| referencing | internal DSS singlet set to 0.000 ppm (it sat at 0.025 ppm from the raw O1/BF1 axis) |

**Spectrum:** `spectrum_bmse000504.png` — top panel = full spectrum with the integrated regions shaded and integrals labelled, middle row = six multiplet expansions, bottom = 0.6–1.85 ppm expansion.

Two things worth flagging before the table:
* The 4.55–4.95 ppm window is **grey/blank** — HDO was presaturated, so any analyte resonance there (e.g. an exocyclic =CH₂) is destroyed and cannot be integrated.
* The DSS reference line is 1.3 Hz wide (FWHM) while the analyte lines are 2.6–14 Hz wide, i.e. the compound itself is line-broadened; several multiplets (2.74, 1.66, 1.69) are genuinely unresolved, so I report them as broad singlets rather than inventing J values.

## Peak table

Integrals normalised so that the three clean CH₂ multiplets (2.74 / 2.32 / 2.00) = 2.00 H each.

| δ (ppm) | region (ppm) | mult. | J (Hz) | integral (H) |
|---|---|---|---|---|
| 7.260 | 7.22–7.30 | s (sharp, ~1.5 Hz) | – | 0.18 |
| 5.371 | 5.28–5.44 | m (6–7 lines, allylic fine splitting) | 1.7 | 0.94 |
| 2.737 | 2.69–2.79 | br s (unresolved m, 10 Hz wide) | – | 1.96 |
| 2.321 | 2.28–2.37 | t | 6.5 | 2.03 |
| 1.995 | 1.955–2.045 | t | 7.1 | 2.01 |
| 1.694 | 1.676–1.715 | br s | – | 2.39 (3 H by Lorentzian fit: 2.6) |
| 1.659 | 1.630–1.676 | br s | – | 5.84 (6 H by fit: 5.8) |
| 1.571 | 1.52–1.625 | m (sharp lines on broad base) | – | 1.01 |
| 1.35 | 1.18–1.52 | m (envelope, minor sharp lines) | – | 1.07 |
| 1.00 | 0.92–1.12 | m (envelope, minor) | – | 0.34 |
| 0.862 | 0.845–0.885 | s (minor) | – | 0.06 |
| 0.000 | −0.03–0.03 | s (DSS internal reference, 9 H) | – | 0.15 |

Quick read: 9 H of allylic/vinylic methyl (6 H at 1.659 + 3 H at 1.694, Δ = 14.2 Hz), one olefinic H at 5.371 showing only small (~1.7 Hz) allylic couplings, a –CH₂CH₂– unit (2.00/2.32, J ≈ 7 Hz) and one isolated 2 H at 2.74 — i.e. an isoprenoid-type skeleton, ~16–17 H visible. The entries below 1.5 ppm (plus the sharp 7.26 line) are low-level sharp impurities sitting on the broad envelope, not part of the main multiplet pattern.

```json
{"peaks": [{"shift": 7.260, "range": [7.22, 7.30], "mult": "s", "J": [], "integral": 0.18}, {"shift": 5.371, "range": [5.28, 5.44], "mult": "m", "J": [1.7], "integral": 0.94}, {"shift": 2.737, "range": [2.69, 2.79], "mult": "br s", "J": [], "integral": 1.96}, {"shift": 2.321, "range": [2.28, 2.37], "mult": "t", "J": [6.5], "integral": 2.03}, {"shift": 1.995, "range": [1.955, 2.045], "mult": "t", "J": [7.1], "integral": 2.01}, {"shift": 1.694, "range": [1.676, 1.715], "mult": "br s", "J": [], "integral": 2.39}, {"shift": 1.659, "range": [1.630, 1.676], "mult": "br s", "J": [], "integral": 5.84}, {"shift": 1.571, "range": [1.52, 1.625], "mult": "m", "J": [], "integral": 1.01}, {"shift": 1.35, "range": [1.18, 1.52], "mult": "m", "J": [], "integral": 1.07}, {"shift": 1.00, "range": [0.92, 1.12], "mult": "m", "J": [], "integral": 0.34}, {"shift": 0.862, "range": [0.845, 0.885], "mult": "s", "J": [], "integral": 0.06}, {"shift": 0.000, "range": [-0.03, 0.03], "mult": "s", "J": [], "integral": 0.15}]}
```