## Processing

**What was in the file** (from `acqus`): Bruker 1D zg, 499.84 MHz ¹H, CDCl₃, TD = 19478 (9739 complex pts), SW = 6493.5 Hz (12.99 ppm), NS = 16, D1 = 2 s, DE = 12 µs, GRPDLY = 67.986.

**Pipeline**

| step | what I did |
|---|---|
| read | `nmrglue.bruker.read`, truncated to TD/2 = 9739 complex points |
| digital filter | group delay (67.986 pts) removed **exactly** as a first‑order phase in the frequency domain (`S·e^{2πi·grpdly·k/N}`) instead of the lossy FID‑truncation route |
| window | exponential, LB = 0.3 Hz (FID tail is only 0.2 % of max → negligible truncation) |
| zero fill / FT | 9739 → 65536, complex FT, reversed to Bruker ppm convention |
| phase | automatic (entropy/ACME minimisation, multi‑start): **PH0 = −57.0°, PH1 = +26.9°**. Sanity check: PH1 expected from the DE = 12 µs dead time is 360·SW·DE = 28° ✓, and the isolated TMS line is symmetric to <1 % |
| baseline | 7th‑order polynomial fit to 8 verified signal‑free windows; residual offset ≤ 0.1 σ_noise over 11 ppm |
| reference | TMS set to 0.000 ppm (−0.003 ppm correction). TMS linewidth 1.3 Hz → good resolution; the 3.3 Hz structure in the 0.9–1.3 region is real (no periodic time‑domain artefact, no ripple in blank regions) |

**Spectrum:** `spectrum.png` (full view + aromatic / 3.9–2.3 / 2.4–0.8 zooms, integrated regions shaded and labelled).

## Peak table

Integrals are normalised to the 1 H unit obtained by averaging the four clean one‑proton multiplets (2.79, 2.48, 1.78, 1.34 ppm); they sum to 29.4 → **29 H**. This is a dense, strongly overlapped spectrum (a polycyclic/terpenoid‑type skeleton carrying a monosubstituted phenyl), so almost every signal is a genuine higher‑order multiplet — I only quote J where lines are truly resolved and periodic.

| # | δ (ppm) | range (ppm) | mult | J (Hz) | integral | H |
|---|---|---|---|---|---|---|
| 1 | 7.34 | 7.16–7.43 | m (C₆H₅) | ≈7.5 (ortho; para‑H appears as t, J = 7.1, at 7.237) | 4.68 | 5 |
| 2 | 3.73 | 3.65–3.80 | m (symmetric 6‑line AB‑type) | 11.8, 5.1 | 2.04 | 2 |
| 3 | 3.20 | 3.14–3.27 | m | – | 1.15 | 1 |
| 4 | 3.11 | 3.03–3.14 | br m (unresolved, FWHM ≈ 15 Hz) | – | 1.10 | 1 |
| 5 | 2.79 | 2.73–2.86 | m (≈ddd) | 7.8, 7.5 | 1.01 | 1 |
| 6 | 2.63 | 2.51–2.72 | m (≥3 overlapping multiplets) | – | 3.08 | 3 |
| 7 | 2.48 | 2.41–2.51 | m | ≈4.8 | 0.96 | 1 |
| 8 | 2.16 | 2.09–2.23 | m | – | 1.98 | 2 |
| 9 | 2.00 | 1.93–2.09 | m | – | 3.03 | 3 |
| 10 | 1.78 | 1.72–1.82 | m (two broad humps) | 13.0 | 1.02 | 1 |
| 11 | 1.62 | 1.54–1.69 | m | ≈12.3 | 3.06 | 3 |
| 12 | 1.34 | 1.29–1.40 | m (two broad humps) | 12.8 | 1.01 | 1 |
| 13 | 1.06 | 0.89–1.27 | m (line forest, repeat spacings 3.3 / 6.3 Hz) | – | 5.26 | 5 |
| – | 0.00 | −0.25–0.20 | s (TMS reference, ¹³C satellites ±59 Hz) | – | 2.44 | – |

Notes / caveats
- The aromatic region reads 4.68 instead of 5.00 and TMS is weak: with D1 = 2 s and a 90° pulse the long‑T₁ aryl and TMS protons are partially saturated. All aliphatic integrals are mutually consistent to ±3 %.
- Minor impurities excluded from the table: 7.44–7.56 (0.22 H), 0.80–0.89 (0.08 H), plus trace signals at 7.00, 5.83, 4.38, 3.88 (<0.02 H each).
- δ values are intensity‑weighted centroids of each integrated region.

```json
{"peaks": [
 {"shift": 7.34, "range": [7.16, 7.43], "mult": "m", "J": [7.5], "integral": 4.68},
 {"shift": 3.73, "range": [3.65, 3.80], "mult": "m", "J": [11.8, 5.1], "integral": 2.04},
 {"shift": 3.20, "range": [3.14, 3.27], "mult": "m", "J": [], "integral": 1.15},
 {"shift": 3.11, "range": [3.03, 3.14], "mult": "br m", "J": [], "integral": 1.10},
 {"shift": 2.79, "range": [2.73, 2.86], "mult": "m", "J": [7.8, 7.5], "integral": 1.01},
 {"shift": 2.63, "range": [2.51, 2.72], "mult": "m", "J": [], "integral": 3.08},
 {"shift": 2.48, "range": [2.41, 2.51], "mult": "m", "J": [4.8], "integral": 0.96},
 {"shift": 2.16, "range": [2.09, 2.23], "mult": "m", "J": [], "integral": 1.98},
 {"shift": 2.00, "range": [1.93, 2.09], "mult": "m", "J": [], "integral": 3.03},
 {"shift": 1.78, "range": [1.72, 1.82], "mult": "m", "J": [13.0], "integral": 1.02},
 {"shift": 1.62, "range": [1.54, 1.69], "mult": "m", "J": [12.3], "integral": 3.06},
 {"shift": 1.34, "range": [1.29, 1.40], "mult": "m", "J": [12.8], "integral": 1.01},
 {"shift": 1.06, "range": [0.89, 1.27], "mult": "m", "J": [], "integral": 5.26},
 {"shift": 0.00, "range": [-0.25, 0.20], "mult": "s", "J": [], "integral": 2.44}
]}
```