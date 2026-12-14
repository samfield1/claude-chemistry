## Processing

One pass in MestReNova: Advised Processing (apodization, zero-fill, FT), automatic phase (ph0 −1.4, ph1 +0.1), full-auto Whittaker baseline, then referencing. 500 MHz (SFO1 499.842), D2O, `zgpr` (water presaturation at 4.70 ppm), NS = 4.

Referencing: the header solvent (D2O) is confirmed, but HDO is temperature-dependent, so the axis is set on the internal standard instead — a sharp singlet with S/N 388 at 0 ppm whose companion multiplets at 2.91, 1.75 and 0.63 identify it as **DSS**. A +0.027 ppm shift was applied to put it exactly at 0.000.

Spectrum (plot): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-170955/spectrum.png`
Processed document: `.../processed.mnova`

## What is not compound

- 0.00, 2.91, 1.75, 0.63 — DSS (internal standard).
- 4.83 (the 0.35 "multiplet" Mnova flagged) — residual HDO under the presaturation notch. Excluded.

## Peak table

No structure was supplied, so integrals are relative, normalized to the 7.51 ddd = 1.00.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (rel.) |
|---|---|---|---|---|
| 8.49 | 8.54–8.44 | m (overlapping dd + d) | 5.0, ~2 | 1.76 (≈2H) |
| 7.78 | 7.81–7.75 | dt | 8.0, 2.0 | 1.04 (1H) |
| 7.51 | 7.54–7.47 | ddd | 8.0, 5.0, 0.9 | 1.00 (1H) |
| 2.61 | 2.72–2.49 | m | – | 7.44 |
| 1.94 | 2.01–1.88 | m (near-singlet) | – | 1.33 |

Touch-ups I made to the automated output, and caveats:

- The 8.44–8.54 envelope is two signals, not one: component lines at 8.514/8.504 (Δ = 4.9 Hz) give a dd (J ≈ 5.0, ~1.6) and the line at 8.467 a narrow d (J ≈ 2). Together with the 7.78 dt (8.0, 2.0) and 7.51 ddd (8.0, 5.0, 0.9) this is the classic **3-monosubstituted pyridine** pattern (H2/H6, H4, H5), total 4H in a 2:1:1 ratio.
- The 2.49–2.72 integral (7.4 relative) is not one clean multiplet and I would not quote it as an H count: there is a dominant sharp line at 2.64 with further lines at 2.66–2.70 and a broad component rising toward 2.8–3.0 (where DSS also absorbs). It most likely contains more than one species (a buffer/impurity singlet or AB pair) on top of any compound CH2.
- 1.94 is sharp and close to acetate; treat it as possibly an impurity rather than a compound CH2.
- Aromatic integrals run ~10% low against the 2:1:1 expectation, which is normal here: weak aromatic lines on a baseline dominated by the huge 2.64 peak.

I processed and integrated the data; I did not identify the compound, and the aliphatic region needs either a known structure or a 13C/COSY to apportion.

```json
{"peaks": [
  {"shift": 8.49, "range": [8.44, 8.54], "mult": "m", "J": [5.0, 2.0], "integral": 1.76},
  {"shift": 7.78, "range": [7.75, 7.81], "mult": "dt", "J": [8.0, 2.0], "integral": 1.04},
  {"shift": 7.51, "range": [7.47, 7.54], "mult": "ddd", "J": [8.0, 5.0, 0.9], "integral": 1.00},
  {"shift": 2.61, "range": [2.49, 2.72], "mult": "m", "J": [], "integral": 7.44},
  {"shift": 1.94, "range": [1.88, 2.01], "mult": "m", "J": [], "integral": 1.33}
]}
```