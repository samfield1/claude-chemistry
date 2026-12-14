**Spectrum** (processed in MestReNova; plot at `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-183731/spectrum.png`): FT with Advised Processing, autophase (ph0 −3.4, ph1 0.3), Whittaker auto baseline, referenced on the TMS singlet (0.000, S/N 1307).

One correction to the header: the solvent is **CD3OD**, not D2O — the 3.310 line is the CHD2 quintet (J 1.7 Hz). The 4.91 singlet is residual HOD/OH.

Mnova's relative integrals come out near 2.0 for every compound signal, so the true H ratio is half of them. The pattern (trans-olefin d, J = 15.9; two catechol ABX sets; CH dd at 5.19 with a diastereotopic CH2 pair, J gem 14.3) is rosmarinic acid.

| δ (ppm) | range | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 7.55 | 7.60–7.51 | d | 15.9 | 1 |
| 7.05 | 7.07–7.01 | d | 2.1 | 1 |
| 6.95 | 6.99–6.91 | dd | 8.3, 2.1 | 1 |
| 6.77 | 6.81–6.73 | m (overlapping d 8.3 + d 2.0) | – | 2 |
| 6.70 | 6.73–6.66 | d | 8.0 | 1 |
| 6.61 | 6.65–6.58 | dd | 8.1, 2.1 | 1 |
| 6.27 | 6.31–6.22 | d | 15.9 | 1 |
| 5.19 | 5.23–5.15 | dd | 8.3, 4.4 | 1 |
| 3.10 | 3.15–3.06 | dd | 14.3, 4.4 | 1 |
| 3.01 | 3.06–2.96 | dd | 14.3, 8.3 | 1 |

Not compound peaks: 4.91 (HOD/exchangeable OH), 3.31 (CD3OD), 0.00 (TMS).

```json
{"peaks": [{"shift": 7.55, "range": [7.60, 7.51], "mult": "d", "J": [15.9], "integral": 1.0}, {"shift": 7.05, "range": [7.07, 7.01], "mult": "d", "J": [2.1], "integral": 1.0}, {"shift": 6.95, "range": [6.99, 6.91], "mult": "dd", "J": [8.3, 2.1], "integral": 1.0}, {"shift": 6.77, "range": [6.81, 6.73], "mult": "m", "J": [], "integral": 2.0}, {"shift": 6.70, "range": [6.73, 6.66], "mult": "d", "J": [8.0], "integral": 1.0}, {"shift": 6.61, "range": [6.65, 6.58], "mult": "dd", "J": [8.1, 2.1], "integral": 1.0}, {"shift": 6.27, "range": [6.31, 6.22], "mult": "d", "J": [15.9], "integral": 1.0}, {"shift": 5.19, "range": [5.23, 5.15], "mult": "dd", "J": [8.3, 4.4], "integral": 1.0}, {"shift": 3.10, "range": [3.15, 3.06], "mult": "dd", "J": [14.3, 4.4], "integral": 1.0}, {"shift": 3.01, "range": [3.06, 2.96], "mult": "dd", "J": [14.3, 8.3], "integral": 1.0}]}
```