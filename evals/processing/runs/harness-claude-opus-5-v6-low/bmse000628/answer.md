**Processed** (Bruker, 500 MHz): FT with Mnova Advised Processing, autophase (ph0 −1.6, ph1 +0.1), full-auto Whittaker baseline, referenced to the TMS singlet at 0.000 ppm (S/N 28). Plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-185127/spectrum.png` (processed document in the same folder).

Two caveats I did not resolve, since no structure was given:
- The header says D2O but there is no HDO line at 4.79; TMS is present, which is not a D2O additive. The sample is most likely in an organic solvent (CDCl3 would be hidden if the window starts below 7.3). Treat the solvent assignment as unverified.
- Integrals are relative (Mnova normalisation), not scaled to an H count. The sharp 3.33 s (0.5 H) and the very large 1.26 s (8.9 H) look like an impurity/solvent water and a grease or long-chain CH2 envelope; I kept them in the table but flagged them.

| δ (ppm) | range | mult | J (Hz) | integral (rel.) |
|---|---|---|---|---|
| 7.27 | 7.31–7.24 | m (AA'BB') | – | 1.7 |
| 7.07 | 7.11–7.03 | m (AA'BB') | – | 1.8 |
| 3.54 | 3.59–3.49 | dqd | 12.4, 6.1, 2.1 | 1.8 |
| 3.33 | 3.35–3.30 | s | – | 0.5 (likely H2O/MeOH) |
| 2.69 | 2.74–2.62 | m | – | 2.8 |
| 2.22 | 2.27–2.18 | dd | 13.3, 8.5 | 0.9 |
| 2.11 | 2.15–2.07 | dd | 11.9, 7.3 | 0.9 |
| 2.04 | 2.07–1.99 | dd | 11.9, 7.4 | 1.0 |
| 1.94 | 1.99–1.88 | dq | 13.9, 6.9 | 1.0 |
| 1.53 | 1.59–1.46 | m (overlapped) | ~10.6 | 1.8 |
| 1.26 | 1.28–1.19 | s (br) | – | 8.9 (grease/CH2 envelope) |
| 1.03 | 1.07–0.96 | d (overlapping d's) | 6.3 | 5.6 |
| 0.76 | 0.81–0.72 | d | 6.5 | 2.9 |

The 1.53 and 1.03 entries Mnova called dt/dd are overlapped sets (the "21.1 Hz" J is an artefact of two coincident lines); I relabelled them.

```json
{"peaks": [{"shift": 7.274, "range": [7.24, 7.31], "mult": "m", "J": [], "integral": 1.7}, {"shift": 7.072, "range": [7.03, 7.11], "mult": "m", "J": [], "integral": 1.8}, {"shift": 3.543, "range": [3.49, 3.59], "mult": "dqd", "J": [12.4, 6.1, 2.1], "integral": 1.8}, {"shift": 3.328, "range": [3.30, 3.35], "mult": "s", "J": [], "integral": 0.5}, {"shift": 2.691, "range": [2.62, 2.74], "mult": "m", "J": [], "integral": 2.8}, {"shift": 2.224, "range": [2.18, 2.27], "mult": "dd", "J": [13.3, 8.5], "integral": 0.9}, {"shift": 2.108, "range": [2.07, 2.15], "mult": "dd", "J": [11.9, 7.3], "integral": 0.9}, {"shift": 2.036, "range": [1.99, 2.07], "mult": "dd", "J": [11.9, 7.4], "integral": 1.0}, {"shift": 1.936, "range": [1.88, 1.99], "mult": "dq", "J": [13.9, 6.9], "integral": 1.0}, {"shift": 1.532, "range": [1.46, 1.59], "mult": "m", "J": [], "integral": 1.8}, {"shift": 1.259, "range": [1.19, 1.28], "mult": "s", "J": [], "integral": 8.9}, {"shift": 1.034, "range": [0.96, 1.07], "mult": "d", "J": [6.3], "integral": 5.6}, {"shift": 0.761, "range": [0.72, 0.81], "mult": "d", "J": [6.5], "integral": 2.9}]}
```