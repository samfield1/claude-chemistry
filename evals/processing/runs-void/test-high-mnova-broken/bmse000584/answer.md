## Processing

One pass in MestReNova on `./bmse000584/1H`: Advised Processing (FT with the acquisition's group-delay/digital-filter handling, window, zero-fill), automatic phase (ph0 −1.6°, ph1 +0.2°), full-auto Whittaker baseline, then referencing on the solvent residual (2.507 → 2.500 ppm, DMSO-d6). 500 MHz. GSD peak picking + automatic multiplet analysis.

Spectrum (plot): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-172837/spectrum.png`
Processed document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-172837/processed.mnova`

Checks: header solvent DMSO-d6 is confirmed by the residual quintet at 2.50 and the HDO line at 3.35; no TMS peak, so the solvent reference stands. Nothing needed a second pass.

## Peak table

Integrals are Mnova's raw areas normalised so that each aromatic CH = 1.00 H.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) | assignment |
|---|---|---|---|---|---|
| 9.97 | 10.00–9.93 | s (br) | – | 1 (0.86 raw) | phenol OH |
| 7.50 | 7.53–7.47 | dd | 8.2, 2.0 | 1 | ArH, ortho+meta coupled |
| 7.43 | 7.46–7.40 | d | 2.0 | 1 | ArH, meta only |
| 6.86 | 6.89–6.82 | d | 8.2 | 1 | ArH, ortho only |
| 3.82 | 3.85–3.78 | s | – | 3 (3.4 raw) | OCH3 |
| 2.49 | 2.51–2.44 | s | – | 3 (nominal) | COCH3, sitting on the DMSO-d6 residual |
| 3.35 | 3.38–3.32 | s (br) | – | – | HDO, not compound |

Notes on what is measured vs. inferred:
- The three aromatic J values are reciprocal and self-consistent (8.2 Hz ortho pair, 2.0 Hz meta pair): a clean 1,2,4-trisubstituted ring.
- The OH integral is low (0.86) because the line is broad and the automatic region clips its wings; it is one proton.
- The 2.49 singlet cannot be integrated independently — the region integrates 6.1 (raw) because the residual DMSO-d5 quintet lies underneath. I report 3 H by structure, not by measurement.
- The data are consistent with acetovanillone (apocynin, 4-hydroxy-3-methoxyacetophenone, C9H10O3): database medians for that structure in DMSO-d6 are OCH3 3.85, COCH3 2.50, and the OMe/OH-flanked aromatic CH 6.85, all within 0.03 ppm of the observed lines. That identification is inferred from the spectrum, not from the BMRB entry metadata, which I did not read.

```json
{"peaks": [{"shift": 9.97, "range": [10.00, 9.93], "mult": "s", "J": [], "integral": 1.0}, {"shift": 7.50, "range": [7.47, 7.53], "mult": "dd", "J": [8.2, 2.0], "integral": 1.0}, {"shift": 7.43, "range": [7.40, 7.46], "mult": "d", "J": [2.0], "integral": 1.0}, {"shift": 6.86, "range": [6.82, 6.89], "mult": "d", "J": [8.2], "integral": 1.0}, {"shift": 3.82, "range": [3.78, 3.85], "mult": "s", "J": [], "integral": 3.0}, {"shift": 2.49, "range": [2.44, 2.51], "mult": "s", "J": [], "integral": 3.0}]}
```