## Processing

One pass in MestReNova: Advised Processing (FT with the acquisition-matched window + zero-fill), automatic phase (ph0 −1.3°, ph1 0.1°), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis. 500 MHz, header solvent D2O.

**Referencing.** Mnova's solvent reference did nothing useful here: the HDO line at 4.79 is absent (water presaturation, normal for a D2O metabolite sample), so the axis came through as acquired. There is one very sharp singlet (S/N 775) at 0.058 ppm — in D2O that is the DSS/TSP internal standard, which defines 0.000. I applied −0.058 ppm to the axis; all shifts below are on the corrected scale. This is the one judgement call in the processing, and it moves every peak by 0.06 ppm.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-195622/spectrum.png`
Processed document (carries Mnova's own reference, not the −0.058 shift): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-195622/processed.mnova`

## Peak table

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (rel.) | H |
|---|---|---|---|---|---|
| 8.08 | 8.12–8.03 | dd (unresolved, "m") | ~7.8, ~1.4 | 1.20 | 1 |
| 7.46 | 7.50–7.40 | td | 7.5, 1.5 | 1.17 | 1 |
| 7.29 | 7.33–7.21 | t | 7.6 | 2.66 | 2 |
| 2.67 | 2.70–2.60 | s | – | 4.24 | 3 (see note) |
| 0.00 | – | s | – | – | DSS/TSP, not compound |

Notes, separating measurement from inference:

- Verified by the software: four compound multiplets, the shifts, the ranges, the J values at 7.46 and 7.29, and the relative integrals. The 8.08 signal was classified "m"; its width and the reciprocal 7.5/1.5 Hz pair at 7.46 say it is a dd (ortho + meta), so I relabelled it. Mnova reported no J for it.
- The aromatic pattern is 1:1:2, i.e. four aromatic H on an *ortho*-disubstituted (or benzo-fused) ring, with two of them overlapping at 7.29. The 7.29 "t" is therefore probably two coincident 1H signals rather than a genuine 2H triplet; a 600 MHz run or a COSY would separate them. That is an inference from the integral ratio, not from resolved structure.
- The 2.67 singlet integrates to 3.4 H if the aromatic region is set to 4 H. A 3H methyl is the best whole-number fit, but 4 H (two coincident CH2, or a partly overlapping impurity such as DMSO at 2.71 in D2O) is not excluded by this spectrum alone. Multiplet integrals from GSD carry roughly 10% error here.
- No HDO peak and no other solvent fine structure, so I could not confirm the header solvent independently; the DSS singlet is consistent with D2O.
- I did not attempt to identify the compound; nothing in the data file names a structure, and integrals were left as relative values scaled to the aromatic count rather than to an assumed formula.

```json
{"peaks": [{"shift": 8.08, "range": [8.03, 8.12], "mult": "dd", "J": [7.8, 1.4], "integral": 1.0}, {"shift": 7.46, "range": [7.40, 7.50], "mult": "td", "J": [7.5, 1.5], "integral": 1.0}, {"shift": 7.29, "range": [7.21, 7.33], "mult": "t", "J": [7.6], "integral": 2.0}, {"shift": 2.67, "range": [2.60, 2.70], "mult": "s", "J": [], "integral": 3.0}]}
```