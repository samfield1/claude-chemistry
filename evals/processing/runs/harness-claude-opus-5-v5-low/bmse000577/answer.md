**Spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-183528/spectrum.png` (500 MHz, D2O, DSS as internal reference at 0.000 ppm).

Processing: Mnova Advised Processing (FT + window), automatic phase (ph0 −1.4, ph1 +0.1), full-auto Whittaker baseline, referenced to the DSS singlet (satellite-confirmed by its CH2 lines at 2.91/1.75/0.63), then GSD peak picking and automatic multiplet analysis.

Table (integrals relative, normalised to the 7.78 one-proton multiplet; no structure was supplied so they are not scaled to an H count):

| δ (ppm) | range | mult | J (Hz) | integral |
|---|---|---|---|---|
| 8.49 | 8.54–8.44 | m (2 overlapping d) | – | 2.0 |
| 7.78 | 7.81–7.75 | dt | 8.0, 2.0 | 1.0 |
| 7.51 | 7.54–7.47 | ddd | 8.0, 5.0, 0.9 | 1.0 |

Notes, separating observation from inference:
- The 8.49/7.78/7.51 set is a 3-substituted pyridine (H2+H6 coincident at 8.49, H4 dt, H5 ddd with the 0.9 Hz long-range coupling). That is read off the couplings, not from a database.
- 4.83 is residual HDO, not a compound signal.
- 2.91, 1.75 and 0.63 are DSS; the broad 2.61 (int 13) and 1.94 (int 2.4) regions sit on the DSS envelope and should be treated as reference/impurity, not analyte, unless your sample contains an aliphatic component. Give me the SMILES and I will rescale the integrals and settle that region.

```json
{"peaks": [{"shift": 8.49, "range": [8.44, 8.54], "mult": "m", "J": [], "integral": 2.0}, {"shift": 7.78, "range": [7.75, 7.81], "mult": "dt", "J": [8.0, 2.0], "integral": 1.0}, {"shift": 7.51, "range": [7.47, 7.54], "mult": "ddd", "J": [8.0, 5.0, 0.9], "integral": 1.0}]}
```