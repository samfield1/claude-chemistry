## Processing

One pass in MestReNova: Advised Processing (apodisation, zero-fill, FT), automatic phase (ph0 −0.7°, ph1 +0.3°), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis. 400 MHz, D₂O.

Referencing: the header solvent (D₂O) is confirmed by the strong HDO line at 4.82. HDO drifts with temperature, so the axis is set instead on the sharp internal standard singlet (DSS/TSP, S/N 66) at 0.000 ppm — a +0.028 ppm shift relative to the HDO-based reference. All shifts below are on that scale.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-183323/spectrum.png`
Processed document: `.../processed.mnova`

## What the spectrum is

The six compound multiplets integrate as 1 : 2 : 2 : 2 : 3 : 3 (raw sum 10.90, scaled to 13 H gives 1.01, 1.98, 2.00, 2.00, 3.01, 2.99). That pattern — one aromatic singlet, an isolated N–CH₂ at 5.46, an uncoupled CH₂CH₂ pair with J = 5.8 Hz, and two separate 3H singlets at 2.5–2.6 — is **thiamine** in D₂O. The thiazolium C2–H (≈9.6 ppm) is absent because it exchanges rapidly with D₂O; NH₂ and OH are likewise not observed. 13 non-exchangeable H, which is exactly what the integrals give.

## Peak table

| δ (ppm) | Range (ppm) | Mult | J (Hz) | Integral (H) | Assignment |
|---|---|---|---|---|---|
| 8.07 | 8.09–8.04 | s | – | 1 | pyrimidine H-6 |
| 5.46 | 5.48–5.44 | s | – | 2 | N–CH₂ bridge |
| 3.89 | 3.93–3.85 | t | 5.8 | 2 | CH₂–OH |
| 3.19 | 3.23–3.16 | t | 5.8 | 2 | thiazolium–CH₂ |
| 2.58 | 2.60–2.55 | s | – | 3 | thiazolium 4-CH₃ |
| 2.49 | 2.51–2.47 | s | – | 3 | pyrimidine 2-CH₃ |

Not compound: 4.82 (HDO), 0.00 (DSS/TSP internal standard).

Two notes on where I overrode the automated table. Mnova labelled 3.89 and 3.19 as singlets in one pass and triplets in another; the resolved 5.8 Hz spacing is real and mutually reciprocal, so both are triplets of the same OCH₂CH₂ unit. The 5.46 CH₂ is a true singlet here (the two protons are homotopic by rotation — no AB pattern), and the 8.07 pyrimidine H-6 is a sharp singlet with no resolved long-range coupling.

```json
{"peaks": [{"shift": 8.07, "range": [8.04, 8.09], "mult": "s", "J": [], "integral": 1.0}, {"shift": 5.46, "range": [5.44, 5.48], "mult": "s", "J": [], "integral": 2.0}, {"shift": 3.89, "range": [3.85, 3.93], "mult": "t", "J": [5.8], "integral": 2.0}, {"shift": 3.19, "range": [3.16, 3.23], "mult": "t", "J": [5.8], "integral": 2.0}, {"shift": 2.58, "range": [2.55, 2.60], "mult": "s", "J": [], "integral": 3.0}, {"shift": 2.49, "range": [2.47, 2.51], "mult": "s", "J": [], "integral": 3.0}]}
```