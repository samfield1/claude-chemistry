Processed in MestReNova: FT with Advised Processing, autophase (ph0 −0.7, ph1 0.3), full-auto Whittaker baseline, referenced to the DSS/TSP singlet at 0.000 ppm (D2O confirmed by the HDO line at 4.83). 400 MHz.

Spectrum plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-183155/spectrum.png`
(ignore the water molecule drawing above — a mis-sent call, not part of the analysis)

Peak table (integrals normalised so the one-proton multiplets = 1.00; smallest consistent set gives 14 H total). Mnova labelled most of these "m" without extracting J; the aromatic pattern at 8.65/8.04/7.60 is the classic 3-substituted pyridine set and the 4.42/3.80/3.33/2.58/2.33 region is an aliphatic CH/CH2 system, so I have kept conservative multiplicities and only quoted J where the automated analysis resolved it (it did not). Treat the J column as not measured rather than as zero.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 8.65 | 8.69–8.60 | m (overlapping 2 H) | n.d. | 2 |
| 8.04 | 8.07–8.03 | m (dt-like) | n.d. | 1 |
| 7.60 | 7.62–7.58 | m (dd-like) | n.d. | 1 |
| 4.42 | 4.44–4.39 | m | n.d. | 1 |
| 3.80 | 3.84–3.77 | m | n.d. | 1 |
| 3.33 | 3.35–3.27 | m | n.d. | 1 |
| 2.75 | 2.77–2.72 | s | – | 3 |
| 2.58 | 2.64–2.55 | m | n.d. | 1 |
| 2.33 | 2.45–2.23 | m | n.d. | 3 |

Not compound: 4.83 (HDO, solvent), 0.00 (DSS/TSP reference).

Caveats: this looks like more than one species (a pyridine-containing aromatic plus an N-CH3 singlet and an unrelated aliphatic envelope), so the 14 H sum should not be read as one molecular formula. If you give me the structure I will rescale integrals to the H count and fit the multiplets for real J values.

```json
{"peaks": [{"shift": 8.65, "range": [8.60, 8.69], "mult": "m", "J": [], "integral": 2.0}, {"shift": 8.04, "range": [8.03, 8.07], "mult": "m", "J": [], "integral": 1.0}, {"shift": 7.60, "range": [7.58, 7.62], "mult": "m", "J": [], "integral": 1.0}, {"shift": 4.42, "range": [4.39, 4.44], "mult": "m", "J": [], "integral": 1.0}, {"shift": 3.80, "range": [3.77, 3.84], "mult": "m", "J": [], "integral": 1.0}, {"shift": 3.33, "range": [3.27, 3.35], "mult": "m", "J": [], "integral": 1.0}, {"shift": 2.75, "range": [2.72, 2.77], "mult": "s", "J": [], "integral": 3.0}, {"shift": 2.58, "range": [2.55, 2.64], "mult": "m", "J": [], "integral": 1.0}, {"shift": 2.33, "range": [2.23, 2.45], "mult": "m", "J": [], "integral": 3.0}]}
```