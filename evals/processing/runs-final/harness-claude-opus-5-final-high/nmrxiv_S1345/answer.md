## Processing

One pass through MestReNova on `./nmrxiv_S1345/1H` (Bruker, 600 MHz, D2O):

- Advised Processing (window + FT + zero-fill), automatic phase (ph0 1.3, ph1 0.1), full‑auto Whittaker baseline.
- Referencing: Mnova's own "reference by solvent" locked a line at 4.464 → 4.790, which left the big HDO resonance at 4.873. I re-referenced so that the HDO line itself is 4.790 ppm (−0.083 ppm applied to the axis and all tables). The solvent check then reads D2O confirmed, HDO at 4.79. There is no DSS/TSP singlet in this sample, so the absolute axis rests on HDO alone and is good to roughly ±0.05 ppm (HDO drifts with temperature).

Spectrum (plot): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-213256/spectrum.png`
Processed document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-213256/processed.mnova` (note: it carries Mnova's own solvent reference, not my −0.083 ppm correction)

## Peak table

Integrals are relative (no structure was given, so they cannot be scaled to an H count); I normalised the 5.94 signal to 1.00.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (rel.) |
|---|---|---|---|---|
| 5.94 | 5.95–5.92 | d | 1.6 | 1.00 |
| 4.92 | 4.95–4.89 | dd | 10.7, 5.1 | 1.06 |
| 4.79 | 4.86–4.72 | — | — | — (HDO, solvent — excluded) |
| 4.71 | 4.71–4.70 | m | — | 2.9 |
| 4.65 | 4.66–4.63 | s (narrow, unresolved) | — | 3.0 |
| 2.78 | 2.83–2.74 | m (broad; Mnova labelled "s") | — | 4.6 |

Notes on the touch-ups and what to distrust:

- The 4.71 and 4.65 lines sit on the foot of the HDO resonance. They are almost certainly compound signals, but their integrals and lineshapes are the least reliable numbers in the table: the water tail plus the automatic baseline there can move them by tens of percent, and any multiplet structure is buried. Mnova itself declined to fit 4.71.
- 2.78 is 54 Hz wide (0.09 ppm), so "s" is the wrong label; it is an unresolved multiplet or two overlapping signals. Its integral (≈4.6 relative) does not fall on a clean small-integer ratio — consistent with either overlap or baseline error at the edge of a broad line.
- No signals were found downfield of 6.0 ppm or upfield of 2.7 ppm, so no aromatic/formyl region and no aliphatic envelope. If you expected either, re-check the acquisition window and the first-point/digital-filter handling before trusting that absence.
- Give me the structure (SMILES) and I will rescale the integrals to the proton count, which would also settle whether 2.78 is 4H, 5H or two overlapping groups.

```json
{"peaks": [{"shift": 5.94, "range": [5.92, 5.95], "mult": "d", "J": [1.6], "integral": 1.0}, {"shift": 4.92, "range": [4.89, 4.95], "mult": "dd", "J": [10.7, 5.1], "integral": 1.06}, {"shift": 4.71, "range": [4.70, 4.71], "mult": "m", "J": [], "integral": 2.9}, {"shift": 4.65, "range": [4.63, 4.66], "mult": "s", "J": [], "integral": 3.0}, {"shift": 2.78, "range": [2.74, 2.83], "mult": "m", "J": [], "integral": 4.6}]}
```