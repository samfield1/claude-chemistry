Processed in MestReNova (Advised Processing → auto phase ph0 0.5/ph1 6.3 → full-auto Whittaker baseline → GSD peak picking + automatic multiplets). Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-183502/spectrum.png` (500 MHz, CDCl3).

Referencing note (my decision, stated openly): the tool offered two anchors. I kept the **solvent reference (CHCl3 = 7.26)**. The sharp line at 0.095 is then silicone grease (0.07) plus a 0.025 ppm residual, which is within normal; forcing it to TMS = 0.00 would push the whole axis 0.095 ppm upfield and put the residual CHCl3 line at 7.16, which is not credible. So the table below is the first (solvent-referenced) one.

Two further caveats: the peak pattern (8.63 d 4.5, 8.01 d 9.2, 7.59, 5.65 d, 5.1 m, 3.94 s) is that of a cinchona-type alkaloid, and several minor signals (0.95 t, 1.21 m, 1.76) are solvent/grease/impurity, not compound. Integrals are Mnova's relative normalisation; I have rounded only where the structure is unambiguous, which it is not here, so they stay as measured.

| δ (ppm) | range | mult | J (Hz) | integral |
|---|---|---|---|---|
| 8.63 | 8.66–8.56 | d | 4.5 | 0.86 |
| 8.01 | 8.05–7.94 | d | 9.2 | 0.84 |
| 7.59 | 7.62–7.52 | d | 4.5 | 1.13 |
| 7.37 | 7.40–7.29 | m | – | 0.94 |
| 7.26 | 7.29–7.19 | s | – | 1.40 (contains residual CHCl3) |
| 6.13 | 6.19–6.03 | ddd (vinyl CH) | ~17, 10, 7 | 0.90 |
| 5.65 | 5.71–5.57 | d | 4.3 | 1.51 |
| 5.13 | 5.19–5.05 | m (=CH2) | – | 1.94 |
| 4.78 | 4.85–4.71 | br s (OH) | – | 1.10 |
| 3.94 | 4.01–3.87 | s (OMe) | – | 3.95 |
| 3.41 | 3.48–3.34 | ddd | 13.7, 7.8, 2.3 | 1.37 |
| 3.12 | 3.18–3.04 | tt | 10.8, 5.4 | 1.62 |
| 2.89 | 3.04–2.70 | m | – | 5.29 |
| 2.31 | 2.37–2.22 | q | 8.4 | 1.15 |
| 2.13 | 2.20–2.07 | m | – | 1.39 |
| 1.84 | 1.90–1.78 | m | – | 1.22 (merged with 1.76 fragment) |
| 1.56 | 1.71–1.43 | m | – | 3.67 |
| 1.21 | 1.27–1.13 | m | – | 1.51 (impurity) |
| 0.95 | 1.01–0.90 | t | 7.2 | 0.47 (impurity) |
| 0.10 | 0.13–0.06 | s | – | – (silicone grease) |

```json
{"peaks": [{"shift": 8.631, "range": [8.56, 8.66], "mult": "d", "J": [4.5], "integral": 0.86}, {"shift": 8.014, "range": [7.94, 8.05], "mult": "d", "J": [9.2], "integral": 0.84}, {"shift": 7.586, "range": [7.52, 7.62], "mult": "d", "J": [4.5], "integral": 1.13}, {"shift": 7.366, "range": [7.29, 7.40], "mult": "m", "J": [], "integral": 0.94}, {"shift": 7.255, "range": [7.19, 7.29], "mult": "s", "J": [], "integral": 1.40}, {"shift": 6.128, "range": [6.03, 6.19], "mult": "ddd", "J": [17.0, 10.0, 7.0], "integral": 0.90}, {"shift": 5.652, "range": [5.57, 5.71], "mult": "d", "J": [4.3], "integral": 1.51}, {"shift": 5.132, "range": [5.05, 5.19], "mult": "m", "J": [], "integral": 1.94}, {"shift": 4.780, "range": [4.71, 4.85], "mult": "br s", "J": [], "integral": 1.10}, {"shift": 3.938, "range": [3.87, 4.01], "mult": "s", "J": [], "integral": 3.95}, {"shift": 3.413, "range": [3.34, 3.48], "mult": "ddd", "J": [13.7, 7.8, 2.3], "integral": 1.37}, {"shift": 3.117, "range": [3.04, 3.18], "mult": "tt", "J": [10.8, 5.4], "integral": 1.62}, {"shift": 2.891, "range": [2.70, 3.04], "mult": "m", "J": [], "integral": 5.29}, {"shift": 2.308, "range": [2.22, 2.37], "mult": "q", "J": [8.4], "integral": 1.15}, {"shift": 2.126, "range": [2.07, 2.20], "mult": "m", "J": [], "integral": 1.39}, {"shift": 1.836, "range": [1.78, 1.90], "mult": "m", "J": [], "integral": 1.22}, {"shift": 1.563, "range": [1.43, 1.71], "mult": "m", "J": [], "integral": 3.67}, {"shift": 1.210, "range": [1.13, 1.27], "mult": "m", "J": [], "integral": 1.51}, {"shift": 0.953, "range": [0.90, 1.01], "mult": "t", "J": [7.2], "integral": 0.47}]}
```