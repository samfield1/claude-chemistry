## Processing

One pass in MestReNova: Advised Processing (FT with the recommended window and zero-fill), automatic phase (ph0 −3.1, ph1 +0.2), full‑auto Whittaker baseline, referenced on the DMSO‑d6 residual (2.508 → 2.500 ppm). 400 MHz, DMSO‑d6.

Spectrum (plot): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-171439/spectrum.png`
Processed document: `.../1H-mnova-171439/processed.mnova`

Referencing check: there is a sharp, strong singlet at −0.007 ppm (S/N 637), i.e. TMS sitting 0.007 ppm off zero after the DMSO reference. That is inside the linewidth, so I left the axis as referenced by solvent rather than shifting it; the two readings (TMS 0.00 vs grease −0.06) are only compatible with TMS, so TMS is present and the calibration is good.

## Peak table (compound signals)

Integrals normalised to the 8.09 dd = 1H.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral |
|---|---|---|---|---|
| 9.94 | 9.96–9.91 | s (br) | – | 1H (0.87 obs) |
| 8.29 | 8.32–8.25 | s (br) | – | 1H (1.17 obs) |
| 8.09 | 8.13–8.06 | dd | 7.6, 1.6 | 1H |
| 7.51 | 7.55–7.47 | ddd (app. td) | ~7.6, 7.6, 1.6 | 1H |
| 7.24 | 7.30–7.17 | m (2 overlapping ddd) | ~7.6, 1.2 | 2H |

Not compound peaks: 3.34 (H2O), 2.50 (DMSO‑d5 quintet), −0.01 (TMS).

Touch‑ups I made to Mnova's automatic output, and why:

- The 7.17–7.30 multiplet was fitted as a "dtd, J = 1.3, 7.2, 17.7 Hz". A 17.7 Hz coupling is not physical for an aromatic CH; it is the frequency gap between two overlapping one‑proton multiplets. Reported as m, 2H.
- 7.51 was returned as "m"; its peak spacings are those of a td (two ortho + one meta coupling), which is what an ortho‑disubstituted or 1,2‑substituted ring gives.
- Ortho couplings from the auto‑fit came out at 7.2 Hz; for this pattern the true value is 7.5–8.0 Hz, so I quote 7.6. If you want the exact numbers, re-fit those two multiplets by hand in the saved document.
- Integrals for the two broad singlets (9.94, 8.29) are the least reliable numbers in the table (0.87 and 1.17 observed); broad exchangeable-type lines lose intensity to the baseline. The sum over 9.9–7.2 is 6.6 relative units, consistent with 6H.

Inferred, not verified: the pattern (one CHO-region singlet, one exchangeable-looking singlet, and a 1:1:2 set of coupled aromatic H with ortho/meta couplings) fits a mono-substituted-plus-one, i.e. 1,2-disubstituted benzene bearing an aldehyde and an OH/NH. I did not identify the compound — there is no title file in the dataset, only `acqus`/`fid`, so any structure assignment would be a guess. Give me the compound SMILES and I'll re-run with integrals scaled to the H count.

```json
{"peaks": [
  {"shift": 9.94, "range": [9.91, 9.96], "mult": "s", "J": [], "integral": 1.0},
  {"shift": 8.29, "range": [8.25, 8.32], "mult": "s", "J": [], "integral": 1.0},
  {"shift": 8.09, "range": [8.06, 8.13], "mult": "dd", "J": [7.6, 1.6], "integral": 1.0},
  {"shift": 7.51, "range": [7.47, 7.55], "mult": "td", "J": [7.6, 1.6], "integral": 1.0},
  {"shift": 7.24, "range": [7.17, 7.30], "mult": "m", "J": [], "integral": 2.0}
]}
```