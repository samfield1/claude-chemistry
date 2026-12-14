Processed (one pass, plus one corrective call): FT with Mnova's Advised Processing, autophase (ph0 −3.4, ph1 0.3), Whittaker auto baseline. The header says D2O but the residual solvent is CD3OD (CHD2 quintet, J 1.7 Hz) — I set the solvent to CD3OD and referenced on the TMS singlet at 0.00.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-171635/spectrum.png`

The pattern (two catechol ABX sets, a trans-CH=CH with J = 15.9, an OCH dd at 5.19 with a diastereotopic benzylic CH2 at 3.10/3.01, Jgem 14.3) is rosmarinic acid. Integrals below are normalized to the 15.9 Hz vinyl doublet = 1H; exchangeable OH are not observed (CD3OD), so the sum is 11H.

| δ (ppm) | range | mult | J (Hz) | int (H) |
|---|---|---|---|---|
| 7.55 | 7.60–7.51 | d | 15.9 | 1 |
| 7.04 | 7.07–7.01 | d | 2.1 | 1 |
| 6.95 | 6.99–6.91 | dd | 8.3, 2.1 | 1 |
| 6.77 | 6.81–6.73 | m (overlapping d 8.2 + d ~2) | – | 2 |
| 6.70 | 6.73–6.66 | d | 8.0 | 1 |
| 6.61 | 6.65–6.58 | dd | 8.1, 2.1 | 1 |
| 6.27 | 6.31–6.22 | d | 15.9 | 1 |
| 5.19 | 5.23–5.15 | dd | 8.3, 4.4 | 1 |
| 3.10 | 3.15–3.06 | dd | 14.3, 4.4 | 1 |
| 3.01 | 3.06–2.96 | dd | 14.3, 8.3 | 1 |

Not compound peaks: 4.91 (HDO/OH exchange), 3.31 (CD3OD), 0.00 (TMS).

```json
{"peaks": [{"shift": 7.55, "range": [7.60, 7.51], "mult": "d", "J": [15.9], "integral": 1.0}, {"shift": 7.04, "range": [7.07, 7.01], "mult": "d", "J": [2.1], "integral": 1.0}, {"shift": 6.95, "range": [6.99, 6.91], "mult": "dd", "J": [8.3, 2.1], "integral": 1.0}, {"shift": 6.77, "range": [6.81, 6.73], "mult": "m", "J": [], "integral": 2.0}, {"shift": 6.70, "range": [6.73, 6.66], "mult": "d", "J": [8.0], "integral": 1.0}, {"shift": 6.61, "range": [6.65, 6.58], "mult": "dd", "J": [8.1, 2.1], "integral": 1.0}, {"shift": 6.27, "range": [6.31, 6.22], "mult": "d", "J": [15.9], "integral": 1.0}, {"shift": 5.19, "range": [5.23, 5.15], "mult": "dd", "J": [8.3, 4.4], "integral": 1.0}, {"shift": 3.10, "range": [3.15, 3.06], "mult": "dd", "J": [14.3, 4.4], "integral": 1.0}, {"shift": 3.01, "range": [3.06, 2.96], "mult": "dd", "J": [14.3, 8.3], "integral": 1.0}]}
```