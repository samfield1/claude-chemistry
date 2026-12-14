## Processing

One pass in MestReNova on `./bmse001113/1H`: Advised Processing (FT with the acqus-derived parameters, window/zero-fill), automatic phase (ph0 1.2, ph1 1.7), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis. 500 MHz, CDCl₃.

Reference checks, both consistent:
- Residual CHCl₃ at 7.260 ppm confirmed by its ¹³C satellites (±104.5 Hz, J = 209 Hz) — solvent reference correct.
- Sharp singlet at −0.008 ppm (S/N 4426) = TMS; the satellite-confirmed solvent line says the axis is off by <0.01 ppm, so no corrective re-referencing was applied.

Spectrum (phased, baseline-corrected, with integrals and multiplet boxes): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-210419/spectrum.png`, document `.../processed.mnova`.

## Peak table

No structure was supplied, so integrals are relative (Mnova normalisation). The sum over the compound signals is 35.0; the last column scales them to the 3.51 multiplet = 1.00 H, which gives ~62 H in total — i.e. this is a large, heavily overlapped aliphatic compound (or mixture), not a small metabolite.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (rel.) | scaled (3.51 = 1 H) |
|---|---|---|---|---|---|
| 5.13 | 5.17–5.07 | m | – | 0.52 | 0.93 |
| 3.51 | 3.56–3.46 | m | – | 0.56 | 1.00 |
| 3.21 | 3.30–3.10 | m | – | 1.28 | 2.29 |
| 2.02 | 2.05–2.02 | m (shoulder) | – | 0.06 | 0.11 |
| 1.90 | 2.02–1.81 | m | – | 2.34 | 4.18 |
| 1.76 | 1.81–1.74 | m | – | 0.67 | 1.20 |
| 1.57 | 1.74–1.44 | m | – | 6.66 | 11.90 |
| 1.37 | 1.44–1.28 | m | – | 4.32 | 7.72 |
| 1.20 | 1.28–1.14 | m | – | 1.98 | 3.54 |
| 0.96 | 1.14–0.84 | m | – | 12.54 | 22.39 |
| 0.75 | 0.84–0.61 | m | – | 4.57 | 8.16 |

Not compound signals, excluded above: 7.26 (CHCl₃, 0.06) and −0.01 (TMS, 0.23).

What I checked versus what I judged:
- Phasing, baseline, referencing and the integral regions come from the automated run and the satellite check; I did not hand-adjust them.
- Multiplicities: every signal is an unresolved envelope of overlapping aliphatic multiplets, so "m" is the honest label and no J values are extractable. The only places where real couplings would be readable on expansion are 5.13 (olefinic/CH–O type), 3.51 (likely a CH–O methine) and the sharp lines inside 0.61–1.14 (methyl doublets/singlets); 1.44–1.74 and 0.84–1.14 are methylene/methyl envelopes where J cannot be assigned from this trace.
- The 2.02 shoulder (0.06) is at the acetone/impurity position; I left it in the compound list because I cannot name it with confidence.

```json
{"peaks": [{"shift": 5.13, "range": [5.07, 5.17], "mult": "m", "J": [], "integral": 0.52}, {"shift": 3.51, "range": [3.46, 3.56], "mult": "m", "J": [], "integral": 0.56}, {"shift": 3.21, "range": [3.10, 3.30], "mult": "m", "J": [], "integral": 1.28}, {"shift": 2.02, "range": [2.02, 2.05], "mult": "m", "J": [], "integral": 0.06}, {"shift": 1.90, "range": [1.81, 2.02], "mult": "m", "J": [], "integral": 2.34}, {"shift": 1.76, "range": [1.74, 1.81], "mult": "m", "J": [], "integral": 0.67}, {"shift": 1.57, "range": [1.44, 1.74], "mult": "m", "J": [], "integral": 6.66}, {"shift": 1.37, "range": [1.28, 1.44], "mult": "m", "J": [], "integral": 4.32}, {"shift": 1.20, "range": [1.14, 1.28], "mult": "m", "J": [], "integral": 1.98}, {"shift": 0.96, "range": [0.84, 1.14], "mult": "m", "J": [], "integral": 12.54}, {"shift": 0.75, "range": [0.61, 0.84], "mult": "m", "J": [], "integral": 4.57}]}
```