**Processing:** one pass in MestReNova — Advised Processing (FT, window, zero-fill), autophase (ph0 −0.9°, ph1 0.1°), full-auto Whittaker baseline, referenced to 0.000 ppm. 500 MHz, header says D2O; the HDO line at 4.79 is absent, consistent with water presuppression (common for BMRB metabolite data), so I kept D2O.

Plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-183522/spectrum.png`
Processed document: `.../1H-mnova-183522/processed.mnova`

No structure was supplied, so integrals are relative (Mnova normalisation), not scaled to an H count. The aromatic pattern (dd 8.5/1.1, dd 8.4/2.7, ~t 1.8) is a 1,2,4-trisubstituted ring; the 2.05 and 0.91 signals are far too large relative to it, so this is a mixture/reference sample rather than one clean compound — treat 2.05 and 0.91 (and the 7.97 singlet) as separate components/impurities.

| δ (ppm) | range | mult | J (Hz) | integral (rel.) |
|---|---|---|---|---|
| 7.97 | 7.99–7.95 | s | – | 0.5 |
| 7.12 | 7.15–7.09 | dd | 8.5, 1.1 | 0.9 |
| 6.62 | 6.65–6.59 | dd | 8.4, 2.7 | 0.7 |
| 6.56 | 6.58–6.54 | ~t (d) | 1.8 | 0.7 |
| 2.83 | 2.90–2.76 | m | – | 3.4 |
| 2.41 | 2.50–2.33 | m | – | 2.0 |
| 2.22 | 2.26–2.18 | t | 10.6 | 0.9 |
| 2.05 | 2.14–1.97 | m (overlapped, incl. impurity) | – | 10.4 |
| 1.84 | 1.88–1.80 | m | – | 0.9 |
| 1.60 | 1.73–1.49 | m | – | 3.1 |
| 1.42 | 1.48–1.35 | m | – | 2.7 |
| 0.91 | 0.93–0.89 | s | – | 2.8 |

Changes I made to Mnova's automatic table: the 1.486 and 1.305 entries were integration slivers inside the 1.49–1.73 and 1.35–1.48 envelopes and were merged; δ 6.56 is better read as a meta-coupled doublet than a triplet.

```json
{"peaks": [
 {"shift": 7.97, "range": [7.95, 7.99], "mult": "s", "J": [], "integral": 0.5},
 {"shift": 7.12, "range": [7.09, 7.15], "mult": "dd", "J": [8.5, 1.1], "integral": 0.9},
 {"shift": 6.62, "range": [6.59, 6.65], "mult": "dd", "J": [8.4, 2.7], "integral": 0.7},
 {"shift": 6.56, "range": [6.54, 6.58], "mult": "d", "J": [1.8], "integral": 0.7},
 {"shift": 2.83, "range": [2.76, 2.90], "mult": "m", "J": [], "integral": 3.4},
 {"shift": 2.41, "range": [2.33, 2.50], "mult": "m", "J": [], "integral": 2.0},
 {"shift": 2.22, "range": [2.18, 2.26], "mult": "t", "J": [10.6], "integral": 0.9},
 {"shift": 2.05, "range": [1.97, 2.14], "mult": "m", "J": [], "integral": 10.4},
 {"shift": 1.84, "range": [1.80, 1.88], "mult": "m", "J": [], "integral": 0.9},
 {"shift": 1.60, "range": [1.49, 1.73], "mult": "m", "J": [], "integral": 3.1},
 {"shift": 1.42, "range": [1.35, 1.48], "mult": "m", "J": [], "integral": 2.7},
 {"shift": 0.91, "range": [0.89, 0.93], "mult": "s", "J": [], "integral": 2.8}
]}
```