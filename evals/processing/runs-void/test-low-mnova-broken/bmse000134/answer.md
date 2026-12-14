## Processing

One pass of Advised Processing in MestReNova: FT + apodization, automatic phase (ph0 −0.7, ph1 +0.2), full-auto Whittaker baseline, then referencing.

Plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-174558/spectrum.png`
Document: `.../1H-mnova-174558/processed.mnova`

**Referencing — this needed a decision.** Mnova's automatic solvent reference locked onto the wrong line (it set a peak at 4.399 → 4.790). Two independent anchors agree against it:

- a sharp singlet which, on the corrected axis, sits at 0.000 ppm — DSS/TSP, the standard internal reference for the BMRB-style aqueous spectra this dataset format comes from;
- the large, broad peak (relative integral 0.45, by far the biggest in the spectrum) then falls at 4.82 ppm, i.e. residual HDO.

Both put the axis 0.272 ppm lower than Mnova's first guess, so I re-referenced the DSS line to 0.000. One check flagged "CDCl3 with 13C satellites at 7.25"; I rejected it — the putative satellites are two separate small aromatic lines whose spacing does not match 209 Hz consistently, and a CDCl3 sample would not contain a 0.000 ppm standard *and* a dominant 4.8 ppm water peak. Solvent kept as D2O (header).

## Peak table (400 MHz, D2O, DSS = 0.00)

Mnova's automatic multiplet analysis declined to fit every signal (low S/N — the analyte lines are ~0.01–0.05 relative to the water peak), so no J values are extractable from this FID at this concentration. I am not going to invent them. Integrals are relative areas; the right-hand column normalizes to the smallest resolved line.

| shift (ppm) | range (ppm) | mult | J (Hz) | integral (rel.) | norm. |
|---|---|---|---|---|---|
| 7.25 | 7.28–7.25 | m | n.d. | 0.02 | 2.0 |
| 6.92 | 6.92–6.90 | m | n.d. | 0.02 | 2.0 |
| 6.08 | 6.09–6.07 | m | n.d. | 0.01 | 1.0 |
| 5.70 | 5.71–5.68 | m | n.d. | 0.01 | 1.0 |
| 4.82 | 4.83–4.81 | br s | – | 0.45 | – (HDO, not compound) |
| 4.62 | 4.63–4.62 | m | n.d. | 0.03 | 3.0 |
| 2.36 | 2.38–2.35 | m | n.d. | 0.02 | 2.0 |
| 1.06 | 1.09–1.03 | m | n.d. | 0.05 | 5.0 |
| 0.00 | – | s | – | – | DSS reference, not compound |

Verified: FT/phase/baseline by Mnova; referencing by two concordant anchors. Inferred, not verified: the normalization to integer H (no structure was supplied — give me the SMILES and I will scale the integrals to the H count and re-attempt multiplet fitting on the real signals).

```json
{"peaks": [
 {"shift": 7.25, "range": [7.28, 7.25], "mult": "m", "J": [], "integral": 2.0},
 {"shift": 6.92, "range": [6.92, 6.90], "mult": "m", "J": [], "integral": 2.0},
 {"shift": 6.08, "range": [6.09, 6.07], "mult": "m", "J": [], "integral": 1.0},
 {"shift": 5.70, "range": [5.71, 5.68], "mult": "m", "J": [], "integral": 1.0},
 {"shift": 4.82, "range": [4.83, 4.81], "mult": "br s", "J": [], "integral": null},
 {"shift": 4.62, "range": [4.63, 4.62], "mult": "m", "J": [], "integral": 3.0},
 {"shift": 2.36, "range": [2.38, 2.35], "mult": "m", "J": [], "integral": 2.0},
 {"shift": 1.06, "range": [1.09, 1.03], "mult": "m", "J": [], "integral": 5.0}
]}
```