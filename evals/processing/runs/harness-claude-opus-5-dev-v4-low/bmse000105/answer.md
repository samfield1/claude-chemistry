Processed (one pass): FT + Advised Processing, autophase (ph0 −0.7, ph1 0.3), Whittaker auto baseline, D2O confirmed by the HDO line at 4.83, axis referenced to the sharp DSS/TSP singlet at 0.000 (that outranks HDO, which drifts with temperature).

Plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-170111/spectrum.png`
Mnova document: same folder, `processed.mnova`

(Disregard the benzene sketch above — a stray call, not part of the analysis.)

Peak table. No structure was given, so integrals are relative, scaled so the smallest one-proton-like multiplet = 1.00. The pattern (three aromatic signals 8.65/8.04/7.60, an N-CH3-like 3H singlet at 2.74, plus aliphatic CH/CH2 multiplets) is not a single clean compound — this looks like a metabolite mixture or a compound plus additive, so treat the integral ratios as such.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (rel.) |
|---|---|---|---|---|
| 8.65 | 8.69–8.60 | m (overlapped) | – | 2.1 |
| 8.04 | 8.07–8.03 | d | ~8.0 | 1.0 |
| 7.60 | 7.62–7.58 | dd | ~8.0, 5.0 | 1.0 |
| 4.83 | 4.87–4.80 | s | – | solvent (HDO) |
| 4.42 | 4.44–4.39 | dd | ~8, 4 | 1.0 |
| 3.80 | 3.84–3.77 | m | – | 1.0 |
| 3.33 | 3.35–3.27 | m | – | 1.0 |
| 2.74 | 2.77–2.72 | s | – | 3.1 |
| 2.59 | 2.64–2.55 | m | – | 1.0 |
| 2.33 | 2.45–2.23 | m | – | 3.1 |

Notes: multiplicities for the 8.04/7.60/4.42 signals are my reading of the line spacings (Mnova skipped the fit on those, flagged in its output); J values are ±0.3 Hz and approximate. 0.00 ppm singlet is the DSS/TSP standard and is excluded.

```json
{"peaks": [{"shift": 8.65, "range": [8.60, 8.69], "mult": "m", "J": [], "integral": 2.1}, {"shift": 8.04, "range": [8.03, 8.07], "mult": "d", "J": [8.0], "integral": 1.0}, {"shift": 7.60, "range": [7.58, 7.62], "mult": "dd", "J": [8.0, 5.0], "integral": 1.0}, {"shift": 4.42, "range": [4.39, 4.44], "mult": "dd", "J": [8.0, 4.0], "integral": 1.0}, {"shift": 3.80, "range": [3.77, 3.84], "mult": "m", "J": [], "integral": 1.0}, {"shift": 3.33, "range": [3.27, 3.35], "mult": "m", "J": [], "integral": 1.0}, {"shift": 2.74, "range": [2.72, 2.77], "mult": "s", "J": [], "integral": 3.1}, {"shift": 2.59, "range": [2.55, 2.64], "mult": "m", "J": [], "integral": 1.0}, {"shift": 2.33, "range": [2.23, 2.45], "mult": "m", "J": [], "integral": 3.1}]}
```