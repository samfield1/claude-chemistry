## Processing

One pass in MestReNova: Advised Processing (apodisation, zero-fill, FT), automatic phase (ph0 −1.2°, ph1 0.0°), full-auto Whittaker baseline, then referencing.

Reference checks both agree, so the axis is trustworthy:
- Residual CHCl₃ identified by its ¹³C satellites (±104.5 Hz, ¹J = 209 Hz) → set to 7.260 ppm; implied offset −0.000.
- Sharp singlet at −0.009 ppm (S/N 784) = TMS, implying an offset of −0.009 ppm. Consistent with the solvent reading, so no corrective re-referencing was applied.
- Solvent: CDCl₃ confirmed from the fine structure, matching the header. 500 MHz.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-194100/spectrum.png`
Processed document (open to inspect/adjust by hand): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-194100/processed.mnova`

## Peak table

All intensity is between 0.99 and 2.07 ppm — a purely aliphatic envelope, no olefinic, aromatic, heteroatom-adjacent or exchangeable signals anywhere else in the window. Relative integrals total 16.9; the nearest clean ratio is 2:2:4:1:6:3 (18 H), given in the last column.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (rel.) | nearest H |
|---|---|---|---|---|---|
| 2.02 | 2.07–1.95 | m (ddt-like, 1.8, 9.2, 12.8) | 12.8, 9.2, 1.8 | 1.82 | 2 |
| 1.65 | 1.72–1.59 | m | – | 2.04 | 2 |
| 1.49 | 1.55–1.44 | m | – | 3.58 | 4 |
| 1.40 | 1.44–1.34 | m | – | 0.84 | 1 |
| 1.23 | 1.27–1.17 | m | – | 5.77 | 6 |
| 1.05 | 1.08–0.99 | m | – | 2.81 | 3 |

Touch-ups I made to Mnova's automatic output, and why:
- 1.23 and 1.05 were labelled "d" with J = 2.3 and 2.0 Hz. Those splittings are smaller than the linewidth of the envelope and are GSD artefacts of overlapped lines; both regions are 0.08–0.10 ppm wide (40–50 Hz at 500 MHz), far too broad for a real 2 Hz doublet. Reported as multiplets.
- 2.02 integrates to 2 H, so the extracted ddt (12.8, 9.2, 1.8 Hz) cannot belong to a single proton; the J values are plausible as a geminal + vicinal set for one ring/chain CH₂ proton, but the region contains more than one proton, so I list it as a multiplet and quote the J values as indicative only.
- Removed from the compound list: CHCl₃ at 7.26 and TMS at −0.01.

Not checked: I have no structure for this dataset, so the 18 H normalisation is an inference from the integral ratios, not an assignment. If you tell me the compound (or its SMILES) I will rescale the integrals to the true H count and assign the multiplets.

```json
{"peaks": [{"shift": 2.02, "range": [1.95, 2.07], "mult": "m", "J": [12.8, 9.2, 1.8], "integral": 2.0}, {"shift": 1.65, "range": [1.59, 1.72], "mult": "m", "J": [], "integral": 2.0}, {"shift": 1.49, "range": [1.44, 1.55], "mult": "m", "J": [], "integral": 4.0}, {"shift": 1.40, "range": [1.34, 1.44], "mult": "m", "J": [], "integral": 1.0}, {"shift": 1.23, "range": [1.17, 1.27], "mult": "m", "J": [], "integral": 6.0}, {"shift": 1.05, "range": [0.99, 1.08], "mult": "m", "J": [], "integral": 3.0}]}
```