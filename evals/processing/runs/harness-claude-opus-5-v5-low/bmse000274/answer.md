**Spectrum** (processed; plot at `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-183218/spectrum.png`)

Processing: Advised Processing (FT, apodization), autophase (ph0 −0.7, ph1 +0.3), full-auto Whittaker baseline, referenced to the sharp DSS/TSP singlet at 0.000 ppm (preferred over HDO, which drifts with temperature; HDO lands at 4.82, consistent with D2O). 400 MHz, D2O.

Integrals are relative (no structure given); the raw ratios 0.85 : 1.66 : 1.68 : 1.68 : 2.52 : 2.51 round cleanly to 1 : 2 : 2 : 2 : 3 : 3 (13 H total), which is what I report.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 8.07 | 8.09–8.04 | s | – | 1 |
| 5.46 | 5.48–5.44 | s (br) | – | 2 |
| 3.89 | 3.93–3.85 | t | 5.8 | 2 |
| 3.19 | 3.23–3.16 | t | 5.8 | 2 |
| 2.58 | 2.60–2.55 | s | – | 3 |
| 2.49 | 2.51–2.47 | s | – | 3 |

Notes: the two triplets are a mutually coupled –CH2CH2– (reciprocal J = 5.8 Hz). The 4.82 line is HDO and the 0.00 line is the DSS/TSP reference; both are excluded. The 5.46 singlet is broad and may be exchangeable (NH/OH) — its integral is the least reliable.

```json
{"peaks": [{"shift": 8.07, "range": [8.04, 8.09], "mult": "s", "J": [], "integral": 1.0}, {"shift": 5.46, "range": [5.44, 5.48], "mult": "s", "J": [], "integral": 2.0}, {"shift": 3.89, "range": [3.85, 3.93], "mult": "t", "J": [5.8], "integral": 2.0}, {"shift": 3.19, "range": [3.16, 3.23], "mult": "t", "J": [5.8], "integral": 2.0}, {"shift": 2.58, "range": [2.55, 2.60], "mult": "s", "J": [], "integral": 3.0}, {"shift": 2.49, "range": [2.47, 2.51], "mult": "s", "J": [], "integral": 3.0}]}
```