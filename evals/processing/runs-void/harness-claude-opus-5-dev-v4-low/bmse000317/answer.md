Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-164942/spectrum.png` (processed document alongside it).

Processing: Advised Processing (FT, window, zero-fill), automatic phase (ph0 0.7, ph1 0.2), full-auto Whittaker baseline, 500 MHz, D2O. The sharp singlet at 0.063 ppm after solvent referencing is DSS (its CH2 lines at 2.91/1.75/0.63 confirm it), so I re-referenced the axis to DSS = 0.000 rather than trusting the temperature-sensitive HDO line; all shifts below carry that −0.063 ppm shift.

Caveats: integrals are relative (no structure given), the 4.73 singlet is residual HDO, and the 1.78 envelope (4.6 H) overlaps the DSS CH2 at ~1.75, so it is inflated.

| δ (ppm) | range | mult | J (Hz) | integral |
|---|---|---|---|---|
| 6.47 | 6.50–6.44 | dd | 9.3, 1.0 | 1 |
| 5.93 | 5.96–5.89 | dd | 9.4, 3.6 | 1 |
| 5.16 | 5.18–5.13 | t | 2.5 | 1 |
| 5.02 | 5.08–5.00 | d | 2.2 | 1 |
| 4.73 | 4.76–4.71 | s (HDO) | – | 0.2 |
| 4.16 | 4.19–4.14 | dd | 3.7, 1.0 | 1 |
| 3.09 | 3.12–3.07 | d | 10.6 | 1 |
| 2.57 | 2.60–2.54 | d | 10.6 | 1 |
| 2.28 | 2.33–2.23 | m | ~2.7 | 2 |
| 2.08 | 2.12–2.04 | dd | 9.7, 7.3 | 1 |
| 1.98 | 2.04–1.89 | m | – | 2 |
| 1.78 | 1.87–1.67 | m (incl. DSS) | – | 4.6 |
| 1.22 | 1.25–1.20 | s | – | 3 |

The 3.09/2.57 pair is one AB system (geminal J = 10.6 Hz, reciprocal); 1.22 is a methyl singlet.

```json
{"peaks": [{"shift": 6.47, "range": [6.50, 6.44], "mult": "dd", "J": [9.3, 1.0], "integral": 1.0}, {"shift": 5.93, "range": [5.96, 5.89], "mult": "dd", "J": [9.4, 3.6], "integral": 1.0}, {"shift": 5.16, "range": [5.18, 5.13], "mult": "t", "J": [2.5], "integral": 1.0}, {"shift": 5.02, "range": [5.08, 5.00], "mult": "d", "J": [2.2], "integral": 1.0}, {"shift": 4.73, "range": [4.76, 4.71], "mult": "s", "J": [], "integral": 0.2}, {"shift": 4.16, "range": [4.19, 4.14], "mult": "dd", "J": [3.7, 1.0], "integral": 1.0}, {"shift": 3.09, "range": [3.12, 3.07], "mult": "d", "J": [10.6], "integral": 1.0}, {"shift": 2.57, "range": [2.60, 2.54], "mult": "d", "J": [10.6], "integral": 1.0}, {"shift": 2.28, "range": [2.33, 2.23], "mult": "m", "J": [2.7], "integral": 2.0}, {"shift": 2.08, "range": [2.12, 2.04], "mult": "dd", "J": [9.7, 7.3], "integral": 1.0}, {"shift": 1.98, "range": [2.04, 1.89], "mult": "m", "J": [], "integral": 2.0}, {"shift": 1.78, "range": [1.87, 1.67], "mult": "m", "J": [], "integral": 4.6}, {"shift": 1.22, "range": [1.25, 1.20], "mult": "s", "J": [], "integral": 3.0}]}
```