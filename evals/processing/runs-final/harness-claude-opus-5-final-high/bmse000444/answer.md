## Processing

One pass in MestReNova on `./bmse000444/1H`: Advised Processing (FT, window, zero-fill), automatic phase (ph0 +0.9°, ph1 0.0°), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis.

Referencing: the header solvent (D2O) is confirmed by the strong HDO line at 4.54 ppm. There is a sharp singlet at 0.137 ppm with S/N 354, and the satellite CH2 lines at 2.91 and 0.63 ppm identify it as DSS, not grease or TMS. Since HDO drifts with temperature, the axis was set on the DSS singlet = 0.000 ppm (−0.137 ppm shift applied). That is the correction I accepted; nothing else was touched.

Plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-191531/spectrum.png`
Processed document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-191531/processed.mnova` (this file carries Mnova's HDO reference, not the DSS re-reference above).

## Peak table (500 MHz, D2O, DSS = 0.00 ppm)

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (rel.) |
|---|---|---|---|---|
| 7.04 | 7.06–7.02 | d | 1.8 | 1.00 (1H) |
| 6.90 | 6.94–6.86 | m | — | 1.78 (2H) |
| 3.87 | 3.90–3.83 | s | — | 3.65 (3H) |

Not the compound, removed from the list: 4.54 (HDO, which Mnova had listed as a compound multiplet), and 2.91 / 1.75 / 0.63 / 0.00 (DSS).

What I verified versus what I inferred:
- Verified by the software: shifts, the 1.8 Hz doublet splitting, the integral ratios, the solvent and internal-standard identification.
- Inferred: the H assignments in parentheses. Integrals are relative (no structure supplied, so no scaling to an H count). Normalised to the 7.04 doublet the ratio is 1.00 : 1.78 : 3.65, i.e. 1 : 2 : 3 with the methyl singlet reading ~20% high — typical of auto-baseline under an intense narrow singlet, and worth re-integrating by hand if you need quantitation. The 3.87 singlet could also hide a second, minor OMe line (range is 0.07 ppm wide); check the expansion.
- The pattern — one proton with meta coupling only (1.8 Hz), two more protons at 6.90 (an 8 Hz doublet plus a dd overlapping), and a 3H singlet at 3.87 — is a 1,2,4-trisubstituted benzene with an aryl-OMe, i.e. a guaiacyl-type ring. Mnova did not resolve the 6.90 envelope into its d and dd, so I have not quoted J values for it; deconvolution or a higher-field expansion would give them. I am not naming the compound from three lines.

```json
{"peaks": [{"shift": 7.04, "range": [7.02, 7.06], "mult": "d", "J": [1.8], "integral": 1.0}, {"shift": 6.90, "range": [6.86, 6.94], "mult": "m", "J": [], "integral": 1.78}, {"shift": 3.87, "range": [3.83, 3.90], "mult": "s", "J": [], "integral": 3.65}]}
```