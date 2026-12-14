## Processing

One pass in MestReNova (Advised Processing → FT with the advised window/zero-fill, automatic phase, full-auto Whittaker baseline, GSD peak picking + automatic multiplet analysis), then one referencing correction.

What I checked and decided:

- **Acquisition (read from `acqus`):** 499.84 MHz 1H, `zgpr` (1D with f1 presaturation), O1 = 2349.75 Hz = 4.70 ppm, NS = 4, SW = 14.0 ppm, TD = 32768, 300 K, solvent `D2O`.
- **Solvent flag resolved:** the tool warned that the HDO line at 4.79 is missing. That is expected here — the pulse program is a presaturation experiment with the carrier on the water line. The header (D2O) is right; I did not override it.
- **Referencing:** a sharp, intense singlet (S/N ≈ 690) sat at +0.051 ppm. For a D2O sample of this type that line is the internal standard (DSS/TMS at 0.000). I re-referenced it to 0.000, which moved the whole axis −0.051 ppm. All shifts below are on the corrected axis.
- **Phase/baseline:** autophase converged with small corrections (ph0 −1.3°, ph1 0.1°); auto Whittaker baseline, no manual touch-up needed.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-193955/spectrum.png` (processed document `processed.mnova` in the same folder; note it carries Mnova's solvent reference, so re-apply the −0.051 ppm shift if you reopen it).

## Peak table

All compound signals are aromatic; nothing is left in the aliphatic window except the standard and two trace lines. Integrals are **relative** (no structure was given, so they are not scaled to an H count).

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (rel.) |
|---|---|---|---|---|
| 7.65 | 7.70–7.62 | dt | 7.4, 0.9 | 2.27 |
| 7.49 | 7.55–7.42 | m (overlapping multiplets) | — | 5.26 |
| 7.28 | 7.33–7.22 | m | — | 2.80 |

Minor, non-compound lines (excluded from the table above): 1.63 (m, 0.24) and 1.25 (0.02), trace aliphatic impurity/grease; 0.00 (s, sharp) internal standard (DSS/TMS), used as the reference.

Notes on the touch-up I applied to Mnova's output:
- The 7.65 line is a clean dt (two ~7.4 Hz couplings plus a 0.9 Hz long-range coupling) — I kept Mnova's J values.
- The 7.55–7.42 region is genuinely more than one multiplet (integral ≈ 2.3× the 7.65 line); GSD did not deconvolute it, so I report it as a single "m" rather than inventing J values. If you need it split, a resolution-enhanced (Gaussian/LB −1) retransform of this region is the next step.
- Integral ratio is 1.00 : 2.32 : 1.23, i.e. ≈ 2.2 : 5.1 : 2.7 if the aromatic envelope is taken as 10 H. I did not identify the compound; I have no sourced assignment for BMRB entry bmse000521, so I am not naming one.

```json
{"peaks": [{"shift": 7.65, "range": [7.62, 7.70], "mult": "dt", "J": [7.4, 0.9], "integral": 2.27}, {"shift": 7.49, "range": [7.42, 7.55], "mult": "m", "J": [], "integral": 5.26}, {"shift": 7.28, "range": [7.22, 7.33], "mult": "m", "J": [], "integral": 2.80}]}
```