**Spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-170111/spectrum.png` (500 MHz, D2O; FT with advised processing, autophase ph0 0.5/ph1 0.2, Whittaker auto baseline, HDO referenced to 4.79 ppm).

The TMS singlet sits at 0.012 ppm, i.e. the axis is off by only +0.012 ppm — within the linewidth, so I left the referencing as the solvent set it. The 0.01-integral "peaks" at 7.11/7.06 are shoulders of the real multiplets and the 0.01 at 0.012 is TMS; both are excluded below.

The pattern (two trans-olefinic doublets, J = 16 Hz; a 1,2,4-trisubstituted catechol ring; one CH at 5.33, two CH at 4.27/3.88, two diastereotopic CH2 near 2.0–2.2) is that of a caffeoyl ester of a quinic acid — consistent with chlorogenic acid. Integrals normalized to 1H per aromatic/olefinic proton.

| δ (ppm) | range (ppm) | mult | J (Hz) | int (H) |
|---|---|---|---|---|
| 7.54 | 7.58–7.50 | d | 15.9 | 1 |
| 7.09 | 7.11–7.06 | d | 2.1 | 1 |
| 7.02 | 7.05–6.98 | dd | 8.2, 2.1 | 1 |
| 6.89 | 6.92–6.85 | d | 8.2 | 1 |
| 6.27 | 6.31–6.23 | d | 15.9 | 1 |
| 5.33 | 5.37–5.28 | ddd | 11.3, 9.8, 4.7 | 1 |
| 4.27 | 4.30–4.24 | m (q-like) | ~3.3 | 1 |
| 3.88 | 3.91–3.84 | dd | 9.9, 3.3 | 1 |
| 2.20 | 2.26–2.11 | m | — | 2 |
| 2.05 | 2.10–1.99 | m | — | 2 |

Exchangeable OH/CO2H protons are not observed in D2O.

```json
{"peaks": [{"shift": 7.54, "range": [7.50, 7.58], "mult": "d", "J": [15.9], "integral": 1.0}, {"shift": 7.09, "range": [7.06, 7.11], "mult": "d", "J": [2.1], "integral": 1.0}, {"shift": 7.02, "range": [6.98, 7.05], "mult": "dd", "J": [8.2, 2.1], "integral": 1.0}, {"shift": 6.89, "range": [6.85, 6.92], "mult": "d", "J": [8.2], "integral": 1.0}, {"shift": 6.27, "range": [6.23, 6.31], "mult": "d", "J": [15.9], "integral": 1.0}, {"shift": 5.33, "range": [5.28, 5.37], "mult": "ddd", "J": [11.3, 9.8, 4.7], "integral": 1.0}, {"shift": 4.27, "range": [4.24, 4.30], "mult": "m", "J": [], "integral": 1.0}, {"shift": 3.88, "range": [3.84, 3.91], "mult": "dd", "J": [9.9, 3.3], "integral": 1.0}, {"shift": 2.20, "range": [2.11, 2.26], "mult": "m", "J": [], "integral": 2.0}, {"shift": 2.05, "range": [1.99, 2.10], "mult": "m", "J": [], "integral": 2.0}]}
```