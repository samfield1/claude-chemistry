## Processing

One pass through MestReNova (Advised Processing → FT, autophase ph0 −5.2/ph1 2.4, full-auto Whittaker baseline), then one corrective re-reference. Acquisition from `acqus`: 499.84 MHz, D2O, `zgcppr` (presaturation, carrier at 4.700 ppm on the uncalibrated axis), TE 298 K, NS 16, TD 19478, SW 6493 Hz.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-180437/spectrum.png`
Mnova document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-180437/processed.mnova`

**The automatic referencing was wrong and I corrected it.** Checked, not assumed:

- The line the routine took for HDO (its 4.79) is a clean 1:2:1 triplet, J = 4.5 Hz, FWHM 2.4 Hz — a compound CH, not water. Water is presaturated; all that sits at the carrier is a 1-point spike plus a broad saturated residual.
- There is a genuine sharp singlet (FWHM 2.2 Hz, same as the compound lines) 0.28 ppm below the first-pass zero, with 2H multiplets at the DSS CH2 positions (0.63, 1.75, 2.91 after correction). Mnova's own check then confirmed DSS from those CH2 lines.
- Referencing that singlet to 0.000 moves the axis **+0.281 ppm**. HDO then lands at 5.05, i.e. this sample's water is well downfield of the 4.79 the auto-routine forced it to — which is exactly why the first pass was 0.28 ppm low on everything.

Mnova's multiplet analysis was skipped on every signal, so the multiplicities and J below are mine, measured from GSD line positions (in Hz) in the corrected spectrum.

## Peak table

1H NMR (500 MHz, D2O, DSS = 0.00 ppm)

| δ (ppm) | range | mult | J (Hz) | integral |
|---|---|---|---|---|
| 7.46–7.35 | 7.46–7.35 | m | – | 5H |
| 5.06 | 5.08–5.05 | t | 4.5 | 1H |
| 4.19 | 4.22–4.17 | dd | 10.2, 7.5 | 1H |
| 4.01–3.93 | 4.01–3.93 | m | ~6.8 app. | 2H |
| 3.83 | 3.85–3.81 | m (br) | – | 1H |
| 3.70 | 3.73–3.67 | m (br) | ~3.5 app. | 1H |
| 2.69 | 2.71–2.68 | s | – | 3H |
| 2.43–2.26 | 2.43–2.26 | m | – | 2H |
| 2.16–2.07 | 2.16–2.07 | m | – | 3H |
| 2.03–1.90 | 2.03–1.90 | m | – | 2H |
| 1.56 | 1.60–1.53 | m | – | 1H |

Integrals sum to 22 H (Mnova's raw values: 4.87, 0.80, 1.08, 2.15, 1.03, 1.07, 2.96, 2.29, 3.15, 2.19, 1.04). The 5.06 triplet reads 0.80 rather than 1.00 because it is ~0.2 ppm from the presaturation carrier and sits on the suppression baseline distortion — I rounded it to 1H.

Not compound signals, kept out of the table: 5.05 (HDO), 2.86 / 1.75 / 0.63 / 0.00 (DSS, 0.3H-scale — DSS is present at only ~0.5 mol% of the analyte here), and a 0.09H singlet at 2.75 (impurity).

Inferred, not verified: the shift pattern — 5H at 7.40, a 1H triplet at 5.06 (J = 4.5), NCH3 singlet at 2.69, five H between 3.7 and 4.2, an 8H envelope at 1.5–2.4, 22 non-exchangeable H — is atropine (tropine tropate). I used that SMILES only to scale the integrals to an H count; it does not affect the shifts, J values or the referencing. The relative integrals stand on their own (NCH3 = 3H).

```json
{"peaks": [{"shift": 7.405, "range": [7.35, 7.46], "mult": "m", "J": [], "integral": 5.0}, {"shift": 5.06, "range": [5.05, 5.08], "mult": "t", "J": [4.5], "integral": 1.0}, {"shift": 4.19, "range": [4.17, 4.22], "mult": "dd", "J": [10.2, 7.5], "integral": 1.0}, {"shift": 3.965, "range": [3.93, 4.01], "mult": "m", "J": [], "integral": 2.0}, {"shift": 3.83, "range": [3.81, 3.85], "mult": "m", "J": [], "integral": 1.0}, {"shift": 3.70, "range": [3.67, 3.73], "mult": "m", "J": [], "integral": 1.0}, {"shift": 2.69, "range": [2.68, 2.71], "mult": "s", "J": [], "integral": 3.0}, {"shift": 2.35, "range": [2.26, 2.43], "mult": "m", "J": [], "integral": 2.0}, {"shift": 2.11, "range": [2.07, 2.16], "mult": "m", "J": [], "integral": 3.0}, {"shift": 1.95, "range": [1.90, 2.03], "mult": "m", "J": [], "integral": 2.0}, {"shift": 1.56, "range": [1.53, 1.60], "mult": "m", "J": [], "integral": 1.0}]}
```