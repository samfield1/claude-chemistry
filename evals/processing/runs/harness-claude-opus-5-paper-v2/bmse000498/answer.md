**Processing.** One pass of Advised Processing (FT with the acquisition's apodisation, auto phase ph0 = 0.9, ph1 = −0.1), full-auto Whittaker baseline, then referencing.

**Reference/solvent note (worth reading before you trust the axis):** the acqus header says D₂O, but there is no residual HOD line and there *is* a CDCl₃ line confirmed by its ¹³C satellites (±104.5 Hz). The sample is in CDCl₃ and the header is wrong. TMS sat at +0.037 ppm in the raw referencing; moving it to 0.000 puts the satellite-confirmed CHCl₃ line at 7.267 (0.007 ppm from 7.26), so the two independent references agree. Final axis is TMS = 0.00.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-143237/spectrum.png` (Mnova doc alongside it if you want to retouch by hand).

**Peak table** (500 MHz, CDCl₃, TMS = 0.00)

| δ (ppm) | range | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 4.11 | 4.13–4.08 | q (narrow) | 2.9 | 1 |
| 1.84 | 1.88–1.79 | dq | 13.8, 3.4 | 1 |
| 1.70 | 1.78–1.63 | m | – | 3 |
| 1.53 | 1.59–1.46 | m (d of hept) | 9.3, 6.6 | 1 |
| 1.26 | 1.31–1.21 | m | – | 2 |
| 1.09 | 1.13–1.04 | ddd | 14.1, 12.2, 2.5 | 1 |
| 0.89 | 0.98–0.80 | m (3 overlapping CH₃ d, J ≈ 6.6, + 1 ring CH) | ~6.6 | 11 |

Not from the compound: TMS at 0.00, CHCl₃ at 7.27, and a water/OH line at 1.66 that falls inside the 1.78–1.63 region (which is why that region reads 3H rather than 2H).

What I verified vs. inferred: the shifts, multiplicities, J values and raw relative integrals are Mnova's automatic multiplet analysis on the processed data. The absolute H scaling is *inferred* — I normalised to 20 H assuming a C₁₀H₂₀O menthol-type alcohol, because the three doublet methyls plus a narrow (J ≈ 2.9 Hz, i.e. equatorial) carbinol quartet at 4.11 is that skeleton with the OH equatorial-H arrangement of neomenthol rather than menthol (menthol's carbinol H is axial, td, J ≈ 10, 10, 4 at 3.40). I did not confirm the identity independently — give me the formula and I'll rescale. On that scaling the 0.80–0.98 envelope comes out ~1.5–2 H heavy relative to the 9 H of methyls + 1 ring CH expected there, so there is overlapping extra intensity (OH and/or a minor impurity) under it.

```json
{"peaks": [
  {"shift": 4.105, "range": [4.08, 4.13], "mult": "q", "J": [2.9], "integral": 1.0},
  {"shift": 1.836, "range": [1.79, 1.88], "mult": "dq", "J": [13.8, 3.4], "integral": 1.0},
  {"shift": 1.702, "range": [1.63, 1.78], "mult": "m", "J": [], "integral": 3.0},
  {"shift": 1.525, "range": [1.46, 1.59], "mult": "m", "J": [9.3, 6.6], "integral": 1.0},
  {"shift": 1.262, "range": [1.21, 1.31], "mult": "m", "J": [], "integral": 2.0},
  {"shift": 1.088, "range": [1.04, 1.13], "mult": "ddd", "J": [14.1, 12.2, 2.5], "integral": 1.0},
  {"shift": 0.886, "range": [0.80, 0.98], "mult": "m", "J": [6.6], "integral": 11.0}
]}
```