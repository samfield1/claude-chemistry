Processed in MestReNova (Advised Processing → autophase ph0 0.7/ph1 0.2 → auto Whittaker baseline), 500 MHz, D2O. Plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-170214/spectrum.png`

Referencing: the header solvent (D2O) was used, but HDO drifts with temperature, so I re-referenced to the internal standard — the 0.063 ppm singlet is DSS (confirmed by its CH2 lines at 2.91 and 0.63), set to 0.000. All shifts below are on that axis.

Not compound signals: HDO at 4.73, and DSS at 2.91 / ~1.75 / 0.63 (the DSS CH2 at ~1.75 sits under the 1.78 multiplet, which is why that integral, 4.6, is inflated).

| δ (ppm) | range | mult | J (Hz) | int (rel.) |
|---|---|---|---|---|
| 6.47 | 6.50–6.44 | dd | 9.3, 1.0 | 1.0 |
| 5.93 | 5.96–5.89 | dd | 9.4, 3.6 | 1.0 |
| 5.16 | 5.18–5.13 | t (br) | 2.5 | 1.0 |
| 5.02 | 5.08–5.00 | d (br) | 2.2 | 0.9 |
| 4.16 | 4.19–4.14 | dd | 3.7, 1.0 | 0.8 |
| 3.09 | 3.12–3.07 | d | 10.6 | 0.9 |
| 2.57 | 2.60–2.54 | d | 10.6 | 0.9 |
| 2.28 | 2.33–2.23 | m | ~2.7 | 2.2 |
| 2.08 | 2.12–2.04 | dd | 9.7, 7.3 | 1.1 |
| 1.98 | 2.04–1.89 | m | – | 2.3 |
| 1.78 | 1.87–1.67 | m | – | ~4.6 (contains DSS CH2) |
| 1.22 | 1.25–1.20 | s | – | 3.0 |

The 3.09/2.57 pair is one AB system (geminal J 10.6, reciprocal). Give me the structure/SMILES and I'll scale integrals to the H count and assign.

```json
{"peaks": [
{"shift": 6.47, "range": [6.44, 6.50], "mult": "dd", "J": [9.3, 1.0], "integral": 1.0},
{"shift": 5.93, "range": [5.89, 5.96], "mult": "dd", "J": [9.4, 3.6], "integral": 1.0},
{"shift": 5.16, "range": [5.13, 5.18], "mult": "t", "J": [2.5], "integral": 1.0},
{"shift": 5.02, "range": [5.00, 5.08], "mult": "d", "J": [2.2], "integral": 0.9},
{"shift": 4.16, "range": [4.14, 4.19], "mult": "dd", "J": [3.7, 1.0], "integral": 0.8},
{"shift": 3.09, "range": [3.07, 3.12], "mult": "d", "J": [10.6], "integral": 0.9},
{"shift": 2.57, "range": [2.54, 2.60], "mult": "d", "J": [10.6], "integral": 0.9},
{"shift": 2.28, "range": [2.23, 2.33], "mult": "m", "J": [2.7], "integral": 2.2},
{"shift": 2.08, "range": [2.04, 2.12], "mult": "dd", "J": [9.7, 7.3], "integral": 1.1},
{"shift": 1.98, "range": [1.89, 2.04], "mult": "m", "J": [], "integral": 2.3},
{"shift": 1.78, "range": [1.67, 1.87], "mult": "m", "J": [], "integral": 4.6},
{"shift": 1.22, "range": [1.20, 1.25], "mult": "s", "J": [], "integral": 3.0}
]}
```