Processed in MestReNova (Advised Processing → autophase ph0 −0.6/ph1 0.2 → full-auto Whittaker baseline), D2O confirmed by the HDO line at 4.87; axis referenced to the sharp DSS/TSP singlet at 0.000 ppm. Plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-183155/spectrum.png` (document `processed.mnova` in the same folder).

Peak table, integrals scaled so each aromatic multiplet = 1H (raw 0.91 ≈ 1H):

| δ (ppm) | range | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 7.71 | 7.74–7.67 | d (br, fine 1.0) | 7.9, 1.0 | 1 |
| 7.57 | 7.61–7.54 | dd | 8.2, 1.1 | 1 |
| 7.31 | 7.36–7.26 | m (ddd overlapped) | ~8.1, 7.0, 1.1 | 2 |
| 7.23 | 7.26–7.19 | ddd | 8.1, 7.0, 1.1 | 1 |
| 3.33 | 3.37–3.29 | t | 7.0 | 2 |
| 3.18 | 3.22–3.13 | t | 7.0 | 2 |

Not compound signals: 4.87 (HDO, Mnova's 12.5 "integral" is the residual solvent), 0.00 (DSS/TSP reference).

Notes: four aromatic protons in an ortho-disubstituted-benzene pattern (two d-like, two triplet-like) plus an isolated –CH2CH2– (mutual J 7.0 Hz, no other vicinal partners). The 7.31 region is two overlapping protons; if you want them resolved, reprocess with more resolution enhancement or acquire at higher field.

```json
{"peaks": [{"shift": 7.71, "range": [7.67, 7.74], "mult": "d", "J": [7.9, 1.0], "integral": 1.0}, {"shift": 7.57, "range": [7.54, 7.61], "mult": "dd", "J": [8.2, 1.1], "integral": 1.0}, {"shift": 7.31, "range": [7.26, 7.36], "mult": "m", "J": [], "integral": 2.0}, {"shift": 7.23, "range": [7.19, 7.26], "mult": "ddd", "J": [8.1, 7.0, 1.1], "integral": 1.0}, {"shift": 3.33, "range": [3.29, 3.37], "mult": "t", "J": [7.0], "integral": 2.0}, {"shift": 3.18, "range": [3.13, 3.22], "mult": "t", "J": [7.0], "integral": 2.0}]}
```