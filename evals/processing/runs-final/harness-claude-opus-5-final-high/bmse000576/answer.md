## Processing

One pass in MestReNova (Advised Processing → autophase → Whittaker auto baseline → GSD peak pick + automatic multiplets): 500 MHz (SFO1 499.842 MHz), 32k points, SW 14.01 ppm, NS 4.

**Solvent/reference check, resolved:** the tool flagged that the D2O residual at 4.79 was missing. The acquisition parameters explain it — `PULPROG = zgpr` (1D with f1 presaturation) with O1 = 2349.75 Hz = 4.70 ppm, i.e. the water line is deliberately saturated. The header solvent (D2O) is correct, so no re-processing was needed. One caveat: there is **no DSS/TSP line** (max signal between −1 and +0.3 ppm is 0.3σ), so the ppm axis rests on the spectrometer carrier calibration (SR = 0); absolute shifts carry roughly ±0.02 ppm of systematic uncertainty. Relative shifts are solid.

**Spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-195748/spectrum.png` (processed document `processed.mnova` in the same folder).

## Peak table

All five compound resonances are single lines with FWHM 1.3–1.6 Hz (measured on the processed spectrum); no coupling is resolved, so there are no J values to report.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (rel.) |
|---|---|---|---|---|
| 9.38 | 9.40–9.35 | s | – | 1.00 |
| 7.24 | 7.27–7.19 | s | – | 2.41 |
| 3.83 | 3.86–3.77 | s | – | 7.79 |
| 3.37 | 3.40–3.33 | s | – | 1.21 |
| 2.53 | 2.56–2.51 | s | – | 3.70 |

Notes on the integrals (verified, not assumed): Mnova's areas and an independent region-sum agree to within 2% except at 2.53, where a small impurity cluster at 2.50–2.51 sits on the foot of the peak. Since no structure was given, integrals are relative and I normalised to the 9.38 singlet. The set is close to **1 : 2 : 6 : 1 : 3** (best fit when 3.83 is set to 6H: 0.76, 1.84, 6.00, 0.93, 2.85) — a symmetric pattern such as 2 × ArH plus 2 × OCH3 would fit, but with presaturation and only 4 scans the integrals are not quantitative, and the downfield 9.38 line in particular is likely under-integrated (long T1, partial saturation transfer). Do not use these ratios for purity.

Minor lines not assigned to the main component, each <1% of the 3.83 peak: 3.98, 3.79, 3.77, 3.69, 2.66, 2.51 (three lines, ~1.8 Hz spacing), 2.40, 1.23.

```json
{"peaks": [{"shift": 9.38, "range": [9.35, 9.40], "mult": "s", "J": [], "integral": 1.00},
           {"shift": 7.24, "range": [7.19, 7.27], "mult": "s", "J": [], "integral": 2.41},
           {"shift": 3.83, "range": [3.77, 3.86], "mult": "s", "J": [], "integral": 7.79},
           {"shift": 3.37, "range": [3.33, 3.40], "mult": "s", "J": [], "integral": 1.21},
           {"shift": 2.53, "range": [2.51, 2.56], "mult": "s", "J": [], "integral": 3.70}]}
```