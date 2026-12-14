## Processing

One pass in MestReNova on `./bmse000312/1H`: Advised Processing (group delay, FT, window), automatic phase (ph0 0.8, ph1 ~0), full-auto Whittaker baseline, then referencing.

Plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-164709/spectrum.png`
Processed document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-164709/processed.mnova`

**Referencing decision.** Header solvent D2O is confirmed by the strong HDO line at 4.59 ppm. There is a sharp singlet (S/N 423) near 0 ppm whose companion multiplets at 2.91, 1.75 and 0.63 ppm identify it as DSS, not grease or TMS. HDO drifts with temperature, so I referenced the DSS singlet to exactly 0.000 ppm (a −0.061 ppm shift of the axis). DSS's own lines at 2.91, 1.75 and 0.63 are **not** compound signals and are excluded from the table below.

## Peak table

Integrals are relative only (no structure given, so they are not scaled to an H count); I have normalised them to the 4.17 singlet = 1.00. The 1.66–1.57 region came back from the automatic analysis as three separate "singlets"; the line positions are 7–13 Hz apart on a common envelope, so I report it as one multiplet.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (rel.) |
|---|---|---|---|---|
| 5.50 | 5.53–5.46 | d | 4.2 | 1.31 |
| 4.17 | 4.19–4.15 | s | – | 1.00 |
| 1.61 | 1.66–1.57 | m | – | 6.27 |
| 1.52 | 1.55–1.48 | s (br) | – | 5.72 |
| 1.24 | 1.27–1.21 | d | 4.8 | 0.60 |

Notes, separating measurement from inference:
- Verified: shifts, ranges, line positions and integrals are Mnova's, from the processed data.
- Inferred/flagged: the 4.2 and 4.8 Hz "doublets" at 5.50 and 1.24 are small splittings close to the digital/linewidth limit here; they could equally be two unresolved singlets from distinct species. Worth re-examining with a resolution-enhanced window.
- The 1.48–1.66 envelope carries ~80% of the non-standard intensity and sits exactly where DSS's middle CH2 (1.75) and aliphatic impurities appear; it is broad and poorly resolved. Treat its integral as an upper bound.
- Give me the structure (SMILES) and I will re-scale all integrals to the proton count and assign them.

```json
{"peaks": [{"shift": 5.50, "range": [5.46, 5.53], "mult": "d", "J": [4.2], "integral": 1.31}, {"shift": 4.17, "range": [4.15, 4.19], "mult": "s", "J": [], "integral": 1.00}, {"shift": 1.61, "range": [1.57, 1.66], "mult": "m", "J": [], "integral": 6.27}, {"shift": 1.52, "range": [1.48, 1.55], "mult": "s", "J": [], "integral": 5.72}, {"shift": 1.24, "range": [1.21, 1.27], "mult": "d", "J": [4.8], "integral": 0.60}]}
```