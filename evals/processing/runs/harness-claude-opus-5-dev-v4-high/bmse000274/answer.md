**Spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-170111/spectrum.png` (Mnova document alongside it: `processed.mnova`)

Processing done in MestReNova: Advised Processing (FT + window + zero-fill), automatic phase (ph0 −0.7, ph1 +0.3), full-auto Whittaker baseline, then referencing. The header solvent D2O is confirmed by the strong HDO line at 4.82. Because HDO drifts with temperature, the axis was set on the sharp internal-standard singlet (DSS/TSP, S/N 66) at 0.000 ppm; that moved the axis +0.028 ppm.

Relative integrals come out as 0.85 : 1.66 : 1.68 : 1.68 : 2.52 : 2.51, i.e. a clean 1 : 2 : 2 : 2 : 3 : 3 (13 H, 0.84 per H). Table with integrals rounded to whole protons:

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 8.07 | 8.09–8.04 | s | – | 1 |
| 5.46 | 5.48–5.44 | s | – | 2 |
| 3.89 | 3.93–3.85 | t | 5.8 | 2 |
| 3.19 | 3.23–3.16 | t | 5.8 | 2 |
| 2.58 | 2.60–2.55 | s | – | 3 |
| 2.49 | 2.51–2.47 | s | – | 3 |

Not compound peaks: 4.82 (HDO, Mnova-classified solvent) and 0.00 (DSS/TSP internal standard).

What I verified vs. inferred:
- Verified by the software: shifts, ranges, multiplet J values, relative integrals, solvent and reference.
- Changed from Mnova's automatic output: nothing in the numbers. I only rounded integrals to whole H and moved HDO and the standard out of the compound list. The two 2 H triplets share J = 5.8 Hz, so they are a mutually coupled –CH2CH2– pair.
- Inferred, not established here: the pattern (1 H aromatic singlet, a 2 H benzylic-type singlet at 5.46, an N–CH2CH2–OH pair at 3.89/3.19, two 3 H singlets, 13 non-exchangeable H in D2O) is what thiamine gives; the thiazolium C2–H and the NH2/OH would be lost to D2O exchange. If you want that nailed down, say so and I'll run the environment/shift comparison against the structure.

```json
{"peaks": [{"shift": 8.07, "range": [8.04, 8.09], "mult": "s", "J": [], "integral": 1.0}, {"shift": 5.46, "range": [5.44, 5.48], "mult": "s", "J": [], "integral": 2.0}, {"shift": 3.89, "range": [3.85, 3.93], "mult": "t", "J": [5.8], "integral": 2.0}, {"shift": 3.19, "range": [3.16, 3.23], "mult": "t", "J": [5.8], "integral": 2.0}, {"shift": 2.58, "range": [2.55, 2.60], "mult": "s", "J": [], "integral": 3.0}, {"shift": 2.49, "range": [2.47, 2.51], "mult": "s", "J": [], "integral": 3.0}]}
```