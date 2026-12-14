## Processing

One pass in MestReNova (Advised Processing → autophase → full‑auto Whittaker baseline → solvent reference → GSD peak pick + automatic multiplet analysis).

Two things needed a decision:

- **Solvent: the header is wrong.** `acqus` says D2O, but the residual solvent line at 7.26 ppm carries 13C satellites at ±104.5 Hz (¹J = 209 Hz) — that is CHCl₃, not HDO. I re-processed with `solvent='CDCl3'`; everything below is referenced to CDCl₃ = 7.260 ppm.
- **Sharp singlet at −0.021 ppm.** Calling it TMS = 0.00 would shift the axis by +0.021 ppm, which would then put the satellite-confirmed CDCl₃ line at 7.281. The satellites are the harder anchor, so I kept the CDCl₃ reference and left the 0.02 ppm discrepancy in the TMS line rather than propagating it into every shift. Shifts are good to ±0.02 ppm on that account.

Autophase: ph0 −1.5, ph1 0.2 (essentially already in phase). Baseline was flat after one Whittaker pass.

**Spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-195331/spectrum.png`
Processed document (open to inspect/touch up by hand): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-195331/processed.mnova`

## Peak table

500 MHz, CDCl₃. Integrals normalized to the 3H singlet at 3.68; rounded H in the last column.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral | ≈ H |
|---|---|---|---|---|---|
| 5.43 | 5.48–5.38 | dtt | 10.5, 7.2, 1.6 | 0.81 | 1 |
| 5.24 | 5.30–5.19 | dtt | 10.8, 7.5, 1.7 | 0.85 | 1 |
| 3.68 | 3.71–3.64 | s | – | 3.00 | 3 |
| 2.68 | 2.74–2.63 | m | – | 1.16 | 1 |
| 2.29 | 2.42–2.17 | m | – | 7.32 | 6–7 |
| 2.04 | 2.16–1.92 | m | – | 3.33 | 3 |
| 1.87 | 1.92–1.83 | m | – | 0.91 | 1 |
| 1.48 | 1.54–1.41 | m | – | 1.16 | 1 |
| 0.94 | 0.99–0.88 | t | 7.5 | 2.75 | 3 |

Touch-ups I made to Mnova's automatic output:

- Dropped the "signal" at 1.700 ppm (integral 0.08, zero-width range, multiplet analysis skipped). It is a GSD artifact on the shoulder of the 1.48 multiplet, not a compound peak.
- Removed the CDCl₃ line (7.260) and the 0.00 ppm standard from the compound list.
- The 2.42–2.17 envelope is not one multiplet — it is at least three overlapping ones (an AB of a CH₂ next to the ester plus ring/allylic CH₂). I left it as a single integrated region, which is what you would report, but the 6 vs 7 H call is genuinely ambiguous from this integral alone; the edges of that region bleed into the 2.04 multiplet.

Inferred, not verified: the pattern (OCH₃ singlet 3.68; two one-proton olefinic dtt with ³J = 10.5–10.8 Hz, i.e. a *cis* alkene; CH₃CH₂ triplet at 0.94; ~20 H total) is that of **methyl jasmonate** (methyl 2-(3-oxo-2-(*Z*-pent-2-en-1-yl)cyclopentyl)acetate), which has 20 H — consistent with the integral sum of 20–21. I did not confirm the identity independently, and the sample is in CDCl₃ despite the D2O header, so treat the assignment as a hypothesis.

```json
{"peaks": [
  {"shift": 5.43, "range": [5.48, 5.38], "mult": "dtt", "J": [10.5, 7.2, 1.6], "integral": 1.0},
  {"shift": 5.24, "range": [5.30, 5.19], "mult": "dtt", "J": [10.8, 7.5, 1.7], "integral": 1.0},
  {"shift": 3.68, "range": [3.71, 3.64], "mult": "s", "J": [], "integral": 3.0},
  {"shift": 2.68, "range": [2.74, 2.63], "mult": "m", "J": [], "integral": 1.0},
  {"shift": 2.29, "range": [2.42, 2.17], "mult": "m", "J": [], "integral": 6.0},
  {"shift": 2.04, "range": [2.16, 1.92], "mult": "m", "J": [], "integral": 3.0},
  {"shift": 1.87, "range": [1.92, 1.83], "mult": "m", "J": [], "integral": 1.0},
  {"shift": 1.48, "range": [1.54, 1.41], "mult": "m", "J": [], "integral": 1.0},
  {"shift": 0.94, "range": [0.99, 0.88], "mult": "t", "J": [7.5], "integral": 3.0}
]}
```