## Processing

One pass in MestReNova: Advised Processing (FT with the acqus parameters, window, zero‑fill), automatic phase (ph0 −1.7, ph1 −1.9), full‑auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis. 500 MHz, CDCl₃.

**Referencing.** Mnova's solvent reference put the residual CHCl₃ at 7.26, but the check flagged that it could not confirm that line by its ¹³C satellites. There is a sharp singlet at −0.013 ppm, i.e. TMS. I re-referenced on TMS (+0.013 ppm to the axis). The two readings disagree by only 0.013 ppm (6.5 Hz), so the axis is solid either way; the table below is the TMS-referenced one.

**Spectrum (plot):** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-210259/spectrum.png`
**Mnova document:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-210259/processed.mnova`

## Integration scale

No structure was given, so the integrals are relative. The compound lines (excluding TMS at 0.00 and CHCl₃ at 7.27) normalise cleanly on a unit of 0.61 relative units per proton, giving whole numbers for every line and a total of **18 H**. That is the scaling used below; if you tell me the structure I'll rescale.

## Peak table

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 9.64 | 9.64–9.63 | br s | – | 0.2 (impurity, see note) |
| 7.27 | 7.28–7.27 | s | – | – (residual CHCl₃) |
| 6.47 | 6.52–6.46 | br s | – | 1 |
| 2.73 | 2.79–2.66 | m | – | 2 |
| 2.00 | 2.04–1.96 | t | 11.5 | 1 |
| 1.91 | 1.93–1.89 | m | – | 1 |
| 1.76 | 1.79–1.73 | m | – | 1 |
| 1.59 | 1.62–1.56 | d | 13.9 | 1 |
| 1.21 | 1.25–1.16 | m | – | 1 |
| 1.13 | 1.15–1.10 | s | – | 3 |
| 1.07 | 1.10–1.02 | m | – | 6 |
| 0.95 | 0.97–0.93 | m | – | 1 |
| 0.00 | 0.01–−0.02 | s | – | – (TMS) |

Touch-ups I made to Mnova's automatic output, and why:

- **7.27 and 0.00** moved out of the compound list: residual CHCl₃ and TMS.
- **9.64**, 0.2 H, is a trace aldehyde-region impurity, not a stoichiometric proton of the main compound. Kept, flagged.
- **6.47** is 30 Hz wide with no resolved coupling — a broad singlet (OH/NH or a lone olefinic H), not a sharp s.
- **2.73**: Mnova fitted "d, J = 10.4" across a 65 Hz window holding 2 H. That J is a deconvolution artefact of two overlapping one-proton signals; reported as m.
- **1.07**: "d, J = 10.4" over a 40 Hz window with 6 H is likewise not a doublet — most consistent with two methyl singlets ~10 Hz apart (plus a ring H underneath). Reported as m; a resolution-enhanced plot or a ¹³C/HSQC would separate them.
- **1.59** (d, 13.9) and **2.00** (t, 11.5) are kept as fitted: these are geminal/axial couplings of a rigid ring and are real. The 1.59 line is more likely the upfield half of a dd whose second, small coupling is unresolved.
- **0.995** (0.03 rel.) dropped — a shoulder on the 1.07 envelope, below 0.1 H.

Caveat: the 1.0–1.3 ppm region is heavily overlapped, so the 1 H / 3 H / 6 H split there rests on the normalisation, not on resolved lines.

```json
{"peaks": [{"shift": 9.64, "range": [9.64, 9.63], "mult": "br s", "J": [], "integral": 0.2}, {"shift": 6.47, "range": [6.52, 6.46], "mult": "br s", "J": [], "integral": 1.0}, {"shift": 2.73, "range": [2.79, 2.66], "mult": "m", "J": [], "integral": 2.0}, {"shift": 2.00, "range": [2.04, 1.96], "mult": "t", "J": [11.5], "integral": 1.0}, {"shift": 1.91, "range": [1.93, 1.89], "mult": "m", "J": [], "integral": 1.0}, {"shift": 1.76, "range": [1.79, 1.73], "mult": "m", "J": [], "integral": 1.0}, {"shift": 1.59, "range": [1.62, 1.56], "mult": "d", "J": [13.9], "integral": 1.0}, {"shift": 1.21, "range": [1.25, 1.16], "mult": "m", "J": [], "integral": 1.0}, {"shift": 1.13, "range": [1.15, 1.10], "mult": "s", "J": [], "integral": 3.0}, {"shift": 1.07, "range": [1.10, 1.02], "mult": "m", "J": [], "integral": 6.0}, {"shift": 0.95, "range": [0.97, 0.93], "mult": "m", "J": [], "integral": 1.0}]}
```