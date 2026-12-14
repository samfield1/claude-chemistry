## Processing

One pass of Advised Processing in MestReNova: FT with the acquisition-file defaults, automatic phase (ph0 +2.5, ph1 −0.6), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis. 500 MHz.

Two corrections to the automated run:

- **Solvent header is wrong.** `acqus` says D2O, but there is no HDO line at 4.79; instead there is a 1.8 Hz quintet at 2.50 (the CHD2 residual of DMSO-d6) and a water singlet at 3.33. Re-referenced to DMSO-d6 at 2.500 ppm, which puts the TMS singlet at −0.003 ppm — the two references agree to 3 ppb, so the axis is solid.
- **Integral scaling.** Mnova's "scale to 12 H" swept the solvent and water lines into the normalisation. I rescaled on the compound lines only (sum of the eight compound multiplets = 12 H), which gives 0.88–1.02 H for the six one-proton lines and 3.04 / 3.22 for the two methyls.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-184441/spectrum.png` (processed document in the same folder).

## What the spectrum says

The 9.60 singlet is **not** an aldehyde: an enal CHO would be a doublet (J ≈ 7.8) and would make the α-vinyl proton a dd, whereas 6.48 is a clean d (15.9). A sharp 1H singlet at 9.60 in DMSO-d6 is a phenolic OH. With the guaiacyl ABX ring (d 2.0 / dd 8.2, 2.0 / d 8.1), the 15.9 Hz *trans*-alkene pair, an aryl OMe at 3.81 and an ester OMe at 3.70, the data fit **methyl (E)-ferulate**, C11H12O4, 12 H. That is an inference from the spectrum, not from the file metadata.

## Peak table

| δ (ppm) | range (ppm) | mult | J (Hz) | integral | assignment |
|---|---|---|---|---|---|
| 9.60 | 9.63–9.59 | s | – | 1H (0.88) | ArOH |
| 7.56 | 7.59–7.52 | d | 15.9 | 1H (0.91) | H-β (CH=) |
| 7.32 | 7.34–7.30 | d | 2.0 | 1H (1.02) | H-2 |
| 7.12 | 7.15–7.09 | dd | 8.2, 2.0 | 1H (1.00) | H-6 |
| 6.79 | 6.81–6.75 | d | 8.1 | 1H (0.95) | H-5 |
| 6.48 | 6.51–6.44 | d | 15.9 | 1H (0.97) | H-α (=CH) |
| 3.81 | 3.83–3.79 | s | – | 3H (3.04) | ArOCH3 |
| 3.70 | 3.78–3.67 | s | – | 3H (3.22) | CO2CH3 |

Not from the compound, excluded from the integral sum: 3.33 (s, H2O), 2.50 (quint, 1.8 Hz, DMSO-d6), 0.00 (s, TMS), 1.23 (m, ~0.06 rel., grease/aliphatic impurity), 6.73 (~0.05 rel.) and 3.59 (~0.23 rel.) minor impurities — the 3.59 shoulder sits inside the 3.70 integration window and is why that methyl reads 3.2 rather than 3.0.

J reciprocity checks out: 15.9/15.9 for the alkene pair, 2.0/2.0 and 8.2/8.1 for the ring.

```json
{"peaks": [{"shift": 9.60, "range": [9.63, 9.59], "mult": "s", "J": [], "integral": 1.0}, {"shift": 7.56, "range": [7.59, 7.52], "mult": "d", "J": [15.9], "integral": 1.0}, {"shift": 7.32, "range": [7.34, 7.30], "mult": "d", "J": [2.0], "integral": 1.0}, {"shift": 7.12, "range": [7.15, 7.09], "mult": "dd", "J": [8.2, 2.0], "integral": 1.0}, {"shift": 6.79, "range": [6.81, 6.75], "mult": "d", "J": [8.1], "integral": 1.0}, {"shift": 6.48, "range": [6.51, 6.44], "mult": "d", "J": [15.9], "integral": 1.0}, {"shift": 3.81, "range": [3.83, 3.79], "mult": "s", "J": [], "integral": 3.0}, {"shift": 3.70, "range": [3.78, 3.67], "mult": "s", "J": [], "integral": 3.0}]}
```