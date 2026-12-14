## Processing

**Acquisition (from `acqus`):** 500 MHz (SFO1 = 499.8423 MHz), 1H, D₂O, pulse program `zgpr` (water presaturation), TD = 32768 (16384 complex), SW = 7002.8 Hz (14.01 ppm), NS = 4, AQ = 2.34 s, carrier O1 at 4.701 ppm (on the water line).

**Pipeline**
1. **Digital-filter group delay removed** (DECIM 24 / DSPFVS 12 → 72-point delay; the FID max was indeed at point 72). Without this the baseline is hopeless.
2. **Apodisation** 0.3 Hz exponential (resolution is the limiting factor here, not S/N — S/N ≈ 1200:1), **zero-fill to 64 k**, **FT**.
3. **Phase:** zero-order only. Determined from the complex integral of two well-isolated lines at opposite ends of the spectrum (the 0.06 ppm singlet → −29.9°, the 2.11 ppm line → −31.6°): **p0 = +30.5°, p1 = 0°**. (A blind ACME autophase wanted p1 ≈ 40° — wrong; the per-peak dispersive test is unambiguous.)
4. **Baseline:** asymmetric-least-squares (airPLS) correction of a strong broad roll. Residual baseline in signal-free windows is ~0.1 % of the tallest peak.
5. **Referencing:** there is a sharp 1.5 Hz singlet at 0.059 ppm (on the "water = 4.701" scale) — the internal **DSS/TSP standard**, so the axis was shifted to put it at **0.000 ppm** (water then sits at 4.64 ppm, inside the presaturation hole).
6. **Fine-structure check:** reprocessed separately with Lorentz→Gauss resolution enhancement to test whether the tall narrow lines hide splittings — they don't (see below).

## Spectrum

```
FULL (ppm)                                                 ← nothing outside 0–2.7 ppm
                                                                              |
                                                                              |            |
                                                                              |        |  ||
                                                                              |        |  ||
                                                                             ||        |  ||
                                                                             ||        |  ||
                                                                             ||       ||  ||
                                                                        ||   ||  |  ||||||||
                        |                                               ||   || || |||||||||       ||
--------------------------------------------------------------------------------------------------------
.6       8.6       7.6        6.6       5.6        4.6       3.6       2.6        1.6       0.6

ALIPHATIC 0.72–2.72 ppm
                                |
                                |                                                                |
                                |                                             |                  |
                                |                                             |                  |
                                |                                             |                  ||
                               ||                                             |                  ||
                             | ||                                             |                  ||
                             | ||                                             |                  |||
                             | ||                                             |                 ||||
                             | ||                                            ||                 ||||
      |                      | ||                                          ||||       |         ||||
     |||                     | ||               | |           ||     |||  ||||||  |||||||       ||||
     |||                    ||||||            ||||||       |||||||||||||||||||||||||||||||     |||||
--------------------------------------------------------------------------------------------------------
2.7       2.5        2.3       2.1        1.9       1.7        1.5       1.3        1.1       0.9
```

Plots written to `final_spectrum.png` (full + aliphatic with shaded integration regions + multiplet insets), plus `spectrum.png`, `zooms.png`.

**What's in it:** the spectrum is *entirely aliphatic* — no signal at all between 2.7 and 11 ppm (nothing on O/N/S-bearing carbons, no olefinic/aromatic H). The one feature at 7.31 ppm is a 1-point dispersive **spike artifact** (≈0.25 Hz wide, vs. 1.5 Hz real linewidth) and is excluded. The sample is clearly **not a single clean compound**: there are at least three overlapping CH₃ triplets at 0.83–0.87, sharp 2.8 Hz singlets at 1.226/2.108/2.157 sitting on top of dense multiplet envelopes, and genuinely broad (~20 Hz) components at 1.07 and 1.37 ppm. So several regions can only honestly be called "m".

## Peak table

Integrals are relative, normalised to the clean 1:2:1 triplet at 2.600 ppm = 2.00 (i.e. one CH₂).

| # | δ (ppm) | range (ppm) | mult. | J (Hz) | integral |
|---|---------|-------------|-------|--------|----------|
| 1 | 2.600 | 2.520–2.690 | t (1:2:1) | 6.7 | 2.00 |
| 2 | 2.233 | 2.230–2.300 | m (weak, br) | – | 0.14 |
| 3 | 2.157 | 2.136–2.230 | s (sharp, on broad m) | – | 2.81 |
| 4 | 2.108 | 2.030–2.136 | s (sharp, on broad m) | – | 5.55 |
| 5 | 1.994 | 1.900–2.030 | m | ~7 | 0.35 |
| 6 | 1.78 | 1.680–1.875 | m = two overlapping quintets (1.798, 1.765) | 6.7 | 1.89 |
| 7 | 1.55 | 1.470–1.655 | m (≥6 lines) | ~6.8 | 2.92 |
| 8 | 1.226 | 1.160–1.470 | s (1.226) + broad m | – | 16.57 |
| 9 | 1.071 | 0.990–1.160 | br m (FWHM ≈ 20 Hz) | – | 6.56 |
| 10 | 0.858 | 0.780–0.990 | t, overlapping (≥2 CH₃ triplets: 0.872/0.858/0.845 and 0.859/0.846/0.833) | 6.7, 6.5 | 12.85 |
| 11 | 0.000 | −0.030–0.030 | s | – | 0.16 (DSS reference) |

Notes: ① rows 3/4 and 8 are verified single lines (no splitting survives resolution enhancement), but each sits on an unresolved envelope, so the region integral exceeds the singlet itself (Lorentzian fits give ≈2.9 H for 2.108, ≈1.5 H for 2.157, ≈2.2 H for 1.226 on this scale). ② The 2.600 t (J = 6.7) + 1.78 quintets (J = 6.7) pair is a clean `(C=O)–CH₂–CH₂–CH₂–` fragment. ③ Total aliphatic integral = 51.6 on this scale, i.e. ~52 protons — consistent with a multi-component sample rather than one small molecule.

```json
{"peaks": [
  {"shift": 2.600, "range": [2.520, 2.690], "mult": "t", "J": [6.7], "integral": 2.00},
  {"shift": 2.233, "range": [2.230, 2.300], "mult": "m", "J": [], "integral": 0.14},
  {"shift": 2.157, "range": [2.136, 2.230], "mult": "s", "J": [], "integral": 2.81},
  {"shift": 2.108, "range": [2.030, 2.136], "mult": "s", "J": [], "integral": 5.55},
  {"shift": 1.994, "range": [1.900, 2.030], "mult": "m", "J": [], "integral": 0.35},
  {"shift": 1.780, "range": [1.680, 1.875], "mult": "m", "J": [6.7], "integral": 1.89},
  {"shift": 1.550, "range": [1.470, 1.655], "mult": "m", "J": [6.8], "integral": 2.92},
  {"shift": 1.226, "range": [1.160, 1.470], "mult": "s+m", "J": [], "integral": 16.57},
  {"shift": 1.071, "range": [0.990, 1.160], "mult": "br m", "J": [], "integral": 6.56},
  {"shift": 0.858, "range": [0.780, 0.990], "mult": "t", "J": [6.7, 6.5], "integral": 12.85},
  {"shift": 0.000, "range": [-0.030, 0.030], "mult": "s", "J": [], "integral": 0.16}
]}
```