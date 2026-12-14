**Spectrum** (processed in MestReNova: FT with Advised Processing, autophase ph0 −0.7/ph1 0.3, full‑auto Whittaker baseline, referenced to the DSS/TSP singlet at 0.000 ppm; D2O confirmed by the HDO line at 4.83):

![spectrum](/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-184654/spectrum.png)

Integrals are relative; one proton ≈ 1.6 Mnova units, so I scaled on that basis (the 8.65 envelope is two overlapping aromatic H). Mnova skipped J analysis on most multiplets — at this line width none of them gave resolvable J values I would quote, so they stay as multiplets/singlets. The 4.84–4.87 line is residual HDO, not compound.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 8.65 | 8.69–8.60 | m | – | 2 |
| 8.04 | 8.07–8.03 | m | – | 1 |
| 7.60 | 7.62–7.58 | m | – | 1 |
| 4.42 | 4.44–4.39 | m | – | 1 |
| 3.80 | 3.84–3.77 | m | – | 1 |
| 3.33 | 3.35–3.27 | m | – | 1 |
| 2.75 | 2.77–2.72 | s | – | 3 |
| 2.59 | 2.64–2.55 | m | – | 1 |
| 2.33 | 2.45–2.23 | m | – | 3 |

The three downfield signals (8.65 2H, 8.04, 7.60) are a 3‑substituted pyridinium/pyridine pattern; the aliphatic set (4.42, 3.80, 3.33, 2.75 s, 2.59, 2.33) is a separate aliphatic component — this looks like a multi-component BMRB reference sample rather than one pure compound. I did not attempt a structure assignment.

```json
{"peaks": [
 {"shift": 8.65, "range": [8.60, 8.69], "mult": "m", "J": [], "integral": 2.0},
 {"shift": 8.04, "range": [8.03, 8.07], "mult": "m", "J": [], "integral": 1.0},
 {"shift": 7.60, "range": [7.58, 7.62], "mult": "m", "J": [], "integral": 1.0},
 {"shift": 4.42, "range": [4.39, 4.44], "mult": "m", "J": [], "integral": 1.0},
 {"shift": 3.80, "range": [3.77, 3.84], "mult": "m", "J": [], "integral": 1.0},
 {"shift": 3.33, "range": [3.27, 3.35], "mult": "m", "J": [], "integral": 1.0},
 {"shift": 2.75, "range": [2.72, 2.77], "mult": "s", "J": [], "integral": 3.0},
 {"shift": 2.59, "range": [2.55, 2.64], "mult": "m", "J": [], "integral": 1.0},
 {"shift": 2.33, "range": [2.23, 2.45], "mult": "m", "J": [], "integral": 3.0}
]}
```