## Processing

One pass in MestReNova: Advised Processing (window + FT), automatic phase (ph0 0.8, ph1 0.1), full-auto Whittaker baseline, referenced on the solvent.

Checks I looked at:
- Residual CHCl3 at 7.260 ppm, confirmed by its ¹³C satellites (±104.5 Hz). Solvent axis is right, so no re-referencing.
- A sharp singlet at −0.014 ppm (TMS/grease). TMS would imply a −0.014 ppm shift of the axis; the satellite-confirmed CDCl₃ line says the axis is already correct. 14 ppb is below anything worth chasing, so I left the reference on the solvent.
- Header solvent CDCl₃ confirmed.

Plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-183951/spectrum.png` (processed document in the same folder).

## What the spectrum is

The pattern — one enone vinyl H at 6.74, two broad isopropenyl =CH₂ singlets at 4.80/4.75, five ring protons between 2.2 and 2.8, and 6H of overlapping vinyl methyls at 1.74–1.78 — is carvone (2-methyl-5-(prop-1-en-2-yl)cyclohex-2-en-1-one, C₁₀H₁₄O, 14 H). I used that formula only to scale the integrals; the relative integrals are independent of it. This is an inference from the spectrum, not an independent identification of the sample.

## Peak table (Mnova automatic analysis, touched up)

| δ (ppm) | range | mult | J (Hz) | integral (H) | assignment |
|---|---|---|---|---|---|
| 6.74 | 6.77–6.69 | ddq | 5.7, 2.9, 1.5 | 1 | H3 (=CH, enone) |
| 4.80 | 4.82–4.76 | br s (quint, 1.6) | 1.6 | 1 | =CH₂ (E) |
| 4.75 | 4.76–4.72 | br s | — | 1 | =CH₂ (Z) |
| 2.67 | 2.73–2.61 | m (ddt, 14.4, 10.7, 4.1) | 14.4, 10.7, 4.1 | 1 | H5 (CH) |
| 2.57 | 2.61–2.51 | dd | 16.0, 3.7 | 1 | H6a |
| 2.43 | 2.48–2.38 | dddd | 18.3, 6.0, 4.5, 1.5 | 1 | H4a |
| 2.29 | 2.38–2.21 | m | — | 2 | H4b + H6b |
| 1.76 | 1.81–1.68 | m (2 × br s, ~1.78 and ~1.74) | — | 6 | 2 × CH₃ |

Touch-ups I made to the automated output: widened the second =CH₂ window (Mnova had it at 4.75–4.74, which clipped intensity and split 1H across two entries), merged the orphan 1.694 fragment into the methyl region, and rounded the integrals to whole protons (raw GSD values were 0.93/0.63/0.34/0.93/1.13/1.18/2.33/6.44 — the 4.8 broad singlets lose area in the GSD fit and the methyl envelope gains it). The 2.67 signal is labelled "ddt" by Mnova but with four ring couplings it is better read as an unresolved multiplet; the 2.57 dd (geminal 16.0, vicinal 3.7) and the 2.43 allylic dddd (geminal 18.3) are genuine.

```json
{"peaks": [{"shift": 6.74, "range": [6.77, 6.69], "mult": "ddq", "J": [5.7, 2.9, 1.5], "integral": 1.0}, {"shift": 4.80, "range": [4.82, 4.76], "mult": "br s", "J": [1.6], "integral": 1.0}, {"shift": 4.75, "range": [4.76, 4.72], "mult": "br s", "J": [], "integral": 1.0}, {"shift": 2.67, "range": [2.73, 2.61], "mult": "m", "J": [14.4, 10.7, 4.1], "integral": 1.0}, {"shift": 2.57, "range": [2.61, 2.51], "mult": "dd", "J": [16.0, 3.7], "integral": 1.0}, {"shift": 2.43, "range": [2.48, 2.38], "mult": "dddd", "J": [18.3, 6.0, 4.5, 1.5], "integral": 1.0}, {"shift": 2.29, "range": [2.38, 2.21], "mult": "m", "J": [], "integral": 2.0}, {"shift": 1.76, "range": [1.81, 1.68], "mult": "m", "J": [], "integral": 6.0}]}
```