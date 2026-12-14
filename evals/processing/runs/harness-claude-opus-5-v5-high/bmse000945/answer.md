## Processing

One pass of Advised Processing in MestReNova: FT with the acquisition-matched window, automatic phase (ph0 1.2, ph1 1.9), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis. 500 MHz, CDCl₃.

Plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-185343/spectrum.png`
Document: `.../1H-mnova-185343/processed.mnova`

**Reference — I kept TMS at 0.000, against the tool's satellite check.** The checks flagged a "CHCl₃" line at 7.550 ppm on the strength of a ±104.5 Hz pair and asked for a −0.29 ppm shift of the axis. I rejected that: 7.550 sits inside the crowded 4H aromatic multiplet, where a coincidental line pair at ±0.21 ppm is cheap, and the alternative reading is fully self-consistent — with TMS (S/N 10⁸, i.e. a deliberate 0.03% internal standard) at 0.000, the small isolated 0.15H singlet lands at 7.268, exactly where residual CHCl₃ belongs. Two independent lines then agree. Shifting the axis by −0.29 would have put CHCl₃ at 6.98 and TMS at −0.29, which is not possible.

The peak pattern and integrals correspond to flavone (2-phenyl-4H-chromen-4-one, C₁₅H₁₀O₂, 10 H); integrals are scaled to 10 H and rounded.

## Peak table

| δ (ppm) | range (ppm) | mult | J (Hz) | integral | assignment |
|---|---|---|---|---|---|
| 8.24 | 8.31–8.21 | dd | 7.9, 1.8 | 1H | H-5 (peri to C=O) |
| 7.94 | 8.01–7.89 | m (dd-like) | ~7.6, 1.8 | 2H | phenyl *ortho* |
| 7.70 | 7.76–7.67 | ddd | 8.6, 7.1, 1.7 | 1H | H-7 |
| 7.55 | 7.63–7.49 | m | — | 4H | H-8 + phenyl *meta*/*para* |
| 7.42 | 7.47–7.39 | ddd | 8.1, 7.0, 1.1 | 1H | H-6 |
| 6.84 | 6.87–6.82 | s | — | 1H | H-3 (vinylic) |

Couplings are reciprocal as they should be: H-6/H-7 7.0–7.1, H-7/H-8 8.6, H-5/H-6 7.9–8.1.

Excluded from the compound list (Mnova picked them, they are not flavone): 7.27 (0.15H, residual CHCl₃), 6.96 (0.04H, trace impurity), 1.88 (0.12H, water/trace), 0.00 (TMS). The 7.55 multiplet is the only region I would check by hand if you need H-8 resolved — a 1D expansion or a COSY separates the benzopyranone H-8 doublet (~8.4 Hz) from the three phenyl protons.

```json
{"peaks": [{"shift": 8.24, "range": [8.21, 8.31], "mult": "dd", "J": [7.9, 1.8], "integral": 1.0}, {"shift": 7.94, "range": [7.89, 8.01], "mult": "m", "J": [], "integral": 2.0}, {"shift": 7.70, "range": [7.67, 7.76], "mult": "ddd", "J": [8.6, 7.1, 1.7], "integral": 1.0}, {"shift": 7.55, "range": [7.49, 7.63], "mult": "m", "J": [], "integral": 4.0}, {"shift": 7.42, "range": [7.39, 7.47], "mult": "ddd", "J": [8.1, 7.0, 1.1], "integral": 1.0}, {"shift": 6.84, "range": [6.82, 6.87], "mult": "s", "J": [], "integral": 1.0}]}
```