## Processing

One pass in MestReNova: Advised Processing (exponential apodization + zero-fill, FT), automatic phase (ph0 −3.4, ph1 +0.2), full-auto Whittaker baseline, then reference by solvent, GSD peak picking and automatic multiplet analysis.

Spectrum (plot): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-194828/spectrum.png`
Processed document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-194828/processed.mnova`

**One correction was needed, on the solvent.** `acqus` says `SOLVENT= D2O` and `PULPROG= zgpr` with the carrier at 4.70 ppm (a water-presat setup), but the spectrum shows a strong singlet at 7.26 flanked by 13C satellites at ±104.5 Hz (¹J_CH = 209 Hz) — that is chloroform, not an aromatic CH (aromatic ¹J_CH ≈ 158 Hz). Fine structure outranks the header, so I re-referenced on CHCl₃ = 7.260. The internal standard at 0.00 then lands at −0.002 ppm (TMS), i.e. the two independent references agree to 0.002 ppm. Axis is solid.

## Peak table (400 MHz, CDCl₃)

Integrals are relative, normalized to the 5.32 singlet = 1.00 (no structure given, so I cannot scale to an H count).

| δ (ppm) | range (ppm) | mult | J (Hz) | integral |
|---|---|---|---|---|
| 7.33 | 7.39–7.28 | m | – | 0.88 |
| 7.24 | 7.28–7.19 | m | – | 0.95 (contains residual CHCl₃) |
| 5.32 | 5.34–5.28 | s | – | 1.00 |
| 3.72 | 3.74–3.68 | m | – | 0.99 |

Not compound lines, excluded above: 7.260 (s, residual CHCl₃, with its 13C satellites at 7.52 and 7.00); 1.63 (br, H₂O in CDCl₃, 0.03); 0.00 (s, TMS, large).

Notes on what I changed from the automated output:
- Mnova fitted the 7.33 envelope as a "dtd, J = 1.6, 7.4, 16.0 Hz". A 16 Hz coupling inside a 0.1 ppm aromatic envelope is a GSD deconvolution artifact, not a real J. Nothing in the aromatic region is first-order resolved at 400 MHz here, so both aromatic signals are honestly "m" and I report no J. No multiplet in this spectrum gives a measurable J.
- The 7.19–7.28 integral is unusable as a compound number because residual CHCl₃ sits on top of it at 7.260. If you need the aromatic count, re-run in a different solvent or deconvolute the 7.26 line out.
- The 3.72 signal spans only ~24 Hz; it is consistent with a narrow multiplet (or an unresolved singlet plus shoulder), not a clean q or t.

Caveat worth raising: with the compound signals at 1.8 : 1 : 1 and sitting at 7.2–7.4 / 5.32 / 3.72, this spectrum is also compatible with a dilute or blank sample whose lines are CHCl₃ (7.26), CH₂Cl₂ (5.30), dioxane or 1,2-dichloroethane (3.71–3.73) and water (1.63), plus TMS. If you tell me the intended structure I will scale the integrals to the H count and say whether it fits.

```json
{"peaks": [{"shift": 7.33, "range": [7.39, 7.28], "mult": "m", "J": [], "integral": 0.88}, {"shift": 7.24, "range": [7.28, 7.19], "mult": "m", "J": [], "integral": 0.95}, {"shift": 5.32, "range": [5.34, 5.28], "mult": "s", "J": [], "integral": 1.0}, {"shift": 3.72, "range": [3.74, 3.68], "mult": "m", "J": [], "integral": 0.99}]}
```