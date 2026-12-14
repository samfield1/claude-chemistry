Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-185139/spectrum.png` (processed doc in the same folder).

Processing: Advised Processing → autophase (ph0 −3.4, ph1 0.3) → full-auto Whittaker baseline → referenced on the TMS singlet (S/N 1307), −0.018 ppm applied. The header says D2O but the residual solvent is the CD3OD CHD2 quintet at 3.31 (J 1.7); the 4.91 broad singlet is HDO/OH. I left the axis on TMS since TMS and the solvent line agree.

Mnova's relative integrals come out ~2.0 per proton, so I divided by 2. That gives 11 non-exchangeable H, and the pattern (two 1,2,4-trisubstituted catechol rings, a trans CH=CH with J = 15.9, an OCH dd at 5.19 coupled to a diastereotopic CH2 at 3.10/3.01, J_gem 14.3) is rosmarinic acid.

| δ (ppm) | range | mult | J (Hz) | H |
|---|---|---|---|---|
| 7.55 | 7.60–7.51 | d | 15.9 | 1 |
| 7.05 | 7.07–7.01 | d | 2.1 | 1 |
| 6.95 | 6.99–6.91 | dd | 8.3, 2.1 | 1 |
| 6.77 | 6.81–6.73 | m (2 overlapping d, ~8) | — | 2 |
| 6.70 | 6.73–6.66 | d | 8.0 | 1 |
| 6.61 | 6.65–6.58 | dd | 8.1, 2.1 | 1 |
| 6.27 | 6.31–6.22 | d | 15.9 | 1 |
| 5.19 | 5.23–5.15 | dd | 8.3, 4.4 | 1 |
| 3.10 | 3.15–3.06 | dd | 14.3, 4.4 | 1 |
| 3.01 | 3.06–2.96 | dd | 14.3, 8.3 | 1 |

Not compound: 4.91 (HDO/exchangeable OH), 3.31 (CHD2OD), 0.00 (TMS).

```json
{"peaks": [
 {"shift": 7.55, "range": [7.60, 7.51], "mult": "d", "J": [15.9], "integral": 1.0},
 {"shift": 7.05, "range": [7.07, 7.01], "mult": "d", "J": [2.1], "integral": 1.0},
 {"shift": 6.95, "range": [6.99, 6.91], "mult": "dd", "J": [8.3, 2.1], "integral": 1.0},
 {"shift": 6.77, "range": [6.81, 6.73], "mult": "m", "J": [], "integral": 2.0},
 {"shift": 6.70, "range": [6.73, 6.66], "mult": "d", "J": [8.0], "integral": 1.0},
 {"shift": 6.61, "range": [6.65, 6.58], "mult": "dd", "J": [8.1, 2.1], "integral": 1.0},
 {"shift": 6.27, "range": [6.31, 6.22], "mult": "d", "J": [15.9], "integral": 1.0},
 {"shift": 5.19, "range": [5.23, 5.15], "mult": "dd", "J": [8.3, 4.4], "integral": 1.0},
 {"shift": 3.10, "range": [3.15, 3.06], "mult": "dd", "J": [14.3, 4.4], "integral": 1.0},
 {"shift": 3.01, "range": [3.06, 2.96], "mult": "dd", "J": [14.3, 8.3], "integral": 1.0}
]}
```