## Processing

One pass in MestReNova: Advised Processing (FT, window, zero-fill), automatic phase (ph0 −3.3, ph1 0.3), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis.

One correction was needed: **the acquisition header says D2O, but the sample is in CDCl3.** The line at 7.26 ppm carries its ¹³C satellites (±104.5 Hz, ¹J = 209 Hz), which is diagnostic of residual CHCl₃ and outranks the header. I reprocessed with `solvent='CDCl3'`; the axis is then self-consistent (TMS appears at −0.010 ppm, i.e. a 10 ppb discrepancy, which I left alone rather than shifting the axis off the satellite-confirmed solvent line).

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-194953/spectrum.png`
Processed document: `.../1H-mnova-194953/processed.mnova`

## Peak table

1H NMR (400 MHz, CDCl₃, TMS)

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 3.57 | 3.62–3.51 | m (app. quint-like, fitted dq) | 6.4, 8.4 | 1 |
| 3.16 | 3.23–3.06 | m (2 overlapping ddd) | – | 2 |
| 2.44 | 2.52–2.32 | m (two overlapping signals) | – | 3 |
| 1.91 | 1.97–1.84 | m (fitted dq) | 6.9, 12.7 | 1 |
| 1.60 | 1.79–1.38 | m | – | 6 |

Not compound: CHCl₃ 7.26 (s, + ¹³C satellites), TMS −0.01 (s).

Notes on the touch-ups I made to the automated output:
- Mnova's normalisation summed to 11.94; the two isolated one-proton multiplets (3.57, 1.91) set the scale, so the table rounds to 1:2:3:1:6 = **13 H observed**.
- The labels "dq" at 3.57 and 1.91 are fitting artefacts. 3.57 is a CH with four vicinal partners (an approximate quintet); 1.91 is one half of a diastereotopic CH₂ (dddd), whose 12.7 Hz component is the geminal coupling. Both are honestly reported as "m".
- The 2.44 envelope is two distinct signals merged by the auto-analysis: a 2H triplet (≈2.35) and a 1H multiplet (≈2.45). They are not resolved well enough in the automatic fit to quote J, so no J is given.

## What the spectrum is (inferred, not requested)

The pattern matches **α-lipoic acid** (1,2-dithiolane-3-pentanoic acid, C₈H₁₄O₂S₂): nmrshiftdb2 experimental analogs at r = 5 give CH–S 3.60, S–CH₂ 3.17, dithiolane CH₂ 2.21 (diastereotopic, observed here as 2.45/1.91), CH₂CO₂H 2.31, chain CH₂ 1.48–1.68. Assignment: 3.57 (H3, CH–S), 3.16 (H5, SCH₂), 2.44 (H4a + CH₂CO₂H), 1.91 (H4b), 1.60 (3 × chain CH₂). The 14th proton, CO₂H, is not in the table — expected broad near 10–11 ppm and not picked up here.

```json
{"peaks": [{"shift": 3.57, "range": [3.51, 3.62], "mult": "m", "J": [6.4, 8.4], "integral": 1.0}, {"shift": 3.16, "range": [3.06, 3.23], "mult": "m", "J": [], "integral": 2.0}, {"shift": 2.44, "range": [2.32, 2.52], "mult": "m", "J": [], "integral": 3.0}, {"shift": 1.91, "range": [1.84, 1.97], "mult": "m", "J": [6.9, 12.7], "integral": 1.0}, {"shift": 1.60, "range": [1.38, 1.79], "mult": "m", "J": [], "integral": 6.0}]}
```