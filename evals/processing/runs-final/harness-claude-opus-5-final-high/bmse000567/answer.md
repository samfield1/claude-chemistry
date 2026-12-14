## Processing

One pass in MestReNova (Advised Processing → auto phase → full-auto Whittaker baseline → solvent reference), then GSD peak picking and automatic multiplet analysis.

- 500 MHz (SFO1 499.842), CDCl3, NS = 4, TD 32768, SW 14.01 ppm, `zgpr` (presaturation at the carrier, 4.70 ppm — anything there would be suppressed; nothing is).
- Phase: ph0 −2.1, ph1 0.1.
- Referencing: residual CHCl3 confirmed by its 13C satellites (±104.5 Hz, J = 209 Hz) and an intense sharp line at 0.009 ppm (S/N 56000) = TMS. Both readings said the axis was +0.010 ppm high, so I set TMS to 0.000; CHCl3 then falls at 7.261.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-195757/spectrum.png` (processed document in the same folder).

## Peaks

I checked the whole window independently for anything the automated picker might have dropped: above 4× noise there is nothing between 2.0 and 5.7 ppm, nothing aromatic except CHCl3, and nothing below 1.25 except TMS. The table is complete.

Both compound lines are true singlets — at 131k zero-fill with no apodization the FWHM is 2.4 Hz (5.81) and 2.9 Hz (1.59), with no resolvable fine structure, so no J can be quoted.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (rel.) |
|---|---|---|---|---|
| 5.81 | 5.76–5.84 | s | – | 1.00 |
| 1.63 | 1.61–1.65 | s | – | 0.29 |
| 1.59 | 1.52–1.61 | s | – | 5.06 |

Not compound: 7.26 (CDCl3), 0.00 (TMS, internal standard, relative integral ≈ 6).

Caveats, separated from the measurement:
- Integrals are relative (no structure/SMILES given, so they are not scaled to an H count). Normalized to δ 5.81 = 1.00.
- The δ 1.59 line sits where H2O in CDCl3 appears (1.56). Its integral is almost certainly inflated by water and should not be taken as a compound proton count without a second sample or a D2O shake.
- 1.63 is a small separate singlet 21 Hz from 1.585, not a satellite — most likely an impurity.
- Two sharp singlets (5.81 and 1.59) with no other aliphatic or allylic signals do not add up to a single plausible structure, so I am not assigning a compound from this spectrum.

```json
{"peaks": [{"shift": 5.81, "range": [5.76, 5.84], "mult": "s", "J": [], "integral": 1.0}, {"shift": 1.63, "range": [1.61, 1.65], "mult": "s", "J": [], "integral": 0.29}, {"shift": 1.59, "range": [1.52, 1.61], "mult": "s", "J": [], "integral": 5.06}]}
```