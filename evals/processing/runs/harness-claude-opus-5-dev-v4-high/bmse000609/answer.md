## Processing

One pass in MestReNova: Advised Processing (FT with the acqus group delay, exponential window, auto zero-fill), automatic phase (ph0 +2.5, ph1 −0.6), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis. The plot is at `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-171631/spectrum.png` (processed document alongside it).

**One correction was needed.** The acqus header says D2O, but there is no HDO line at 4.79; instead there is a 1.8 Hz quintet at 2.50 (CHD2 of DMSO-d5) and a broad singlet at 3.33 (water in DMSO). The fine structure outranks the header, so I re-referenced on DMSO-d6 (2.507 → 2.500 ppm; a 7 ppb shift, so the peak list barely moves).

**Integral scaling.** Mnova normalised over all 13 picked signals, including solvent and water, so its numbers are ~0.75 per proton. I rescaled on the four isolated one-proton lines (7.56, 7.32, 7.12, 6.48) and rounded to whole H.

The data are consistent with methyl (E)-ferulate, C11H12O4: an AB pair at J = 15.9 Hz (trans alkene), a 1,2,4-trisubstituted ring (d 2.0 / dd 8.2, 2.0 / d 8.1), two 3H singlets (ArOMe 3.81, CO2Me 3.70), and a phenol OH at 9.60 that is only visible because the solvent is DMSO. I did not confirm the identity independently — it is an inference from this spectrum alone.

## Peak table

1H NMR (500 MHz, DMSO-d6)

| δ (ppm) | range (ppm) | mult | J (Hz) | integral |
|---|---|---|---|---|
| 9.60 | 9.62–9.59 | s (br, OH) | – | 1H |
| 7.56 | 7.59–7.52 | d | 15.9 | 1H |
| 7.32 | 7.34–7.30 | d | 2.0 | 1H |
| 7.12 | 7.15–7.09 | dd | 8.2, 2.0 | 1H |
| 6.79 | 6.81–6.75 | d | 8.1 | 1H |
| 6.48 | 6.51–6.44 | d | 15.9 | 1H |
| 3.81 | 3.83–3.79 | s | – | 3H |
| 3.70 | 3.78–3.67 | s | – | 3H |

J values reciprocate: 15.9 Hz across the two alkene doublets, 8.1/8.2 Hz between H-5 and H-6, 2.0 Hz between H-2 and H-6.

Excluded from the compound list: 3.33 (H2O), 2.50 (DMSO-d5), 1.23 (0.06H, grease/aliphatic impurity), and two minor signals Mnova picked but could not fit — 6.73 (0.05H) and 3.59 (0.23H, a shoulder on the ester methyl, which is why that line integrates slightly high before rounding).

```json
{"peaks": [{"shift": 9.60, "range": [9.59, 9.62], "mult": "s", "J": [], "integral": 1.0}, {"shift": 7.56, "range": [7.52, 7.59], "mult": "d", "J": [15.9], "integral": 1.0}, {"shift": 7.32, "range": [7.30, 7.34], "mult": "d", "J": [2.0], "integral": 1.0}, {"shift": 7.12, "range": [7.09, 7.15], "mult": "dd", "J": [8.2, 2.0], "integral": 1.0}, {"shift": 6.79, "range": [6.75, 6.81], "mult": "d", "J": [8.1], "integral": 1.0}, {"shift": 6.48, "range": [6.44, 6.51], "mult": "d", "J": [15.9], "integral": 1.0}, {"shift": 3.81, "range": [3.79, 3.83], "mult": "s", "J": [], "integral": 3.0}, {"shift": 3.70, "range": [3.67, 3.78], "mult": "s", "J": [], "integral": 3.0}]}
```