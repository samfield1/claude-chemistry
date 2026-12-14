## Processing

| step | what I did |
|---|---|
| read | Bruker `fid`/`acqus`: TD 32768 (16 384 complex), SW 8012.82 Hz (16.03 ppm), SFO1 499.842349 MHz, `zgcppr`, CDCl₃, 298 K |
| digital filter | `GRPDLY = 67.98` → group-delay removed (16 315 complex points) |
| window / ZF / FT | EM, LB = 0.3 Hz → zero-fill to 64 k → complex FT → reverse |
| phase | 2-point phasing on TMS (0 ppm) + CHCl₃, then refined by minimising negative lobes → **p0 = −115.1°, p1 = −153.7°** (residual negative power 2.2 × 10⁻⁴) |
| baseline | 5th-order polynomial fit to signal-free points (signal masked at 5σ) |
| reference | TMS → 0.000 ppm (CHCl₃ then falls at 7.267 ppm ✓) |

Quality: TMS FWHM **0.61 Hz**, digital resolution 0.12 Hz/pt, S/N ≈ 4200. Nothing real outside −0.2 → 8.0 ppm (the humps at 12.7 and −3.35 ppm are the digital-filter roll-off at the sweep edges).

**Spectrum:** written to `spectrum.png` — full trace (8.3 → −0.6 ppm) plus six expansions (7.74; 5.8–6.6; 4.8–5.6; 2.8–3.8; 1.45–2.45; 0.7–1.45), integrated regions shaded in red with the relative integral printed under each.

```
        7.74                                                    1.03
         |                                                       |
         |        6.10  5.42  4.92      3.52 3.02  2.13 1.85 1.58|1.40
   ______|__^_____^v____^_____^__________^___^^____^^___^^___^^__^^____  TMS
  8      7      6      5      4      3      2      1      0  ppm
```

## Peak table

