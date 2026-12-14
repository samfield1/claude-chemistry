Processed: FT with Advised Processing, autophase (ph0 1.0, ph1 2.4), full-auto Whittaker baseline, referenced to the DSS singlet at 0.000 ppm (D2O; HDO drifts, DSS is reliable — its CH2 lines at 2.91/1.75/0.63 confirm it).

Plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-183924/spectrum.png`
Mnova document: `.../1H-mnova-183924/processed.mnova`

Peak table (integrals relative, normalised to the 7.77 dd = 1H; no structure given so I cannot scale to an absolute H count):

| δ (ppm) | range (ppm) | mult | J (Hz) | integral |
|---|---|---|---|---|
| 7.77 | 7.80–7.74 | dd | 8.5, 2.7 | 1.0 |
| 7.69 | 7.73–7.64 | m (overlapping d + dd) | ~8.4 | 1.9 |
| 7.39 | 7.42–7.35 | dd | 8.3, 2.0 | 0.8 |
| 3.67 | 3.69–3.62 | s | – | ~11 |
| 3.15 | 3.17–3.08 | s | – | 3.1 |
| 3.01 | 3.06–2.94 | s | – | 3.1 |

Notes, separating observation from inference:
- Verified: the 7.77 and 7.39 signals are genuine dd with one ortho (8.3–8.5) and one meta (2.0–2.7) coupling; with the 7.69 envelope this is a 1,2,4-trisubstituted benzene (3 aromatic H).
- The two 3H singlets at 3.15/3.01 are inequivalent N-CH3 groups (e.g. a sulfonamide or amide NMe2 with restricted rotation); the 3.67 singlet is much larger than 3H and likely contains an OCH3 plus residual methanol/solvent, so I would not trust its integral as a compound count.
- DSS peaks at 2.91, 1.75, 0.63 and 0.00 are the standard, not the compound; the 2.91 line sits on the edge of the 3.01 multiplet, so that integral is an upper bound.

```json
{"peaks": [{"shift": 7.77, "range": [7.74, 7.80], "mult": "dd", "J": [8.5, 2.7], "integral": 1.0}, {"shift": 7.69, "range": [7.64, 7.73], "mult": "m", "J": [8.4], "integral": 1.9}, {"shift": 7.39, "range": [7.35, 7.42], "mult": "dd", "J": [8.3, 2.0], "integral": 0.8}, {"shift": 3.67, "range": [3.62, 3.69], "mult": "s", "J": [], "integral": 11.0}, {"shift": 3.15, "range": [3.08, 3.17], "mult": "s", "J": [], "integral": 3.1}, {"shift": 3.01, "range": [2.94, 3.06], "mult": "s", "J": [], "integral": 3.1}]}
```