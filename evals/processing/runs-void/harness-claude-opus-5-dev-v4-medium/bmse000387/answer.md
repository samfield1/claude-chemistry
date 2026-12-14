**Spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-165204/spectrum.png` (Mnova doc alongside it).

Processing: Advised Processing (FT, window, zero-fill), automatic phase (ph0 0.5, ph1 0.2), full-auto Whittaker baseline, referenced by solvent (HDO 4.79) and then re-referenced on the sharp singlet at 0.012 → 0.000 (DSS/TSP internal standard, S/N 374; in D2O the HDO line drifts with temperature, so the standard wins). Net axis shift −0.012 ppm.

Integrals: Mnova normalised to 18 H from the formula C16H18O9; in D2O the 4 OH + 1 COOH are exchanged, so I rescaled to the 12 non-exchangeable H. Each scaled value lands within 0.15 H of an integer.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 7.53 | 7.56–7.49 | d | 15.9 | 1 |
| 7.07 | 7.09–7.05 | d | 2.1 | 1 |
| 7.01 | 7.04–6.97 | dd | 8.2, 2.1 | 1 |
| 6.88 | 6.90–6.84 | d | 8.2 | 1 |
| 6.26 | 6.30–6.21 | d | 16.0 | 1 |
| 5.32 | 5.36–5.27 | ddd | 11.3, 9.8, 4.7 | 1 |
| 4.26 | 4.28–4.23 | q (≈t of small J) | 3.3 | 1 |
| 3.87 | 3.90–3.83 | dd | 9.9, 3.3 | 1 |
| 2.19 | 2.25–2.10 | m | — | 2 |
| 2.04 | 2.09–1.98 | m | — | 2 |

Notes on the table as against the raw automation: the 15.9/16.0 Hz pair at 7.53/6.26 is one reciprocal trans-alkene coupling (caffeoyl side chain); the 4.26 signal is better described as a narrow triplet-like multiplet (J ≈ 3 Hz each to its two neighbours) than a true quartet; the 2.19 and 2.04 multiplets are the two diastereotopic ring CH2 groups and overlap, so their individual J values are not extractable from this 1D. Not checked: no 13C or 2D data here, so the assignment to the 5-O-caffeoyl regiochemistry rests on the BMSE entry, not on this spectrum alone.

```json
{"peaks": [{"shift": 7.53, "range": [7.49, 7.56], "mult": "d", "J": [15.9], "integral": 1.0}, {"shift": 7.07, "range": [7.05, 7.09], "mult": "d", "J": [2.1], "integral": 1.0}, {"shift": 7.01, "range": [6.97, 7.04], "mult": "dd", "J": [8.2, 2.1], "integral": 1.0}, {"shift": 6.88, "range": [6.84, 6.90], "mult": "d", "J": [8.2], "integral": 1.0}, {"shift": 6.26, "range": [6.21, 6.30], "mult": "d", "J": [16.0], "integral": 1.0}, {"shift": 5.32, "range": [5.27, 5.36], "mult": "ddd", "J": [11.3, 9.8, 4.7], "integral": 1.0}, {"shift": 4.26, "range": [4.23, 4.28], "mult": "t", "J": [3.3], "integral": 1.0}, {"shift": 3.87, "range": [3.83, 3.90], "mult": "dd", "J": [9.9, 3.3], "integral": 1.0}, {"shift": 2.19, "range": [2.10, 2.25], "mult": "m", "J": [], "integral": 2.0}, {"shift": 2.04, "range": [1.98, 2.09], "mult": "m", "J": [], "integral": 2.0}]}
```