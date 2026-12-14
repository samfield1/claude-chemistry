**Spectrum** (500 MHz, CD₃OD): plot at `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-183926/spectrum.png`

Processing: Advised Processing (FT + window), autophase (ph0 −5.0, ph1 +2.3), full-auto Whittaker baseline, referenced on the CD₃OD residual (3.304 → 3.310 ppm). The 4.90 multiplet is the HDO/CD₃OD-OH solvent line, and 3.31/2.16 are the residual solvent methyl and an acetone-like impurity — both out of the compound list.

| δ (ppm) | range | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 7.28 | 7.33–7.24 | m (≈t, 7.8) | – | 2 |
| 7.09 | 7.15–7.07 | d | 8.1 | 2 |
| 7.00 | 7.05–6.97 | t | 7.4 | 1 |
| 3.89 | 3.97–3.84 | dd | 12.1, 2.2 | 1 |
| 3.70 | 3.77–3.66 | dd | 12.1, 5.3 | 1 |
| 3.44 | 3.54–3.35 | m | – | 4 |

Notes: the aromatic pattern (2H t / 2H d / 1H t) is a mono-substituted O-phenyl ring; the 3.89/3.70 pair is a diastereotopic CH₂OH (²J = 12.1 Hz). Any anomeric/CH–O proton near 4.9 ppm is buried under the solvent water/OH peak and is not integrable here.

```json
{"peaks": [{"shift": 7.28, "range": [7.33, 7.24], "mult": "m", "J": [], "integral": 2.0}, {"shift": 7.09, "range": [7.15, 7.07], "mult": "d", "J": [8.1], "integral": 2.0}, {"shift": 7.00, "range": [7.05, 6.97], "mult": "t", "J": [7.4], "integral": 1.0}, {"shift": 3.89, "range": [3.97, 3.84], "mult": "dd", "J": [12.1, 2.2], "integral": 1.0}, {"shift": 3.70, "range": [3.77, 3.66], "mult": "dd", "J": [12.1, 5.3], "integral": 1.0}, {"shift": 3.44, "range": [3.54, 3.35], "mult": "m", "J": [], "integral": 4.0}]}
```