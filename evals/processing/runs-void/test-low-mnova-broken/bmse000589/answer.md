**Processed** (one `nmr_process` call: Advised Processing → FT, autophase ph0 −1.5/ph1 0.1, full-auto Whittaker baseline, referenced to 0.00 ppm). 500 MHz, header solvent D2O. Note the check: no HDO line at 4.79 was found in the displayed window, and no other solvent fine structure was resolved — the axis reference rests on the 0.00 ppm singlet (TSP/DSS, as usual for BMRB metabolite data), which is self-consistent, so I made no corrective re-referencing call.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-174620/spectrum.png`
Mnova document: `.../processed.mnova`

Touch-ups I made to the automated table (Mnova skipped the multiplet fits and left everything as "m"):

- 7.586/7.554 is one AB doublet pair with its partner at 6.558/6.526. Each gap is 0.032 ppm = 16.0 Hz at 500 MHz, i.e. a **trans**-disubstituted alkene (or equivalent 3J ≈ 16 Hz pair). I merged each pair into a single `d, J = 16.0`.
- Integrals are relative (no structure given, so no scaling to an H count). Taking the smallest resolved line as 1 H gives the normalised column below; they are not clean integers, so this looks like a sample with more than one component (the 3.3–3.8 envelope is much too large for the olefinic/aromatic set).
- 2.507 is almost certainly residual DMSO-d6 / an impurity, not compound; 3.332 could be methanol or an overlapped CH. I left them in the table but flagged them.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (rel.) |
|---|---|---|---|---|
| 8.97 | 8.99–8.95 | s | – | 1.2 |
| 7.57 | 7.60–7.54 | d | 16.0 | 2.0 |
| 7.04 | 7.05–7.03 | m | – | 5.0 |
| 6.54 | 6.57–6.51 | d | 16.0 | 2.0 |
| 3.80 | 3.82–3.79 | m | – | 15.2 |
| 3.71 | 3.72–3.70 | m | – | 6.7 |
| 3.33 | 3.34–3.33 | s | – | 2.9 (likely MeOH/impurity) |
| 2.51 | 2.52–2.50 | s | – | 1.2 (solvent/impurity) |

What I verified: the processing, the ppm positions, and that the 0.032 ppm splittings equal 16.0 Hz. What I inferred: the pairing of the doublets, the impurity labels, and the normalisation factor. I did not assign a structure — give me the compound and I will scale integrals to the H count.

```json
{"peaks": [{"shift": 8.97, "range": [8.99, 8.95], "mult": "s", "J": [], "integral": 1.2}, {"shift": 7.57, "range": [7.60, 7.54], "mult": "d", "J": [16.0], "integral": 2.0}, {"shift": 7.04, "range": [7.05, 7.03], "mult": "m", "J": [], "integral": 5.0}, {"shift": 6.54, "range": [6.57, 6.51], "mult": "d", "J": [16.0], "integral": 2.0}, {"shift": 3.80, "range": [3.82, 3.79], "mult": "m", "J": [], "integral": 15.2}, {"shift": 3.71, "range": [3.72, 3.70], "mult": "m", "J": [], "integral": 6.7}, {"shift": 3.33, "range": [3.34, 3.33], "mult": "s", "J": [], "integral": 2.9}, {"shift": 2.51, "range": [2.52, 2.50], "mult": "s", "J": [], "integral": 1.2}]}
```