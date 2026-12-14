## Processing

One pass in MestReNova on `./bmse000577/1H`: Advised Processing (exponential apodization, zero-fill, FT), automatic phase (ph0 −1.4, ph1 +0.1), full-auto Whittaker baseline, then referencing.

Referencing note: the header solvent is D2O and there is a sharp singlet (S/N 388) at 0 ppm whose partner CH2 multiplets at 2.91, 1.75 and 0.63 ppm identify it as **DSS**, not TMS. Since HDO drifts with temperature, the axis is set on DSS = 0.000 (a +0.027 ppm correction off the solvent-based reference). The residual HDO then sits at 4.79 ppm.

Spectrum (500 MHz, D2O): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-170639/spectrum.png`
Processed document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-170639/processed.mnova`

I also tried an independent nmrglue reprocessing as a cross-check of the crowded 2.5–2.7 region; it phased poorly and I discarded it. The table below is Mnova's multiplet analysis with my labels.

## Peak table

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (rel.) | norm. to aryl CH = 1 |
|---|---|---|---|---|---|
| 8.49 | 8.54–8.44 | m (two overlapping 1H signals) | — | 3.14 | 2.0 |
| 7.78 | 7.81–7.75 | dt | 8.0, 2.0 | 1.86 | 1.0 |
| 7.51 | 7.54–7.47 | ddd | 8.0, 5.0, 0.9 | 1.78 | 1.0 |
| 2.61 | 2.72–2.49 | m (overlapped envelope) | — | 13.25 | 7.3 |
| 1.94 | 2.01–1.88 | m | — | 2.37 | 1.3 |

Not compound signals, excluded: residual HDO at 4.83 (reported by Mnova as an unanalysed 0.35-area multiplet); DSS at 0.00 (s), 2.91, 1.75, 0.63.

What I verified vs. inferred: the shifts, ranges, Js and areas are measured. The 8.49 "m" being 2H is my inference from the pattern — 8.49 (2H, overlapped H2/H6), 7.78 (dt, J 8.0, 2.0, H4) and 7.51 (ddd, J 8.0, 5.0, 0.9, H5) is the textbook signature of a **3-monosubstituted pyridine**, and the three aromatic areas scale as 2:1:1 within 5%. The 2.49–2.72 envelope is too large (≈7H on that scale) to belong to a single CH2 of such a compound; it is almost certainly overlapping aliphatic signals and/or buffer, and I would not integrate it as one multiplet without a 2D or a known structure. Pass me the structure and I can rescale all integrals to the true H count.

```json
{"peaks": [{"shift": 8.49, "range": [8.44, 8.54], "mult": "m", "J": [], "integral": 2.0}, {"shift": 7.78, "range": [7.75, 7.81], "mult": "dt", "J": [8.0, 2.0], "integral": 1.0}, {"shift": 7.51, "range": [7.47, 7.54], "mult": "ddd", "J": [8.0, 5.0, 0.9], "integral": 1.0}, {"shift": 2.61, "range": [2.49, 2.72], "mult": "m", "J": [], "integral": 7.3}, {"shift": 1.94, "range": [1.88, 2.01], "mult": "m", "J": [], "integral": 1.3}]}
```