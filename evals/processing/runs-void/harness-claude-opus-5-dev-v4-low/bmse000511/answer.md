Processed: FT with Mnova "Advised Processing" (exponential window + zero-fill), automatic phase (ph0 0.5, ph1 6.3), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis. 500 MHz, CDCl₃.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-165000/spectrum.png` (processed document in the same folder).

Referencing, which you should know about: the tool first set the line at 7.26 as residual CHCl₃, but that line has no ¹³C satellites, so it is at least partly a compound signal. There is also a sharp singlet at 0.095, consistent with silicone grease (0.07 in CDCl₃, offset +0.025) rather than TMS (offset +0.095). Forcing that line to 0.00 moves everything 0.095 ppm upfield and puts the aromatic set at 8.54/7.92/7.49, which is worse against the known shifts for this sample's compound. I therefore kept the CDCl₃-based axis; absolute accuracy is ±0.03 ppm.

The pattern (δ 8.63 d 4.5; 8.01 d 9.2; 7.58 d 4.5; 3.94 OMe; 6.13/5.13 vinyl; 5.65 CHOH) is quinine, the BMSE000511 compound. Integrals are scaled to 24 H for C₂₀H₂₄N₂O₂; several are off because the sample also contains aliphatic impurities (the 0.95 t, 1.56 m and 1.21 m regions), so I have not rounded them to integers.

| δ (ppm) | range (ppm) | mult | J (Hz) | int (H) |
|---|---|---|---|---|
| 8.63 | 8.66–8.56 | d | 4.5 | 0.6 |
| 8.01 | 8.05–7.94 | d | 9.2 | 0.6 |
| 7.59 | 7.62–7.52 | d | 4.5 | 0.8 |
| 7.37 | 7.40–7.29 | dd | 9.2, 2.6 | 0.7 |
| 7.26 | 7.29–7.19 | d (overlaps CHCl₃) | 2.6 | 1.0 |
| 6.13 | 6.19–6.03 | ddd | 17.3, 10.4, 7.6 | 0.7 |
| 5.65 | 5.71–5.57 | d | 4.3 | 1.1 |
| 5.13 | 5.19–5.05 | m (=CH₂) | — | 1.5 |
| 4.78 | 4.85–4.71 | br s (OH) | — | 0.8 |
| 3.94 | 4.01–3.87 | s (OCH₃) | — | 3.0 |
| 3.41 | 3.48–3.34 | ddd | 13.7, 7.8, 2.3 | 1.0 |
| 3.12 | 3.18–3.04 | tt | 10.8, 5.4 | 1.2 |
| 2.89 | 3.04–2.70 | m | — | 3.9 |
| 2.31 | 2.37–2.22 | q | 8.4 | 0.9 |
| 2.13 | 2.20–2.07 | m | — | 1.0 |
| 1.84 | 1.90–1.78 | m | — | 0.9 |
| 1.56 | 1.71–1.43 | m (+ impurity/H₂O) | — | 2.7 |
| 1.21 | 1.27–1.13 | m (impurity) | — | 1.1 |
| 0.95 | 1.01–0.90 | t | 7.2 | 0.35 |

Not included: grease singlet at 0.10.

```json
{"peaks": [{"shift": 8.63, "range": [8.56, 8.66], "mult": "d", "J": [4.5], "integral": 0.6}, {"shift": 8.01, "range": [7.94, 8.05], "mult": "d", "J": [9.2], "integral": 0.6}, {"shift": 7.59, "range": [7.52, 7.62], "mult": "d", "J": [4.5], "integral": 0.8}, {"shift": 7.37, "range": [7.29, 7.40], "mult": "dd", "J": [9.2, 2.6], "integral": 0.7}, {"shift": 7.26, "range": [7.19, 7.29], "mult": "d", "J": [2.6], "integral": 1.0}, {"shift": 6.13, "range": [6.03, 6.19], "mult": "ddd", "J": [17.3, 10.4, 7.6], "integral": 0.7}, {"shift": 5.65, "range": [5.57, 5.71], "mult": "d", "J": [4.3], "integral": 1.1}, {"shift": 5.13, "range": [5.05, 5.19], "mult": "m", "J": [], "integral": 1.5}, {"shift": 4.78, "range": [4.71, 4.85], "mult": "br s", "J": [], "integral": 0.8}, {"shift": 3.94, "range": [3.87, 4.01], "mult": "s", "J": [], "integral": 3.0}, {"shift": 3.41, "range": [3.34, 3.48], "mult": "ddd", "J": [13.7, 7.8, 2.3], "integral": 1.0}, {"shift": 3.12, "range": [3.04, 3.18], "mult": "tt", "J": [10.8, 5.4], "integral": 1.2}, {"shift": 2.89, "range": [2.70, 3.04], "mult": "m", "J": [], "integral": 3.9}, {"shift": 2.31, "range": [2.22, 2.37], "mult": "q", "J": [8.4], "integral": 0.9}, {"shift": 2.13, "range": [2.07, 2.20], "mult": "m", "J": [], "integral": 1.0}, {"shift": 1.84, "range": [1.78, 1.90], "mult": "m", "J": [], "integral": 0.9}, {"shift": 1.56, "range": [1.43, 1.71], "mult": "m", "J": [], "integral": 2.7}, {"shift": 1.21, "range": [1.13, 1.27], "mult": "m", "J": [], "integral": 1.1}, {"shift": 0.95, "range": [0.90, 1.01], "mult": "t", "J": [7.2], "integral": 0.35}]}
```