Processed: FT with Advised Processing, autophase (ph0 −1.6, ph1 0.1), Whittaker auto baseline, referenced to the TMS singlet at 0.000 ppm (S/N 28). 500 MHz. Plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-183651/spectrum.png`

One caveat: the header says D2O but there is no HDO line at 4.79, and TMS (water-insoluble) is on scale — so the header solvent is wrong. The sharp singlet at 3.33 and the broad 1.26/1.03 envelopes look like residual non-deuterated solvent/impurity rather than analyte; I left them in the table but flagged them. No structure was given, so integrals are Mnova-relative, not scaled to an H count.

| δ (ppm) | range | mult | J (Hz) | integral (rel.) |
|---|---|---|---|---|
| 7.27 | 7.31–7.24 | m (aromatic) | – | 1.67 |
| 7.07 | 7.11–7.03 | m (aromatic) | – | 1.77 |
| 3.54 | 3.59–3.49 | dqd | 12.4, 6.1, 2.1 | 1.75 |
| 3.33 | 3.35–3.30 | s | – | 0.52 (likely solvent/impurity) |
| 2.69 | 2.74–2.62 | m | – | 2.76 |
| 2.22 | 2.27–2.18 | dd | 13.3, 8.5 | 0.91 |
| 2.11 | 2.15–2.07 | dd | 11.9, 7.3 | 0.92 |
| 2.04 | 2.07–1.99 | dd | 11.9, 7.4 | 0.98 |
| 1.94 | 1.99–1.88 | m (dq-like) | ~13.9, 6.9 | 0.97 |
| 1.53 | 1.59–1.46 | m | ~10.6 | 1.83 |
| 1.26 | 1.28–1.19 | s (br) | – | 8.87 (aliphatic grease/impurity) |
| 1.03 | 1.07–0.96 | d (overlapped) | 6.3 | 5.64 |
| 0.76 | 0.81–0.72 | d | 6.5 | 2.86 |

The 2.22/2.11/2.04 dd set and the 0.76/1.03 doublets are consistent with diastereotopic CH2 protons and methyl doublets on branched chains.

```json
{"peaks": [{"shift": 7.274, "range": [7.24, 7.31], "mult": "m", "J": [], "integral": 1.67}, {"shift": 7.072, "range": [7.03, 7.11], "mult": "m", "J": [], "integral": 1.77}, {"shift": 3.543, "range": [3.49, 3.59], "mult": "dqd", "J": [12.4, 6.1, 2.1], "integral": 1.75}, {"shift": 3.328, "range": [3.30, 3.35], "mult": "s", "J": [], "integral": 0.52}, {"shift": 2.691, "range": [2.62, 2.74], "mult": "m", "J": [], "integral": 2.76}, {"shift": 2.224, "range": [2.18, 2.27], "mult": "dd", "J": [13.3, 8.5], "integral": 0.91}, {"shift": 2.108, "range": [2.07, 2.15], "mult": "dd", "J": [11.9, 7.3], "integral": 0.92}, {"shift": 2.036, "range": [1.99, 2.07], "mult": "dd", "J": [11.9, 7.4], "integral": 0.98}, {"shift": 1.936, "range": [1.88, 1.99], "mult": "m", "J": [13.9, 6.9], "integral": 0.97}, {"shift": 1.532, "range": [1.46, 1.59], "mult": "m", "J": [10.6], "integral": 1.83}, {"shift": 1.259, "range": [1.19, 1.28], "mult": "s", "J": [], "integral": 8.87}, {"shift": 1.034, "range": [0.96, 1.07], "mult": "d", "J": [6.3], "integral": 5.64}, {"shift": 0.761, "range": [0.72, 0.81], "mult": "d", "J": [6.5], "integral": 2.86}]}
```