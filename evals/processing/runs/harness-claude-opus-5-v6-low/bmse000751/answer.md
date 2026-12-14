**Spectrum** (processed in MestReNova: Advised Processing → autophase ph0 −1.3/ph1 0.9 → Whittaker auto baseline → referenced on CDCl₃ 7.26, confirmed by its ¹³C satellites, J ≈ 209 Hz):
`/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-185233/spectrum.png`

Notes on the checks: the sharp singlet at −0.019 ppm is TMS/grease, but the satellite-confirmed solvent line says the axis is already correct, so I left the reference on CDCl₃ and excluded that line from the compound list.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 7.63 | 7.66–7.60 | d | 2.3 | 1 |
| 7.01 | 7.05–6.99 | d | 2.3 | 1 |
| 6.15 | 6.19–6.11 | s (br) | – | 1 |
| 4.19 | 4.23–4.16 | s | – | 3 |
| 4.05 | 4.09–4.03 | s | – | 3 |
| 2.40 | 2.44–2.37 | s | – | 3 |

The two 2.3 Hz doublets are a meta-coupled aromatic pair; the 4.19/4.05 singlets are two O/N-methyls, 2.40 an aryl- or acetyl-methyl, and 6.15 a broad exchangeable/olefinic one. Integrals are rounded to whole H from raw 1.02:1.10:1.00:3.46:3.71:4.47 (the 2.40 line is somewhat over-integrated; without a structure I cannot rule out a minor overlapping impurity there). −0.02 ppm (TMS/grease) omitted.

```json
{"peaks": [{"shift": 7.63, "range": [7.60, 7.66], "mult": "d", "J": [2.3], "integral": 1.0}, {"shift": 7.01, "range": [6.99, 7.05], "mult": "d", "J": [2.3], "integral": 1.0}, {"shift": 6.15, "range": [6.11, 6.19], "mult": "s", "J": [], "integral": 1.0}, {"shift": 4.19, "range": [4.16, 4.23], "mult": "s", "J": [], "integral": 3.0}, {"shift": 4.05, "range": [4.03, 4.09], "mult": "s", "J": [], "integral": 3.0}, {"shift": 2.40, "range": [2.37, 2.44], "mult": "s", "J": [], "integral": 3.0}]}
```