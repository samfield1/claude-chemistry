Processed in MestReNova: Advised Processing (FT + window + zero-fill), automatic phase (ph0 0.7, ph1 0.2), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis. 500 MHz, D2O.

Referencing: the sharp singlet at 0.063 ppm in the solvent-referenced spectrum is an internal standard, not grease — its CH2 lines at 2.91 and 0.63 identify DSS. I therefore re-referenced DSS to 0.000 (axis shifted −0.063 ppm); HDO then falls at 4.73. All shifts below are on that axis.

Spectrum plot: /home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-183314/spectrum.png
Processed document: /home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-183314/processed.mnova

| δ (ppm) | range | mult | J (Hz) | integral (rel.) |
|---|---|---|---|---|
| 6.47 | 6.50–6.44 | dd | 9.3, 1.0 | 1.0 |
| 5.93 | 5.96–5.89 | dd | 9.4, 3.6 | 1.0 |
| 5.16 | 5.18–5.13 | t (br) | 2.5 | 1.0 |
| 5.02 | 5.08–5.00 | d (br) | 2.2 | 1.0 |
| 4.16 | 4.19–4.14 | dd | 3.7, 1.0 | 1.0 |
| 3.09 | 3.12–3.07 | d | 10.6 | 1.0 |
| 2.57 | 2.60–2.54 | d | 10.6 | 1.0 |
| 2.28 | 2.33–2.23 | m | — | 2.2 |
| 2.08 | 2.12–2.04 | dd | 9.7, 7.3 | 1.1 |
| 1.98 | 2.04–1.89 | m | — | 2.3 |
| 1.78 | 1.87–1.67 | m | — | ~4.6 (contains DSS CH2) |
| 1.22 | 1.25–1.20 | s | — | 3.0 |

Edits I made to the automated table: the 4.73 "s" (0.21) is residual HDO and is dropped; the 0.00, 2.91, ~1.75 and 0.63 lines are DSS and are not compound signals (the 1.78 envelope is therefore an upper bound on compound H); the 1.14 fragment Mnova skipped is the shoulder/13C-satellite region of the 1.22 singlet and is not a separate multiplet; the 2.28 "t, 2.7" is really an unresolved allylic/ring multiplet of 2H. Integrals are relative (3.00 set on the methyl singlet) since no structure was supplied — give me the SMILES and I will scale to the H count.

```json
{"peaks": [{"shift": 6.47, "range": [6.50, 6.44], "mult": "dd", "J": [9.3, 1.0], "integral": 1.0}, {"shift": 5.93, "range": [5.96, 5.89], "mult": "dd", "J": [9.4, 3.6], "integral": 1.0}, {"shift": 5.16, "range": [5.18, 5.13], "mult": "t", "J": [2.5], "integral": 1.0}, {"shift": 5.02, "range": [5.08, 5.00], "mult": "d", "J": [2.2], "integral": 1.0}, {"shift": 4.16, "range": [4.19, 4.14], "mult": "dd", "J": [3.7, 1.0], "integral": 1.0}, {"shift": 3.09, "range": [3.12, 3.07], "mult": "d", "J": [10.6], "integral": 1.0}, {"shift": 2.57, "range": [2.60, 2.54], "mult": "d", "J": [10.6], "integral": 1.0}, {"shift": 2.28, "range": [2.33, 2.23], "mult": "m", "J": [], "integral": 2.2}, {"shift": 2.08, "range": [2.12, 2.04], "mult": "dd", "J": [9.7, 7.3], "integral": 1.1}, {"shift": 1.98, "range": [2.04, 1.89], "mult": "m", "J": [], "integral": 2.3}, {"shift": 1.78, "range": [1.87, 1.67], "mult": "m", "J": [], "integral": 4.6}, {"shift": 1.22, "range": [1.25, 1.20], "mult": "s", "J": [], "integral": 3.0}]}
```