**Spectrum** (500 MHz, DMSO-d6): /home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-184122/spectrum.png

Processing: Advised Processing → autophase (ph0 1.1, ph1 1.8) → Whittaker auto baseline → referenced on the TMS singlet at 0.000 (DMSO-d6 CHD2 quintet at 2.506 confirms the solvent).

The pattern is a flavanone: H2 dd (5.56, J 13.1/2.9), diastereotopic H3 pair (3.18 dd J 13.1/16.9; 2.78 dd J 2.9/16.9), a monosubstituted phenyl (2H + 3H), a 1,2,4-trisubstituted ring A (d 3.0 / dd 8.8,3.1 / d 8.8) and an exchangeable OH at 9.47 — consistent with 6-hydroxyflavanone, 12 H total. The 3.38 multiplet is HDO and 2.51 is residual DMSO; both are excluded below.

| δ (ppm) | range | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 9.47 | 9.53–9.42 | s (OH) | – | 1 |
| 7.53 | 7.57–7.50 | m (d-like) | ~7.5 | 2 |
| 7.40 | 7.46–7.34 | m | – | 3 |
| 7.13 | 7.15–7.10 | d | 3.0 | 1 |
| 7.04 | 7.07–7.01 | dd | 8.8, 3.1 | 1 |
| 6.96 | 6.99–6.94 | d | 8.8 | 1 |
| 5.56 | 5.59–5.51 | dd | 13.1, 2.9 | 1 |
| 3.18 | 3.23–3.12 | dd | 16.9, 13.1 | 1 |
| 2.78 | 2.81–2.71 | dd | 16.9, 2.9 | 1 |

```json
{"peaks": [{"shift": 9.47, "range": [9.42, 9.53], "mult": "s", "J": [], "integral": 1.0}, {"shift": 7.53, "range": [7.50, 7.57], "mult": "m", "J": [], "integral": 2.0}, {"shift": 7.40, "range": [7.34, 7.46], "mult": "m", "J": [], "integral": 3.0}, {"shift": 7.13, "range": [7.10, 7.15], "mult": "d", "J": [3.0], "integral": 1.0}, {"shift": 7.04, "range": [7.01, 7.07], "mult": "dd", "J": [8.8, 3.1], "integral": 1.0}, {"shift": 6.96, "range": [6.94, 6.99], "mult": "d", "J": [8.8], "integral": 1.0}, {"shift": 5.56, "range": [5.51, 5.59], "mult": "dd", "J": [13.1, 2.9], "integral": 1.0}, {"shift": 3.18, "range": [3.12, 3.23], "mult": "dd", "J": [16.9, 13.1], "integral": 1.0}, {"shift": 2.78, "range": [2.71, 2.81], "mult": "dd", "J": [16.9, 2.9], "integral": 1.0}]}
```