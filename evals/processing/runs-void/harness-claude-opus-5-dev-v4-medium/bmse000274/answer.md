**Spectrum** (processed in MestReNova: Advised Processing → auto phase (ph0 −0.7, ph1 +0.3) → full-auto Whittaker baseline → referenced to the DSS/TSP singlet at 0.000 ppm, since HDO drifts with temperature; D2O confirmed by the strong HDO line at 4.82 ppm):

Plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-164709/spectrum.png`
Processed document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-164709/processed.mnova`

**Peak table** (400 MHz, D2O, DSS reference). Mnova's relative integrals were 0.85 / 1.66 / 1.68 / 1.68 / 2.52 / 2.51, which round cleanly to 1 : 2 : 2 : 2 : 3 : 3 (13 H total); I have rounded them to whole protons.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 8.07 | 8.09–8.04 | s | – | 1 |
| 5.46 | 5.48–5.44 | s | – | 2 |
| 3.89 | 3.93–3.85 | t | 5.8 | 2 |
| 3.19 | 3.23–3.16 | t | 5.8 | 2 |
| 2.58 | 2.60–2.55 | s | – | 3 |
| 2.49 | 2.51–2.47 | s | – | 3 |

Notes on the touch-up, separated from what the software produced:
- The 4.82 ppm line is the HDO residual and the 0.00 ppm singlet is the DSS/TSP internal standard; both are excluded from the compound list.
- The 3.89/3.19 pair share J = 5.8 Hz and are a reciprocal CH2–CH2 spin system; the triplet labels are Mnova's and are consistent.
- The 2.58 and 2.49 singlets are each 3 H and resolved as separate lines, not one multiplet.
- I did not assign these shifts to a structure; no structure was supplied, so the integrals are normalised internally rather than to a molecular formula.

```json
{"peaks": [{"shift": 8.07, "range": [8.04, 8.09], "mult": "s", "J": [], "integral": 1.0}, {"shift": 5.46, "range": [5.44, 5.48], "mult": "s", "J": [], "integral": 2.0}, {"shift": 3.89, "range": [3.85, 3.93], "mult": "t", "J": [5.8], "integral": 2.0}, {"shift": 3.19, "range": [3.16, 3.23], "mult": "t", "J": [5.8], "integral": 2.0}, {"shift": 2.58, "range": [2.55, 2.60], "mult": "s", "J": [], "integral": 3.0}, {"shift": 2.49, "range": [2.47, 2.51], "mult": "s", "J": [], "integral": 3.0}]}
```