## Processing

One pass through MestReNova: Advised Processing (FT with the acqus parameters, window/zero-fill), automatic phase (ph0 −1.2, ph1 +0.6), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis. 500 MHz, solvent per header **EtOD (ethanol-d6)**, which the residual lines confirm independently: the 1.11 ppm "quintet" with J ≈ 1.8 Hz is the CHD₂ of the ethyl group (H–D coupling), 3.56 is the residual OCHD, and the very large 5.33 line is the pooled HDO/OD.

One correction applied: a strong sharp singlet sat at 0.028 ppm. Taking it as TMS, the axis was moved −0.028 ppm. Everything below is on the corrected axis.

Spectrum (plot): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-172157/spectrum.png`
Processed document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-172157/processed.mnova`

## Integral scaling

Mnova's auto-normalisation divided 10 H across all eight multiplets, including the solvent lines, so its printed integrals are meaningless. Rescaling on the compound lines only (CH₂ = 2 H) gives a self-consistent 1 : 2 : 4 : 2 — i.e. **7 aromatic H + a 2H singlet at 5.07**. That is a 1-substituted naphthalene with an sp³ CH₂ next to oxygen: 1-naphthalenemethanol (C₁₁H₁₀O), consistent with the BMRB entry. The 8.08 d is the peri H8.

## Peak table

| δ (ppm) | range (ppm) | mult | J (Hz) | integral | assignment |
|---|---|---|---|---|---|
| 8.08 | 8.11–8.06 | d | 8.2 | 1 H | H8 (peri) |
| 7.80 | 7.87–7.72 | m (2 overlapping d) | — | 2 H | H4, H5 |
| 7.47 | 7.57–7.37 | m | — | 4 H | H2, H3, H6, H7 |
| 5.07 | 5.11–5.04 | s | — | 2 H | ArCH₂OH |
| 4.59 | 4.63–4.56 | s (br) | — | ~1 H | exchangeable OH (not exchange-averaged with the bulk HDO) |

Not compound (excluded above): 5.33 (HDO/OD, very intense), 3.56 (residual OCHD of EtOD), 1.11 (p, J ≈ 1.8 Hz, CHD₂ of EtOD), 0.00 (TMS).

Verified: integral sum 9 H for the C–H envelope, matching C₁₁H₁₀O minus the exchangeable OH; multiplicities and the 8.2 Hz ortho coupling come from Mnova's multiplet analysis. Inferred, not verified: the compound identity (from the shift/integral pattern, not from an authentic standard), and the TMS assignment of the 0.028 ppm singlet — if that line is silicone grease instead, every shift here is 0.03–0.04 ppm too low.

```json
{"peaks": [{"shift": 8.08, "range": [8.06, 8.11], "mult": "d", "J": [8.2], "integral": 1.0}, {"shift": 7.80, "range": [7.72, 7.87], "mult": "m", "J": [], "integral": 2.0}, {"shift": 7.47, "range": [7.37, 7.57], "mult": "m", "J": [], "integral": 4.0}, {"shift": 5.07, "range": [5.04, 5.11], "mult": "s", "J": [], "integral": 2.0}, {"shift": 4.59, "range": [4.56, 4.63], "mult": "br s", "J": [], "integral": 1.0}]}
```