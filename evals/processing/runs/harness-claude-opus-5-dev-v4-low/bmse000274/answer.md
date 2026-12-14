Processed in MestReNova: Advised Processing (FT + window + autophase ph0 −0.7/ph1 0.3), full-auto Whittaker baseline, referenced to the DSS/TSP singlet at 0.000 ppm (the header solvent D2O is confirmed by the HDO line at 4.82, which is itself unreliable as a reference).

Spectrum plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-170111/spectrum.png`
Processed document: `.../processed.mnova`

Relative integrals come out near 1 : 2 : 2 : 2 : 3 : 3, so I have scaled to that ratio (13 H total). No structure was given, so the scaling is from the ratios only.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 8.07 | 8.09–8.04 | s | – | 1 |
| 5.46 | 5.48–5.44 | s | – | 2 |
| 3.89 | 3.93–3.85 | t | 5.8 | 2 |
| 3.19 | 3.23–3.16 | t | 5.8 | 2 |
| 2.58 | 2.60–2.55 | s | – | 3 |
| 2.49 | 2.51–2.47 | s | – | 3 |

Notes: the 3.89/3.19 pair is a mutually coupled –CH2CH2– (J 5.8 Hz reciprocal, so consistent). The two 3H singlets at 2.58 and 2.49 are likely two inequivalent N–CH3 or S–CH3 groups. The 4.82 line is HDO and the 0.00 singlet is the internal standard; both are excluded from the compound table.

```json
{"peaks": [{"shift": 8.07, "range": [8.04, 8.09], "mult": "s", "J": [], "integral": 1.0}, {"shift": 5.46, "range": [5.44, 5.48], "mult": "s", "J": [], "integral": 2.0}, {"shift": 3.89, "range": [3.85, 3.93], "mult": "t", "J": [5.8], "integral": 2.0}, {"shift": 3.19, "range": [3.16, 3.23], "mult": "t", "J": [5.8], "integral": 2.0}, {"shift": 2.58, "range": [2.55, 2.60], "mult": "s", "J": [], "integral": 3.0}, {"shift": 2.49, "range": [2.47, 2.51], "mult": "s", "J": [], "integral": 3.0}]}
```