## Processing

Done in MestReNova from `./bmse000477/1H`: Advised Processing (exponential apodisation + zero-fill), FT, automatic phase (ph0 +1.1, ph1 −0.4), full-auto Whittaker baseline, then peak picking/multiplet analysis. 500 MHz (SFO1 499.842 MHz), 16k complex points, SW 14.01 ppm.

Two referencing issues, both resolved:

- **The acquisition header is wrong.** It says `SOLVENT = D2O`, but the residual solvent line at 7.26 ppm carries 13C satellites at ±104.5 Hz (J = 209 Hz) — that is CHCl3. Reprocessed as CDCl3.
- **TMS is present** (S/N ≈ 1370). On the CDCl3 reference it falls at −0.006 ppm, so the two references agree to 6 ppb. No manual shift applied. (My first corrective call double-counted the offset; the final numbers below are from the run with the solvent reference alone.)

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-192224/spectrum.png` (processed document in the same folder).

## One thing you should know before using the integrals

Mnova's automatic multiplet analysis collapsed everything from 1.61 to 0.71 ppm into a single 34-H block, which is useless as a table, so I integrated defined regions on the same FID myself and normalised to the olefinic CH at 5.35 ppm = 1.00 H. Shifts and multiplicities below are from the Mnova-processed spectrum; the region integrals are mine. I am stating that explicitly because it departs from the automated output.

The sample is a Δ5-3β-hydroxy sterol: 1H olefin at 5.35 (br d, J 5.2), 1H CH–O at 3.51 (W½ 17 Hz), two angular methyl singlets (1.00, 0.67), a 6.5 Hz methyl doublet at 0.915. Nothing else between 2.4 and 10 ppm (no second olefin, no acetate, no aromatics). The side-chain methyl cluster sits at 0.78–0.86 with both ~6.8 Hz doublet and ~7.4 Hz triplet lines, which fits a 24-ethyl sterol (β-sitosterol pattern) better than cholesterol, where C26/C27 appear at 0.86/0.87.

The integrals do **not** add up to one pure sterol: the total from 0.6 to 5.5 ppm is ~64 H against the olefinic CH as 1 H (46 H for cholesterol, 50 for sitosterol). There is also a second, smaller angular methyl singlet at 0.642 (~1 H worth). So this is a sterol mixture, probably with a saturated (stanol-type) component contributing aliphatic intensity and no olefin. I did not force the integrals onto any molecular formula.

## Peak table

| # | δ (ppm) | range (ppm) | mult | J (Hz) | integral (H, olefin = 1.00) |
|---|---------|-------------|------|--------|------------------------------|
| 1 | 5.35 | 5.44–5.26 | br d (W½ 9.6 Hz) | 5.2 | 1.00 |
| 2 | 3.51 | 3.63–3.40 | m (tdd-like, W½ 17 Hz) | – | 1.17 |
| 3 | 2.25 | 2.36–2.14 | m (2 overlapping ddd) | – | 2.29 |
| 4 | 1.99 | 2.08–1.90 | m | – | 2.42 |
| 5 | 1.83 | 1.90–1.70 | m | – | 3.65 |
| 6 | 1.64 | 1.70–1.58 | m (incl. OH) | – | 2.75 |
| 7 | 1.05–1.58 | 1.58–1.05 | m, unresolved envelope | – | 20.6 |
| 8 | 1.00 | 1.035–0.975 | s (angular CH3) | – | 5.4 (CH3 + overlapping CH) |
| 9 | 0.96 | 0.975–0.935 | m | – | 1.22 |
| 10 | 0.915 | 0.935–0.895 | d | 6.5 | 5.1 (CH3 + overlap) |
| 11 | 0.88 | 0.895–0.86 | m | – | 0.72 |
| 12 | 0.78–0.86 | 0.86–0.775 | overlapping d + t | 6.8, 7.4 | 11.9 |
| 13 | 0.74 | 0.775–0.70 | m | – | 1.05 |
| 14 | 0.673 | 0.700–0.655 | s (angular CH3) | – | 3.36 |
| 15 | 0.642 | 0.655–0.615 | s (minor component) | – | 0.99 |

Not compound peaks, excluded: 7.26 (residual CHCl3, satellite-confirmed), −0.006 (TMS).

Caveats worth one line each: lines 8, 10 and 12 are methyl signals sitting on the ring-CH envelope, so their integrals exceed 3 H and cannot be cleanly separated without deconvolution; line 6 contains the exchangeable OH; the 1.05–1.58 envelope is reported as a block because no automated or manual region split there is defensible at 500 MHz.

```json
{"peaks": [
  {"shift": 5.35, "range": [5.26, 5.44], "mult": "d", "J": [5.2], "integral": 1.00},
  {"shift": 3.51, "range": [3.40, 3.63], "mult": "m", "J": [], "integral": 1.17},
  {"shift": 2.25, "range": [2.14, 2.36], "mult": "m", "J": [], "integral": 2.29},
  {"shift": 1.99, "range": [1.90, 2.08], "mult": "m", "J": [], "integral": 2.42},
  {"shift": 1.83, "range": [1.70, 1.90], "mult": "m", "J": [], "integral": 3.65},
  {"shift": 1.64, "range": [1.58, 1.70], "mult": "m", "J": [], "integral": 2.75},
  {"shift": 1.32, "range": [1.05, 1.58], "mult": "m", "J": [], "integral": 20.6},
  {"shift": 1.00, "range": [0.975, 1.035], "mult": "s", "J": [], "integral": 5.4},
  {"shift": 0.96, "range": [0.935, 0.975], "mult": "m", "J": [], "integral": 1.22},
  {"shift": 0.915, "range": [0.895, 0.935], "mult": "d", "J": [6.5], "integral": 5.1},
  {"shift": 0.88, "range": [0.86, 0.895], "mult": "m", "J": [], "integral": 0.72},
  {"shift": 0.82, "range": [0.775, 0.86], "mult": "m", "J": [6.8, 7.4], "integral": 11.9},
  {"shift": 0.74, "range": [0.70, 0.775], "mult": "m", "J": [], "integral": 1.05},
  {"shift": 0.673, "range": [0.655, 0.700], "mult": "s", "J": [], "integral": 3.36},
  {"shift": 0.642, "range": [0.615, 0.655], "mult": "s", "J": [], "integral": 0.99}
]}
```