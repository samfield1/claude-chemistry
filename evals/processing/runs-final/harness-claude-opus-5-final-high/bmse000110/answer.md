## Processing

One pass in MestReNova on `./bmse000110/1H`:

- Advised Processing (window + FT + zero-fill), automatic phase (ph0 −0.6°, ph1 +0.3°), full-auto Whittaker baseline.
- 400 MHz, D2O. Solvent confirmed by the strong HDO line at 4.82 ppm.
- Referencing: there is a sharp singlet at −0.031 ppm (S/N 49), i.e. DSS/TSP internal standard. Since HDO drifts with temperature, the axis was set on that singlet (→ 0.000 ppm; +0.031 ppm applied to the whole axis and tables). This is the correct reference for an aqueous metabolite sample.
- GSD peak picking + automatic multiplet analysis.

Spectrum (plot): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-190149/spectrum.png`
Processed document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-190149/processed.mnova` (note: it carries Mnova's solvent reference, not the DSS re-reference).

## Peak table

No structure was supplied, so integrals are relative. The 2.47 singlet is 2.83 units against ~0.93 for each of the other four lines, i.e. a 3:1:1:1:1 pattern; I normalised to that methyl = 3H (total 7H).

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 7.58 | 7.60–7.55 | s (br; reciprocal ~2 Hz not resolved) | – | 1.0 |
| 6.55 | 6.58–6.53 | d | 1.9 | 1.0 |
| 5.24 | 5.28–5.20 | d (AB, upfield-leaning partner of 5.05) | 13.5 | 1.0 |
| 5.05 | 5.09–5.01 | d (AB) | 13.2 | 1.0 |
| 2.47 | 2.50–2.44 | s | – | 3.0 |

Not compound: 4.82 (HDO, 4.88–4.75, integral 46 rel.) and 0.00 (DSS/TSP singlet). Mnova listed the 4.82 region as "compound" and skipped its multiplet fit; it is the residual water and is excluded.

Touch-ups I made to the automated output, and what they rest on:

- 5.24/5.05 are one AB system of an isolated, diastereotopic CH2 (Δν ≈ 76 Hz, J_gem ≈ 13.4 Hz), not two independent doublets. The two reported J values (13.5, 13.2) are reciprocal within the digital resolution.
- 7.58 and 6.55 look like a coupled heteroaromatic pair (J ≈ 1.9 Hz, pyrazole/imidazole-type meta-like coupling); the coupling is resolved on the 6.55 line only, so I left 7.58 as a broad singlet rather than inventing a doublet.
- I did not identify the compound. A CH3 singlet at 2.47, an AB CH2 at ~5.15, and two ring CH at 7.58/6.55 (7H total, no exchangeables visible in D2O) are consistent with a methyl-substituted five-membered azole bearing an N-CH2 group, but that is an inference from the spectrum, not a verified assignment.

```json
{"peaks": [{"shift": 7.58, "range": [7.60, 7.55], "mult": "s", "J": [], "integral": 1.0}, {"shift": 6.55, "range": [6.58, 6.53], "mult": "d", "J": [1.9], "integral": 1.0}, {"shift": 5.24, "range": [5.28, 5.20], "mult": "d", "J": [13.5], "integral": 1.0}, {"shift": 5.05, "range": [5.09, 5.01], "mult": "d", "J": [13.2], "integral": 1.0}, {"shift": 2.47, "range": [2.50, 2.44], "mult": "s", "J": [], "integral": 3.0}]}
```