**Spectrum** (400 MHz, D2O; referenced to DSS at 0.000): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-184718/spectrum.png`

Processing: Mnova Advised Processing (FT, window, zero-fill), automatic phase (ph0 −0.7, ph1 0.3), full-auto Whittaker baseline, referenced to the internal DSS/TSP singlet at 0.000 ppm (HDO seen at 4.82 confirms D2O). Then GSD peak picking and automatic multiplet analysis.

Integrals normalize cleanly to a 1:2:2:2:3:3 pattern (13 H total), so I rounded to whole protons.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 8.07 | 8.09–8.04 | s (br) | – | 1 |
| 5.46 | 5.48–5.44 | s (br) | – | 2 |
| 3.89 | 3.93–3.85 | t | 5.8 | 2 |
| 3.19 | 3.23–3.16 | t | 5.8 | 2 |
| 2.58 | 2.60–2.55 | s | – | 3 |
| 2.49 | 2.51–2.47 | s | – | 3 |

4.82 ppm is HDO (solvent) and 0.00 ppm is the DSS/TSP reference; both excluded. The two mutually coupled triplets (J = 5.8 Hz) are an X–CH2CH2–Y unit; the two 3H singlets are two inequivalent N–CH3 groups; 8.07 and 5.46 are broad/exchange-sensitive singlets (NH/CH-type), so their integrals are the least reliable.

```json
{"peaks": [{"shift": 8.07, "range": [8.04, 8.09], "mult": "s", "J": [], "integral": 1.0}, {"shift": 5.46, "range": [5.44, 5.48], "mult": "s", "J": [], "integral": 2.0}, {"shift": 3.89, "range": [3.85, 3.93], "mult": "t", "J": [5.8], "integral": 2.0}, {"shift": 3.19, "range": [3.16, 3.23], "mult": "t", "J": [5.8], "integral": 2.0}, {"shift": 2.58, "range": [2.55, 2.60], "mult": "s", "J": [], "integral": 3.0}, {"shift": 2.49, "range": [2.47, 2.51], "mult": "s", "J": [], "integral": 3.0}]}
```