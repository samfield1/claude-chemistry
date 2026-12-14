**Spectrum** (processed in MestReNova: Advised Processing → autophase (ph0 −0.7, ph1 0.2) → Whittaker auto baseline → referenced to the DSS/TSP singlet at 0.000):

![spectrum](/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-184654/spectrum.png)

Solvent: I kept D2O. The header says D2O, there is a huge HDO line at 4.82 and a sharp internal-standard singlet at 0.00 (DSS/TSP) — both only make sense in D2O. The check flagged "CDCl3 with 13C satellites" at 7.251, but that line integrates as one compound proton with a resolved 8.5 Hz ortho coupling partnered by the 6.91 dd, so it is an aromatic CH, not chloroform; the "satellites" are the neighbouring small lines misread by the classifier.

| δ (ppm) | range | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 7.26 | 7.30–7.23 | dd | 8.5, 0.9 | 1 |
| 6.91 | 6.94–6.88 | dd | 8.8, 0.9 | 1 |
| 6.08 | 6.10–6.05 | d | 1.4 | 1 |
| 5.70 | 5.72–5.67 | d | 1.1 | 1 |
| 4.62 | 4.64–4.60 | s (br) | – | 2 |
| 2.37 | 2.42–2.32 | q | 7.5 | 2 |
| 1.07 | 1.11–1.02 | t | 7.4 | 3 |

Not compound: 4.82 (HDO, ~21 rel. units) and 0.00 (DSS/TSP reference). The 1.07 line is a clean triplet coupled to the 2.37 quartet (ethyl group); Mnova's "td, 1.0, 7.4" overfit a small long-range splitting.

```json
{"peaks": [{"shift": 7.26, "range": [7.23, 7.30], "mult": "dd", "J": [8.5, 0.9], "integral": 1.0}, {"shift": 6.91, "range": [6.88, 6.94], "mult": "dd", "J": [8.8, 0.9], "integral": 1.0}, {"shift": 6.08, "range": [6.05, 6.10], "mult": "d", "J": [1.4], "integral": 1.0}, {"shift": 5.70, "range": [5.67, 5.72], "mult": "d", "J": [1.1], "integral": 1.0}, {"shift": 4.62, "range": [4.60, 4.64], "mult": "s", "J": [], "integral": 2.0}, {"shift": 2.37, "range": [2.32, 2.42], "mult": "q", "J": [7.5], "integral": 2.0}, {"shift": 1.07, "range": [1.02, 1.11], "mult": "t", "J": [7.4], "integral": 3.0}]}
```