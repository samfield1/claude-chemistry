## Peak table

1H NMR (400 MHz, CDCl₃, TMS = 0.00):

| δ (ppm) | Range (ppm) | Mult | J (Hz) | Integral (H) | Assignment |
|---|---|---|---|---|---|
| 7.72 | 7.75–7.69 | d | 9.6 | 1.0 | H4 |
| 7.52 | 7.58–7.46 | m | — | 2.0 | H5 + H7 |
| 7.32 | 7.37–7.25 | m | — | 2.0 | H6 + H8 |
| 6.43 | 6.47–6.40 | d | 9.6 | 1.0 | H3 |

Not compound: 1.67 (0.3 H, H₂O in CDCl₃) and 0.00 (0.1 H, TMS) — Mnova listed both as compound multiplets; I removed them and rescaled the four real signals to 6 H (raw scaled values 0.92 / 1.84 / 1.97 / 0.91 → 0.98 / 1.96 / 2.10 / 0.97).

Notes on the multiplicity labels: the two "m" envelopes are genuine overlaps, not mislabelled dd's. At 400 MHz the 7.52 region contains H7 (ddd, ~8.4, 7.3, 1.6) and H5 (dd, ~7.7, 1.5); the 7.32 region contains H8 (dd, ~8.3, 1.0) and H6 (td, ~7.5, 1.1). Only the 9.6 Hz AB pair is cleanly first-order. If you need those J values resolved, a 500–600 MHz run or a resolution-enhanced reprocess of this FID would separate H5/H7.

```json
{"peaks": [{"shift": 7.72, "range": [7.69, 7.75], "mult": "d", "J": [9.6], "integral": 1.0}, {"shift": 7.52, "range": [7.46, 7.58], "mult": "m", "J": [], "integral": 2.0}, {"shift": 7.32, "range": [7.25, 7.37], "mult": "m", "J": [], "integral": 2.0}, {"shift": 6.43, "range": [6.40, 6.47], "mult": "d", "J": [9.6], "integral": 1.0}]}
```