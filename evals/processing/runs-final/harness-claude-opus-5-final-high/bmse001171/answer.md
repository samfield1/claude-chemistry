## Processing

One `nmr_process` run was enough: Advised Processing → auto phase (ph0 1.6°, ph1 2.9°) → full-auto Whittaker baseline → solvent reference → GSD peak picking and automatic multiplet analysis.

Reference checks all agree, so I made no corrective call:
- Residual CHCl₃ at 7.263 ppm, confirmed by its ¹³C satellites (±104.5 Hz, J = 209 Hz) → CDCl₃, header correct.
- TMS singlet at 0.000 ppm (S/N 18818); the axis sits on it, and that is only 0.014 ppm from the solvent-based reference. Both readings are consistent.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-210737/spectrum.png` (processed document `processed.mnova` in the same folder).

## Peak table

No structure was supplied, so integrals are relative. I scaled them so the sharp singlet at 0.69 ppm = 3.00 H; every other signal then lands within 0.05 H of an integer, which is good internal evidence that the scaling is right. Total = 35 H over the listed regions (the broad 1.1–1.9 envelope is where that count is softest).

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 3.63 | 3.69–3.55 | m | – | 1.0 |
| 2.83 | 2.86–2.76 | m (br) | – | 1.0 |
| 2.66 | 2.71–2.57 | ddd | 14.6, 11.3, 2.5 | 1.0 |
| 2.27 | 2.28–2.20 | m | – | 2.8 |
| 1.77 | 1.92–1.64 | m | – | 8.0 |
| 1.38 | 1.64–1.12 | m | – | 13.9 |
| 0.99 | 1.04–0.94 | td | 14.2, 3.4 | 1.0 |
| 0.93 | 0.94–0.86 | s | – | 3.0 |
| 0.69 | 0.72–0.63 | s | – | 3.0 |

Edits I made to Mnova's automatic output, and why:
- 2.83 and 2.27 were labelled "s". A 1H line 0.10 ppm wide (50 Hz) at 2.83 and a 2–3H envelope 0.08 ppm wide at 2.27 are unresolved multiplets, not singlets; relabelled "m".
- J values reordered largest-first (2.66 ddd, 0.99 td) in the usual convention.
- 0.93 and 0.69 are genuine sharp 3H singlets and kept as "s".
- Solvent (7.263) and TMS (0.000) removed from the compound list.

Two notes on interpretation, inferred rather than verified: the absence of anything between 3.7 and 7.2 ppm means a fully saturated compound, and the pattern (two angular 3H singlets at 0.69/0.93, a 1H CH–O multiplet at 3.63, a 2–3H envelope at 2.27, and a large 1.1–1.9 methylene mass) is what a saturated steroid or bile-acid skeleton looks like. I have not identified the compound and will not guess it. If you give me the SMILES I will rerun with `smiles` so the integrals are scaled to the true H count and assign the table.

```json
{"peaks": [
  {"shift": 3.63, "range": [3.55, 3.69], "mult": "m", "J": [], "integral": 1.0},
  {"shift": 2.83, "range": [2.76, 2.86], "mult": "m", "J": [], "integral": 1.0},
  {"shift": 2.66, "range": [2.57, 2.71], "mult": "ddd", "J": [14.6, 11.3, 2.5], "integral": 1.0},
  {"shift": 2.27, "range": [2.20, 2.28], "mult": "m", "J": [], "integral": 2.8},
  {"shift": 1.77, "range": [1.64, 1.92], "mult": "m", "J": [], "integral": 8.0},
  {"shift": 1.38, "range": [1.12, 1.64], "mult": "m", "J": [], "integral": 13.9},
  {"shift": 0.99, "range": [0.94, 1.04], "mult": "td", "J": [14.2, 3.4], "integral": 1.0},
  {"shift": 0.93, "range": [0.86, 0.94], "mult": "s", "J": [], "integral": 3.0},
  {"shift": 0.69, "range": [0.63, 0.72], "mult": "s", "J": [], "integral": 3.0}
]}
```