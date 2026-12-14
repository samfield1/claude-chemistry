**Spectrum** (D2O, 400 MHz, referenced to DSS at 0.00): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-172837/spectrum.png`

Processing: Advised Processing (FT + window), autophase (ph0 −0.6, ph1 +0.2), full-auto Whittaker baseline, referenced to the sharp DSS/TSP singlet at 0.000 (HDO drifts with temperature; it lands at 4.87).

Peak table (integrals scaled so each CH2 triplet = 2H; the 4.87 region is HDO, not compound):

| δ (ppm) | range | mult | J (Hz) | int (H) |
|---|---|---|---|---|
| 7.71 | 7.74–7.67 | d (fine 1.0 Hz meta) | 7.9 | 1 |
| 7.58 | 7.61–7.54 | d | 8.2 (1.1) | 1 |
| 7.31 | 7.36–7.26 | m (2 overlapping ArH) | – | 2 |
| 7.23 | 7.26–7.19 | ddd | 8.1, 7.0, 1.1 | 1 |
| 4.87 | 4.99–4.76 | s, br | – | – (HDO, excluded) |
| 3.33 | 3.37–3.29 | t | 7.0 | 2 |
| 3.18 | 3.22–3.13 | t | 7.0 | 2 |

Notes: the two triplets with identical J = 7.0 Hz are a mutually coupled ArCH2CH2X unit; the aromatic set (2 × 1H doublets ~8 Hz plus 2H of overlapped triplet-like signals) is an ortho-disubstituted/fused benzene ring. Mnova labelled 7.31 as "m" because two multiplets overlap there — I did not deconvolute it by hand.

```json
{"peaks": [{"shift": 7.71, "range": [7.67, 7.74], "mult": "d", "J": [7.9], "integral": 1.0}, {"shift": 7.58, "range": [7.54, 7.61], "mult": "d", "J": [8.2], "integral": 1.0}, {"shift": 7.31, "range": [7.26, 7.36], "mult": "m", "J": [], "integral": 2.0}, {"shift": 7.23, "range": [7.19, 7.26], "mult": "ddd", "J": [8.1, 7.0, 1.1], "integral": 1.0}, {"shift": 3.33, "range": [3.29, 3.37], "mult": "t", "J": [7.0], "integral": 2.0}, {"shift": 3.18, "range": [3.13, 3.22], "mult": "t", "J": [7.0], "integral": 2.0}]}
```