## Processing

One pass of Advised Processing (FT, window, autophase ph0 1.4 / ph1 3.3, full-auto Whittaker baseline) in MestReNova, then GSD peak picking + automatic multiplets. 500 MHz (SFO1 499.84), CDCl₃ per `acqus`, pulse program `zgcppr`, NS = 8.

One corrective call was needed on the reference: Mnova's first pass put the axis on a line that was *not* the solvent, and the ±104.5 Hz ¹³C satellites (¹J 209 Hz) identified the real CHCl₃ residual 0.045 ppm away. I re-referenced that satellite-confirmed line to 7.260.

**Spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-210829/spectrum.png`
(document: `.../1H-mnova-210829/processed.mnova`)

Caveats you should know about, because they are not resolvable from the data alone:
- There are two sharp lines near zero, at 0.024 and −0.052 on the corrected axis (separation 0.076 ppm ≈ the TMS/grease gap). On the *uncorrected* axis they fall at 0.069 and −0.007, i.e. exactly silicone grease + TMS. So the near-zero pair argues the axis should be 0.045 ppm higher, while the CHCl₃ satellites argue for what I used. I kept CDCl₃ = 7.26 (the reporting convention); if you prefer TMS = 0.00 from the strong 0.069 line, add +0.07, or if you read grease/TMS as the pair, add +0.045 to every shift below.
- Residual CHCl₃ (7.260) sits inside the 7.28–7.16 integral region, so that integral is an upper bound.

## Peak table

Integrals are Mnova's relative values; the four aromatic regions come out ~2 : 4 : 2 : 1 (9 H total), which is what I rounded to in the last column.

| δ (ppm) | range (ppm) | mult. | J (Hz) | integral (rel.) | → H |
|---|---|---|---|---|---|
| 8.24 | 8.29–8.13 | m (two overlapping d, shoulder at 8.13) | ~8.4 unresolved | 2.27 | 2 |
| 7.76 | 7.81–7.67 | m | — | 3.73 | 4 |
| 7.62 | 7.67–7.53 | dd (app. t) | 8.4, 7.5 | 1.63 | 2 |
| 7.25 | 7.28–7.16 | dd | 8.4, 1.2 | 1.27 | 1 (overlaps CDCl₃) |

Not compound: 7.26 (CDCl₃ residual, ¹³C satellites), 1.58 (H₂O in CDCl₃), 0.02 and −0.05 (TMS / silicone grease). Mnova listed those last ones as "compound" with skipped multiplet analysis; I moved them out.

Only aromatic signal is present — no aliphatic resonances other than water/grease — so the sample is a fully aromatic 9-H compound (or close). The 8.4/7.5/1.2 pattern is an ortho-coupled fused-ring set. I did not identify it: there is no title file in the dataset and I will not guess a structure from shifts alone. Tell me the compound and I will check the assignment signal by signal.

```json
{"peaks": [{"shift": 8.24, "range": [8.29, 8.13], "mult": "m", "J": [], "integral": 2.0}, {"shift": 7.76, "range": [7.81, 7.67], "mult": "m", "J": [], "integral": 4.0}, {"shift": 7.62, "range": [7.67, 7.53], "mult": "dd", "J": [8.4, 7.5], "integral": 2.0}, {"shift": 7.25, "range": [7.28, 7.16], "mult": "dd", "J": [8.4, 1.2], "integral": 1.0}]}
```