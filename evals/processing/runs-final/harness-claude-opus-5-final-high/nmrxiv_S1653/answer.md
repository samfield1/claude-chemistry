## Processing

One `nmr_process` call did FT/phase/baseline; one corrective call fixed the reference.

- Advised Processing (1H), automatic phase (ph0 −2.6, ph1 0.0), full-auto Whittaker baseline.
- **Referencing was wrong on the first pass.** Mnova locked "CDCl3" onto a line at 7.291 ppm, which carries no 13C satellites at ±104.5 Hz at the required intensity, and that shift (−0.031 ppm) threw the sharp singlet near zero to −0.030. In the raw axis that singlet sits at 0.000, i.e. the spectrometer was already TMS-referenced. I re-referenced onto TMS = 0.000. Consequence to be aware of: the residual CHCl3 then appears at **7.29**, 0.03 ppm downfield of its usual 7.26 — plausible for a very concentrated sample, but it is the one loose end in the referencing.

Spectrum (500 MHz, CDCl3): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-213409/spectrum.png`
Processed document: `…/1H-mnova-213409/processed.mnova`

## Peak table

No structure was supplied, so integrals are **relative**, normalised to the 3.72 signal = 1.00 H. Shifts are on the TMS axis; multiplets corrected by hand from the line positions (Mnova had clipped the 5.81 region to 5.79–5.78 and under-integrated it at 0.39).

| δ (ppm) | range (ppm) | mult | J (Hz) | integral | note |
|---|---|---|---|---|---|
| 7.29 | 7.33–7.25 | s | – | 0.77 | residual CHCl3 (w½ 0.6 Hz) |
| 5.81 | 5.87–5.76 | s (br, w½ 2.7 Hz) | – | 1.00 | flanked by symmetric satellites at ±34.3 Hz, 7.2 % each |
| 3.72 | 3.78–3.64 | d | 11.2 | 1.00 | Mnova fit dt 11.2, 1.8; only the 11.2 doublet is resolved |
| 2.95 | 2.98–2.88 | ddd | 9.5, 7.8, 3.0 | 1.05 | all 8 lines present, positions match to ±0.2 Hz |
| 1.78 | 1.91–1.64 | m | – | 6.4 | contains a sharp 3.1-H singlet at 1.81 |
| 1.38 | 1.64–1.12 | m | – | 21.8 | contains the H2O singlet at 1.58 (0.6 H) |
| 0.93 | 1.08–0.71 | m | – | 27.7 | contains a clean 1:2:1 triplet at 1.00, J = 7.3 Hz, 3.5 H |
| 0.00 | 0.04–(−0.05) | s | – | 0.11 | TMS (reference) |

Three things I did not take on faith and you should see:

1. **The 2.95 ddd is solid.** Line offsets from centre are −10.1, −7.1, −2.2, −0.5, +0.6, +2.4, +7.1, +10.1 Hz with near-equal intensities — exactly ddd(3.0, 7.8, 9.5).
2. **The ±34.3 Hz pair on the 5.81 singlet is not a spinning sideband.** The 7.29 line shows nothing at that offset (0.016 % vs 7.2 %), so it is specific to that proton: a satellite pair, J ≈ 68.6 Hz, intensity ~14 % total. That matches coupling to a ~16 % abundant spin-½ nucleus — 117/119Sn (16.3 % combined) is the obvious fit, 183W (14.3 %) the alternative. Worth knowing before you call that peak a plain singlet.
3. **The aliphatic envelope is ~56 H against three 1-H signals.** Either the compound is very alkyl-rich, or the sample carries a large hydrocarbon/grease load. The 0.71–1.08 and 1.12–1.64 shapes (triplets at 0.93/1.00, J 7.3, plus a broad 1.25–1.4 hump) look like a paraffin/hexanes background on top of the compound. I cannot split them without a structure — give me the SMILES and I will rescale the integrals to the H count and re-cut the regions.

```json
{"peaks": [{"shift": 7.29, "range": [7.25, 7.33], "mult": "s", "J": [], "integral": 0.77}, {"shift": 5.81, "range": [5.76, 5.87], "mult": "s", "J": [], "integral": 1.0}, {"shift": 3.72, "range": [3.64, 3.78], "mult": "d", "J": [11.2], "integral": 1.0}, {"shift": 2.95, "range": [2.88, 2.98], "mult": "ddd", "J": [9.5, 7.8, 3.0], "integral": 1.05}, {"shift": 1.78, "range": [1.64, 1.91], "mult": "m", "J": [], "integral": 6.4}, {"shift": 1.38, "range": [1.12, 1.64], "mult": "m", "J": [], "integral": 21.8}, {"shift": 0.93, "range": [0.71, 1.08], "mult": "m", "J": [], "integral": 27.7}, {"shift": 0.0, "range": [-0.05, 0.04], "mult": "s", "J": [], "integral": 0.11}]}
```