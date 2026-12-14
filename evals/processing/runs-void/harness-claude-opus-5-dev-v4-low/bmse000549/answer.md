**Processed** (one `nmr_process` call): Advised Processing → FT, autophase (ph0 −0.9, ph1 +0.1), full‑auto Whittaker baseline, referenced to 0.00 ppm. Spectrum plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-165018/spectrum.png` (processed doc `processed.mnova` in the same folder).

One caveat from the checks: the header says D2O but no HDO line at 4.79 is present (either presaturated or the header is wrong). No other solvent fine structure was resolved, so I left the referencing as the automated solvent/0 ppm reference. Integrals are therefore relative, not scaled to an H count — give me the structure and I'll normalise them.

Touched-up table (Mnova multiplets; labels corrected where the J values define the pattern):

| δ (ppm) | range (ppm) | mult | J (Hz) | int (rel.) |
|---|---|---|---|---|
| 7.97 | 7.99–7.95 | s (br) | – | 0.5 |
| 7.12 | 7.15–7.09 | d | 8.5 (+1.1 meta) | 1.0 |
| 6.62 | 6.65–6.59 | dd | 8.4, 2.7 | 0.7 |
| 6.56 | 6.58–6.54 | d (br) | 1.8 | 0.7 |
| 2.83 | 2.90–2.76 | m | – | 3.4 |
| 2.41 | 2.50–2.33 | m | – | 2.0 |
| 2.22 | 2.26–2.18 | t | 10.6 | 0.9 |
| 2.05 | 2.14–1.97 | m | – | 10.4 (overlapped; likely contains acetone/acetate impurity) |
| 1.84 | 1.88–1.80 | m | – | 0.9 |
| 1.60 | 1.73–1.49 | m | – | 2.9 |
| 1.42 | 1.48–1.35 | m | – | 2.7 |
| 0.91 | 0.93–0.89 | s | – | 2.8 (3H methyl) |

The 1,2,4-trisubstituted aromatic set (7.12 d, 6.62 dd, 6.56 d) plus a 3H singlet at 0.91 and a large aliphatic envelope is consistent with a phenolic steroid skeleton; the 2.05 region is too large for the ring protons alone, so I would not integrate it as compound-only.

```json
{"peaks": [{"shift": 7.966, "range": [7.95, 7.99], "mult": "s", "J": [], "integral": 0.5}, {"shift": 7.119, "range": [7.09, 7.15], "mult": "d", "J": [8.5], "integral": 1.0}, {"shift": 6.620, "range": [6.59, 6.65], "mult": "dd", "J": [8.4, 2.7], "integral": 0.7}, {"shift": 6.562, "range": [6.54, 6.58], "mult": "d", "J": [1.8], "integral": 0.7}, {"shift": 2.832, "range": [2.76, 2.90], "mult": "m", "J": [], "integral": 3.4}, {"shift": 2.414, "range": [2.33, 2.50], "mult": "m", "J": [], "integral": 2.0}, {"shift": 2.218, "range": [2.18, 2.26], "mult": "t", "J": [10.6], "integral": 0.9}, {"shift": 2.053, "range": [1.97, 2.14], "mult": "m", "J": [], "integral": 10.4}, {"shift": 1.844, "range": [1.80, 1.88], "mult": "m", "J": [], "integral": 0.9}, {"shift": 1.603, "range": [1.49, 1.73], "mult": "m", "J": [], "integral": 2.9}, {"shift": 1.419, "range": [1.35, 1.48], "mult": "m", "J": [], "integral": 2.7}, {"shift": 0.909, "range": [0.89, 0.93], "mult": "s", "J": [], "integral": 2.8}]}
```