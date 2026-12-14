## Processing

One pass in MestReNova: Advised Processing (FT, apodisation, zero-fill), automatic phase (ph0 −0.5, ph1 +0.3), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis.

Referencing: the header solvent (D₂O) is confirmed by the strong HDO line at 4.83 ppm. Since HDO drifts with temperature, I referenced instead to the sharp singlet at the low-field end (S/N 95), which in a D₂O metabolite sample is DSS/TSP = 0.000 ppm. That moved the axis by +0.043 ppm relative to the HDO reference. All shifts below are on the DSS scale.

**Spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-190820/spectrum.png` (processed document in the same folder).

## Integral scaling

Relative integrals come out as 1 : 1 : 1 : 3 : 1 : 2 = 9 H. That is a 9-proton spin system, so I scaled to 9 rather than to any formula H count (NH/OH would be exchanged in D₂O). The pattern — two 1H aromatic singlet-like doublets (J ≈ 1.2–1.3 Hz, imidazole H2/H5 four-bond coupling), an αCH dd, a diastereotopic βCH₂ pair with ~15 Hz geminal J, and two 2H triplets at 3.19/2.67 — is that of β-alanyl-histidine (carnosine), shown above. I did not verify the sample identity independently; it is inferred from the spectrum alone.

## Peak table

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) | assignment (inferred) |
|---|---|---|---|---|---|
| 8.02 | 8.04–7.99 | d | 1.3 | 1.0 | imidazole H-2 |
| 7.05 | 7.08–7.03 | d | 1.2 | 1.0 | imidazole H-5 |
| 4.47 | 4.50–4.43 | dd | 8.6, 4.8 | 1.0 | α-CH (His) |
| 3.19 | 3.29–3.12 | m | — | 3.0 | β-Ala NCH₂ (t, ~6.7) + one β-CH₂ H (dd, 15.2, 4.8) |
| 3.01 | 3.06–2.96 | dd | 15.2, 8.7 | 1.0 | β-CH₂ H (His) |
| 2.67 | 2.76–2.59 | t | ~6.7 | 2.0 | CH₂C=O (β-Ala) |

Notes on the touch-up: Mnova labelled 2.67 as "m"; it is a clean 2H triplet (~6.7 Hz) and I have renamed it. The 3.19 multiplet is a genuine overlap of two environments (the β-Ala NCH₂ triplet on top of the downfield half of the diastereotopic His β-CH₂), so it stays an "m" with a 3H integral; its 15.2/4.8 Hz partner is resolvable only by deconvolution. The 0.000 ppm DSS singlet and the 4.83 ppm HDO line are excluded as non-compound.

```json
{"peaks": [
  {"shift": 8.02, "range": [8.04, 7.99], "mult": "d", "J": [1.3], "integral": 1.0},
  {"shift": 7.05, "range": [7.08, 7.03], "mult": "d", "J": [1.2], "integral": 1.0},
  {"shift": 4.47, "range": [4.50, 4.43], "mult": "dd", "J": [8.6, 4.8], "integral": 1.0},
  {"shift": 3.19, "range": [3.29, 3.12], "mult": "m", "J": [], "integral": 3.0},
  {"shift": 3.01, "range": [3.06, 2.96], "mult": "dd", "J": [15.2, 8.7], "integral": 1.0},
  {"shift": 2.67, "range": [2.76, 2.59], "mult": "t", "J": [6.7], "integral": 2.0}
]}
```