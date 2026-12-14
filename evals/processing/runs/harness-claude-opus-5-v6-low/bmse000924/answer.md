**Processing**: FT with Advised Processing, autophase (ph0 1.1, ph1 2.1), auto Whittaker baseline, referenced on TMS at 0.000 ppm (solvent residual DMSO at 2.50 confirms, 500 MHz, DMSO-d6). Plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-185338/spectrum.png`

Peak table (integrals as Mnova-relative values; no structure given so I can't scale to an H count). The 2.51 m is residual DMSO-d6, not compound.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral |
|---|---|---|---|---|
| 9.08 | 9.11–9.05 | t | 1.5 | 1.73 |
| 7.75 | 7.77–7.73 | d | 2.1 | 0.97 |
| 7.68 | 7.72–7.64 | m (overlapped) | ~1.7, 11.8 | 3.28 |
| 7.60 | 7.62–7.57 | d | 1.7 | 0.97 |
| 7.55 | 7.57–7.52 | dd | 8.4, 2.1 | 1.55 |
| 7.43 | 7.47–7.40 | m | – | 5.09 |
| 5.21 | 5.25–5.18 | dd | 7.8, 3.6 | 1.81 |
| 4.54 | 4.62–4.47 | m | – | 2.42 |
| 4.46 | 4.47–4.43 | s | – | 2.82 |
| (2.51) | 2.52–2.50 | m | – | solvent (DMSO-d6) |

Note: the 7.72–7.64 and 7.47–7.40 regions are crowded; the "dt 1.7, 11.8" label is Mnova fitting overlapping aromatic lines and should not be read as a real 11.8 Hz aromatic coupling.

```json
{"peaks": [{"shift": 9.075, "range": [9.05, 9.11], "mult": "t", "J": [1.5], "integral": 1.73}, {"shift": 7.751, "range": [7.73, 7.77], "mult": "d", "J": [2.1], "integral": 0.97}, {"shift": 7.676, "range": [7.64, 7.72], "mult": "m", "J": [], "integral": 3.28}, {"shift": 7.604, "range": [7.57, 7.62], "mult": "d", "J": [1.7], "integral": 0.97}, {"shift": 7.547, "range": [7.52, 7.57], "mult": "dd", "J": [8.4, 2.1], "integral": 1.55}, {"shift": 7.430, "range": [7.40, 7.47], "mult": "m", "J": [], "integral": 5.09}, {"shift": 5.211, "range": [5.18, 5.25], "mult": "dd", "J": [7.8, 3.6], "integral": 1.81}, {"shift": 4.541, "range": [4.47, 4.62], "mult": "m", "J": [], "integral": 2.42}, {"shift": 4.456, "range": [4.43, 4.47], "mult": "s", "J": [], "integral": 2.82}]}
```