Integrals are **relative**, normalised to the clean dd at 4.923 ppm = 1.00. (The integrals do *not* reduce to a self-consistent integer set at any scaling — this sample is a complex, multi-component mixture, so a per-proton normalisation isn't defensible.) Where a multiplet is too crowded to analyse I give `m`; a bracketed J means a repeating spacing is visible inside the envelope but the pattern is not cleanly first-order.

| # | δ (ppm) | range (ppm) | mult | J (Hz) | integral |
|---|---|---|---|---|---|
| 1 | 7.736 | 7.649–7.802 | m | – | 1.30 |
| 2 | 7.267 | 7.188–7.323 | s | – | 0.57 *(CHCl₃ solvent)* |
| 3 | 6.494 | 6.484–6.519 | d | 2.6 | 0.13 |
| 4 | 6.301 | 6.281–6.323 | d | 2.3 | 0.13 |
| 5 | 6.103 | 6.020–6.167 | m | (≈3.1) | 1.12 |
| 6 | 5.861 | 5.850–5.870 | d | 1.0 | 0.07 |
| 7 | 5.422 | 5.377–5.574 | m | – | 1.95 |
| 8 | 5.280 | 5.248–5.377 | m | – | 0.21 |
| 9 | 5.010 | 4.975–5.036 | m | – | 0.16 |
| 10 | 4.923 | 4.851–4.975 | dd | 6.4, 2.1 | 1.00 |
| 11 | 3.658 | 3.641–3.705 | m | – | 0.14 |
| 12 | 3.521 | 3.457–3.641 | m | (≈9.0) | 1.39 |
| 13 | 3.136 | 3.092–3.225 | m | (≈7.4) | 1.23 |
| 14 | 3.020 | 2.863–3.092 | m | (≈6.7) | 2.65 |
| 15 | 2.126 | 2.032–2.381 | br s (+ m) | 1.1 (long-range) | 5.35 |
| 16 | 1.853 | 1.793–2.032 | br s (+ m) | 1.1 (long-range) | 3.97 |
| 17 | 1.578 | 1.492–1.793 | m | (7.3, 5.6) | 6.38 |
| 18 | 1.390 | 1.312–1.492 | d | 6.6 | 4.50 |
| 19 | 1.253 | 1.140–1.312 | m | – | 0.47 |
| 20 | 1.026 | 0.979–1.140 | s (+ m) | – | 4.08 |
| 21 | 0.965 | 0.934–0.979 | s | – | 0.48 |
| 22 | 0.890 | 0.854–0.934 | dd | 6.6, 1.5 | 0.73 |
| 23 | 0.822 | 0.778–0.854 | m | – | 0.14 |
| 24 | 0.743 | 0.708–0.778 | m | – | 0.05 |
| 25 | 0.000 | −0.025–0.123 | s | – | 1.13 *(TMS reference)* |

Notes
- Lines are 0.6 Hz wide, so the 1.1–2.6 Hz splittings listed are genuine, not artefacts (TMS and CHCl₃ are clean single lines).
- The dd at 0.890 (4 lines of equal height, 1.47 / 5.14 / 1.47 Hz) is most likely **two overlapping CH₃ doublets** (J = 6.6 Hz) offset by 1.5 Hz rather than a true dd.
- 66 % of the total intensity lies in 0.71–2.43 ppm as one unresolved envelope; the sub-regions there were cut at the deepest valleys of the 2 Hz-smoothed trace, so those boundaries (and hence those integrals) are the least reliable numbers in the table.
- Entries 6.494, 6.301, 5.861, 5.280, 5.010, 3.658 all integrate to a near-constant 0.13–0.21 — consistent with a single minor component at ~10–13 mol % of the major one.

```json
{"peaks": [
  {"shift": 7.736, "range": [7.649, 7.802], "mult": "m", "J": [], "integral": 1.30},
  {"shift": 7.267, "range": [7.188, 7.323], "mult": "s", "J": [], "integral": 0.57},
  {"shift": 6.494, "range": [6.484, 6.519], "mult": "d", "J": [2.6], "integral": 0.13},
  {"shift": 6.301, "range": [6.281, 6.323], "mult": "d", "J": [2.3], "integral": 0.13},
  {"shift": 6.103, "range": [6.020, 6.167], "mult": "m", "J": [], "integral": 1.12},
  {"shift": 5.861, "range": [5.850, 5.870], "mult": "d", "J": [1.0], "integral": 0.07},
  {"shift": 5.422, "range": [5.377, 5.574], "mult": "m", "J": [], "integral": 1.95},
  {"shift": 5.280, "range": [5.248, 5.377], "mult": "m", "J": [], "integral": 0.21},
  {"shift": 5.010, "range": [4.975, 5.036], "mult": "m", "J": [], "integral": 0.16},
  {"shift": 4.923, "range": [4.851, 4.975], "mult": "dd", "J": [6.4, 2.1], "integral": 1.00},
  {"shift": 3.658, "range": [3.641, 3.705], "mult": "m", "J": [], "integral": 0.14},
  {"shift": 3.521, "range": [3.457, 3.641], "mult": "m", "J": [], "integral": 1.39},
  {"shift": 3.136, "range": [3.092, 3.225], "mult": "m", "J": [], "integral": 1.23},
  {"shift": 3.020, "range": [2.863, 3.092], "mult": "m", "J": [], "integral": 2.65},
  {"shift": 2.126, "range": [2.032, 2.381], "mult": "br s", "J": [1.1], "integral": 5.35},
  {"shift": 1.853, "range": [1.793, 2.032], "mult": "br s", "J": [1.1], "integral": 3.97},
  {"shift": 1.578, "range": [1.492, 1.793], "mult": "m", "J": [], "integral": 6.38},
  {"shift": 1.390, "range": [1.312, 1.492], "mult": "d", "J": [6.6], "integral": 4.50},
  {"shift": 1.253, "range": [1.140, 1.312], "mult": "m", "J": [], "integral": 0.47},
  {"shift": 1.026, "range": [0.979, 1.140], "mult": "s", "J": [], "integral": 4.08},
  {"shift": 0.965, "range": [0.934, 0.979], "mult": "s", "J": [], "integral": 0.48},
  {"shift": 0.890, "range": [0.854, 0.934], "mult": "dd", "J": [6.6, 1.5], "integral": 0.73},
  {"shift": 0.822, "range": [0.778, 0.854], "mult": "m", "J": [], "integral": 0.14},
  {"shift": 0.743, "range": [0.708, 0.778], "mult": "m", "J": [], "integral": 0.05},
  {"shift": 0.000, "range": [-0.025, 0.123], "mult": "s", "J": [], "integral": 1.13}
]}
```