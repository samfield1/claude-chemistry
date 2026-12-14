## Processing

One pass in MestReNova: Advised Processing (FT with the acqus parameters, apodization, zero-fill), automatic phase (ph0 0.5, ph1 6.3), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis.

Plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-170203/spectrum.png`

**Referencing decision.** Two candidate anchors: the line at 7.26 (no 13C satellites detectable, so partly a compound signal) and a sharp singlet at 0.095 (TMS or grease). I tried the TMS reading (−0.095 ppm); it moved the whole aromatic set ~0.1 ppm upfield and off the expected positions, so I kept the CDCl3 reference — the residual CHCl3 line is simply overlapped by a compound aromatic H, which hides its satellites. Shifts below are on the CDCl3 = 7.26 axis; absolute accuracy ±0.02 ppm.

**Identity (inferred, not verified against a standard):** the pattern — 8.63 (d, 4.5), 7.59 (d, 4.5), 8.01 (d, 9.2), 3.94 (OMe, 3H), 5.65 (d, CHOH), 6.13/5.13 (vinyl) — is quinine/quinidine-type cinchona alkaloid. BMRB entry bmse000511 was not checked.

Integrals scaled to 24 H. Residual CHCl3 is inside the 7.26 region; 1.21 and 0.95 (t, 7.2) are impurities (ethanol/aliphatic grease), excluded from the H count.

| δ (ppm) | range | mult | J (Hz) | integral |
|---|---|---|---|---|
| 8.63 | 8.66–8.56 | d | 4.5 | 1.0 |
| 8.01 | 8.05–7.94 | d | 9.2 | 1.0 |
| 7.59 | 7.62–7.52 | d | 4.5 | 1.0 |
| 7.37 | 7.40–7.29 | m | – | 1.0 |
| 7.26 | 7.29–7.19 | m (+ CHCl3) | – | 1.0 |
| 6.13 | 6.19–6.03 | ddd | 17.2, 10.4, 7.6 | 1.0 |
| 5.65 | 5.71–5.57 | d | 4.3 | 1.0 |
| 5.13 | 5.19–5.05 | m (=CH2) | – | 2.0 |
| 4.78 | 4.85–4.71 | br s (OH) | – | 1.0 |
| 3.94 | 4.01–3.87 | s (OMe) | – | 3.0 |
| 3.41 | 3.48–3.34 | ddd | 13.7, 7.8, 2.3 | 1.0 |
| 3.12 | 3.18–3.04 | tt | 10.8, 5.4 | 1.0 |
| 2.89 | 3.04–2.70 | m | – | 3.0 |
| 2.31 | 2.37–2.22 | q | 8.4 | 1.0 |
| 2.13 | 2.20–2.07 | m | – | 1.0 |
| 1.84 | 1.90–1.78 | m | – | 1.0 |
| 1.56 | 1.71–1.43 | m | – | 3.0 |

Weak points: the 2.70–3.04 envelope and 1.43–1.71 envelope are overlapped (integrals ±0.3 H), and the 7.26 region is contaminated by solvent, so its 1 H is an assignment, not a measurement.

```json
{"peaks": [{"shift": 8.63, "range": [8.56, 8.66], "mult": "d", "J": [4.5], "integral": 1.0}, {"shift": 8.01, "range": [7.94, 8.05], "mult": "d", "J": [9.2], "integral": 1.0}, {"shift": 7.59, "range": [7.52, 7.62], "mult": "d", "J": [4.5], "integral": 1.0}, {"shift": 7.37, "range": [7.29, 7.40], "mult": "m", "J": [], "integral": 1.0}, {"shift": 7.26, "range": [7.19, 7.29], "mult": "m", "J": [], "integral": 1.0}, {"shift": 6.13, "range": [6.03, 6.19], "mult": "ddd", "J": [17.2, 10.4, 7.6], "integral": 1.0}, {"shift": 5.65, "range": [5.57, 5.71], "mult": "d", "J": [4.3], "integral": 1.0}, {"shift": 5.13, "range": [5.05, 5.19], "mult": "m", "J": [], "integral": 2.0}, {"shift": 4.78, "range": [4.71, 4.85], "mult": "br s", "J": [], "integral": 1.0}, {"shift": 3.94, "range": [3.87, 4.01], "mult": "s", "J": [], "integral": 3.0}, {"shift": 3.41, "range": [3.34, 3.48], "mult": "ddd", "J": [13.7, 7.8, 2.3], "integral": 1.0}, {"shift": 3.12, "range": [3.04, 3.18], "mult": "tt", "J": [10.8, 5.4], "integral": 1.0}, {"shift": 2.89, "range": [2.70, 3.04], "mult": "m", "J": [], "integral": 3.0}, {"shift": 2.31, "range": [2.22, 2.37], "mult": "q", "J": [8.4], "integral": 1.0}, {"shift": 2.13, "range": [2.07, 2.20], "mult": "m", "J": [], "integral": 1.0}, {"shift": 1.84, "range": [1.78, 1.90], "mult": "m", "J": [], "integral": 1.0}, {"shift": 1.56, "range": [1.43, 1.71], "mult": "m", "J": [], "integral": 3.0}]}
```