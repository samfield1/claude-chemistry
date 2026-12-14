## Processing

One pass in MestReNova: Advised Processing (FT, window, zero-fill), automatic phase (ph0 −1.6°, ph1 +0.1°), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis. 500 MHz.

Referencing: I kept the original axis, which puts the sharp singlet at exactly 0.000 ppm (TMS). I tested the alternative (header says D2O, but no HDO line at 4.79 is present, so I tried methanol-d4 referencing on the 3.33 singlet) — that moved everything −0.23 ppm and put TMS at −0.227, so it is wrong. The 3.33 ppm singlet (~0.5H) is residual CH3OH/CD3OD in the sample, not the lock solvent, and I have excluded it from the compound table. Solvent assignment remains uncertain; referencing does not.

![spectrum](/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-170805/spectrum.png)

## Peak table

No structure was supplied, so integrals are relative; I scaled them so each aromatic multiplet = 2.00 H (an AA'BB' para-substituted ring at 7.28/7.08 is the natural internal standard). Multiplicities relabelled where the J list makes the Mnova tag unreasonable; the 1.26 and 1.04 "singlets" are unresolved overlapped envelopes, not true singlets.

| δ (ppm) | range | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 7.28 | 7.32–7.24 | m (AA'BB') | — | 1.94 |
| 7.08 | 7.11–7.03 | m (AA'BB') | — | 2.06 |
| 3.55 | 3.60–3.50 | m | ~12.4, 6.1, 2.1 | 2.04 |
| 2.69 | 2.75–2.63 | m | — | 3.21 |
| 2.23 | 2.27–2.18 | dd | 13.3, 8.5 | 1.06 |
| 2.11 | 2.15–2.08 | dd | 11.9, 7.3 | 1.07 |
| 2.04 | 2.08–2.00 | dd | 11.9, 7.4 | 1.14 |
| 1.94 | 1.99–1.88 | m | ~13.9, 6.9 | 1.13 |
| 1.54 | 1.60–1.46 | m | — | 2.13 |
| 1.26 | 1.29–1.19 | m (overlapped) | — | 10.3 |
| 1.04 | 1.08–0.97 | m (overlapped d's) | ~6.3 | 6.6 |
| 0.77 | 0.81–0.72 | d | 6.5 | 3.3 |

Not compound peaks: 3.33 (s, methanol), 0.00 (TMS). The integral pattern (10.3 H and 6.6 H envelopes) is not a clean whole-number set, so this sample is likely a mixture or contains an impurity overlapping 1.0–1.3 ppm.

```json
{"peaks": [
 {"shift": 7.28, "range": [7.32, 7.24], "mult": "m", "J": [], "integral": 1.94},
 {"shift": 7.08, "range": [7.11, 7.03], "mult": "m", "J": [], "integral": 2.06},
 {"shift": 3.55, "range": [3.60, 3.50], "mult": "m", "J": [12.4, 6.1, 2.1], "integral": 2.04},
 {"shift": 2.69, "range": [2.75, 2.63], "mult": "m", "J": [], "integral": 3.21},
 {"shift": 2.23, "range": [2.27, 2.18], "mult": "dd", "J": [13.3, 8.5], "integral": 1.06},
 {"shift": 2.11, "range": [2.15, 2.08], "mult": "dd", "J": [11.9, 7.3], "integral": 1.07},
 {"shift": 2.04, "range": [2.08, 2.00], "mult": "dd", "J": [11.9, 7.4], "integral": 1.14},
 {"shift": 1.94, "range": [1.99, 1.88], "mult": "m", "J": [13.9, 6.9], "integral": 1.13},
 {"shift": 1.54, "range": [1.60, 1.46], "mult": "m", "J": [], "integral": 2.13},
 {"shift": 1.26, "range": [1.29, 1.19], "mult": "m", "J": [], "integral": 10.3},
 {"shift": 1.04, "range": [1.08, 0.97], "mult": "m", "J": [6.3], "integral": 6.6},
 {"shift": 0.77, "range": [0.81, 0.72], "mult": "d", "J": [6.5], "integral": 3.3}
]}
```