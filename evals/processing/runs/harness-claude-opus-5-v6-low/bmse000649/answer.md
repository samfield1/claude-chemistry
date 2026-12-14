Processed: FT via Mnova Advised Processing, autophase (ph0 −5.2, ph1 2.4), Whittaker auto baseline, referenced to the DSS singlet at 0.00 ppm (D2O confirmed by HDO at 5.05).

![spectrum](/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-185158/spectrum.png)

Plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-185158/spectrum.png`
Document: `.../1H-mnova-185158/processed.mnova`

Not compound peaks, excluded below: 5.06 (HDO), 2.86 and 2.75 (DSS CH2 region / its satellite), 0.00 (DSS).

| δ (ppm) | range | mult | J (Hz) | int (rel) |
|---|---|---|---|---|
| 7.40 | 7.50–7.30 | m (aromatic, ~5H envelope) | – | 4.0 |
| 4.19 | 4.23–4.16 | dd | 10.3, 7.4 | 0.9 |
| 3.97 | 4.02–3.89 | m | – | 1.8 |
| 3.82 | 3.89–3.76 | m | – | 1.0 |
| 3.69 | 3.74–3.61 | m | – | 0.9 |
| 2.69 | 2.71–2.65 | m (not a true s) | – | 2.5 |
| 2.33 | 2.46–2.22 | m | – | 2.0 |
| 2.14 | 2.20–2.06 | m | – | 2.6 |
| 1.98 | 2.06–1.85 | m | – | 1.9 |
| 1.56 | 1.63–1.49 | ddd | 14.4, 9.0, 5.7 | 0.9 |

Integrals are Mnova-relative; give me the structure and I'll scale them to the H count (the 7.40 envelope and the 2.1–2.7 region clearly overlap, so those values are soft).

```json
{"peaks": [
 {"shift": 7.40, "range": [7.30, 7.50], "mult": "m", "J": [], "integral": 4.0},
 {"shift": 4.19, "range": [4.16, 4.23], "mult": "dd", "J": [10.3, 7.4], "integral": 0.9},
 {"shift": 3.97, "range": [3.89, 4.02], "mult": "m", "J": [], "integral": 1.8},
 {"shift": 3.82, "range": [3.76, 3.89], "mult": "m", "J": [], "integral": 1.0},
 {"shift": 3.69, "range": [3.61, 3.74], "mult": "m", "J": [], "integral": 0.9},
 {"shift": 2.69, "range": [2.65, 2.71], "mult": "m", "J": [], "integral": 2.5},
 {"shift": 2.33, "range": [2.22, 2.46], "mult": "m", "J": [], "integral": 2.0},
 {"shift": 2.14, "range": [2.06, 2.20], "mult": "m", "J": [], "integral": 2.6},
 {"shift": 1.98, "range": [1.85, 2.06], "mult": "m", "J": [], "integral": 1.9},
 {"shift": 1.56, "range": [1.49, 1.63], "mult": "ddd", "J": [14.4, 9.0, 5.7], "integral": 0.9}
]}
```