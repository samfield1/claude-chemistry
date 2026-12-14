**Spectrum** (500 MHz, CD₃OD): ![processed](/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-185258/spectrum.png)

Processing: Advised Processing → autophase (ph0 −5.0, ph1 +2.3) → auto Whittaker baseline → referenced on the CD₃OD residual (3.304→3.310). Checks were clean; one call, no touch-up needed.

The pattern is a monosubstituted aryl ether (2H/2H/1H) plus a hexopyranose ring — consistent with a phenyl glycoside; the anomeric H sits under the 4.90 CD₃OD/HDO envelope and is not integrable.

| δ (ppm) | range | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 7.28 | 7.33–7.24 | t (overlapped, "m") | ~7.9 | 2.0 |
| 7.09 | 7.15–7.07 | d | 8.1 | 2.0 |
| 7.00 | 7.05–6.97 | t | 7.4 | 1.0 |
| 3.89 | 3.97–3.84 | dd | 12.1, 2.2 | 1.2 |
| 3.70 | 3.77–3.66 | dd | 12.1, 5.3 | 1.2 |
| 3.44 | 3.54–3.35 | m | – | 4.4 |

Excluded as non-compound: 4.90 (HDO/CD₃OD), 3.31 (CD₃OD residual quintet), 2.16 (trace impurity, 0.25 rel).

Integrals are normalized to the 7.09 doublet = 2H; the ring-proton block (3.44) is slightly high because of baseline overlap with the solvent line.

```json
{"peaks": [{"shift": 7.28, "range": [7.33, 7.24], "mult": "t", "J": [7.9], "integral": 2.0}, {"shift": 7.09, "range": [7.15, 7.07], "mult": "d", "J": [8.1], "integral": 2.0}, {"shift": 7.00, "range": [7.05, 6.97], "mult": "t", "J": [7.4], "integral": 1.0}, {"shift": 3.89, "range": [3.97, 3.84], "mult": "dd", "J": [12.1, 2.2], "integral": 1.2}, {"shift": 3.70, "range": [3.77, 3.66], "mult": "dd", "J": [12.1, 5.3], "integral": 1.2}, {"shift": 3.44, "range": [3.54, 3.35], "mult": "m", "J": [], "integral": 4.4}]}
```