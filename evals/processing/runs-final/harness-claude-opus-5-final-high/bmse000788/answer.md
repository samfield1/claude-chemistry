## Processing

One pass through MestReNova on `./bmse000788/1H`:

- Advised Processing (exponential apodization, zero-fill, FT) → automatic phase (ph0 −3.1, ph1 +1.1) → full-auto Whittaker baseline → GSD peak picking + automatic multiplet analysis.
- 500 MHz (SFO1 499.8423), D2O, `zgcppr` (composite-pulse water presaturation at O1 = 4.70 ppm), 32 scans, d1 = 2 s, AQ = 1.5 s, 298 K.
- Referencing: the sharp singlet at 0 ppm is the internal standard; its CH2 lines at 2.91/1.75/0.63 identify it as **DSS**, so the axis is set on DSS = 0.000 ppm rather than on HDO (HDO drifts with temperature; it lands at 4.83 here). That moved the axis +0.035 ppm from Mnova's solvent reference.

Spectrum (plot): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-203058/spectrum.png`
Processed document: `.../1H-mnova-203058/processed.mnova` (carries Mnova's solvent reference, not the DSS re-reference above).

I did one independent check of the automated integrals and line positions with nmrglue (crude phase/baseline, used only for ratios and line spacings). It reproduced the Mnova areas: 1.93 : 3.78 : 1.00 vs Mnova 1.96 : 3.98 : 1.00.

## Peak table

Integrals are **relative** (no structure given, so I cannot scale to an H count). Normalized to the 2.08 multiplet = 1.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (rel.) |
|---|---|---|---|---|
| 3.87 | 3.95–3.79 | t | 4.5 | 2.0 |
| 2.96 | 3.08–2.86 | m (two overlapping multiplets, app. J ≈ 7–8) | – | 4.0 |
| 2.08 | 2.16–2.01 | m, app. quint | ≈7.7 | 1.0 |

Not the compound, excluded from the table above:

- 0.00 (s, 9H) and 0.63 / 1.75 (m, 2H each) — DSS internal standard. Its third CH2 (2.91, t) sits under the 2.96 multiplet but contributes only ~2% of that area, so the 4.0 integral is essentially all compound.
- 4.83 — HDO, presaturated. Anything of the compound between about 4.7 and 4.9 ppm is suppressed and invisible here.

Notes on what I measured vs what the software said:

- The 3.87 line spacings are 4.46 and 4.45 Hz from the resolved maxima (digital resolution 0.099 Hz/pt), so J = 4.5 Hz. Mnova's GSD fit printed 4.8 Hz; I prefer the direct spacings.
- Mnova labelled the 2.96 envelope "qd, J = 6.8, 11.1". The line list (1494.8, 1488.3, 1480.8, 1478.0, 1473.2, 1469.7, 1461.4 Hz) is not consistent with a single qd; it is two overlapping multiplets of ~7–8 Hz spacing, partly second-order. I report it as m rather than invent J values.
- The 2.08 signal is a symmetric 7-line pattern (0, ±3.1, ±7.6, ±15.7 Hz from its centre), close to a quintet with J ≈ 7.7 Hz but with extra inner lines, so "app. quint" is the honest label.
- The 2 : 4 : 1 ratio is not a relaxation artifact: recycle time is 3.5 s, which would bias a long-T1 proton by 10–20%, not 50%. Give me the structure and I will rescale the integrals to absolute H counts and finish the multiplicity assignments.

```json
{"peaks": [{"shift": 3.87, "range": [3.79, 3.95], "mult": "t", "J": [4.5], "integral": 2.0}, {"shift": 2.96, "range": [2.86, 3.08], "mult": "m", "J": [], "integral": 4.0}, {"shift": 2.08, "range": [2.01, 2.16], "mult": "quint", "J": [7.7], "integral": 1.0}]}
```