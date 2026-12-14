## Processing

One pass in MestReNova on `./bmse000877/1H` (600 MHz, D2O, `zgcppr` = water presaturation, NS = 8, 298 K, acquired 2011-10-18): Advised Processing (window + FT), automatic phase (ph0 0.7°, ph1 1.6°), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis.

Referencing: the spectrum carries a sharp, intense singlet at the far right (S/N ≈ 5800). In a D2O metabolite sample that is DSS/TSP, and it is a better reference than HDO (which drifts with temperature), so the axis was set from it: +0.055 ppm applied to Mnova's solvent reference. On that axis HDO sits at 4.85 ppm, which confirms D2O and the correction.

Spectrum (PNG): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-203848/spectrum.png`
Processed document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-203848/processed.mnova`

All compound signals lie in a narrow 2.7–3.9 ppm window; there is nothing aromatic, olefinic, or upfield of 2.7 (other than the standard). The region 4.8–4.9 is the presaturated HDO line and is not a compound signal.

## Peak table

No structure was supplied, so integrals are relative, normalised to the smallest multiplet = 1.00. I merged Mnova's small "skipped" fragments into the contiguous multiplets they belong to (3.21–3.18 into 3.21–3.08; 2.99–2.97 into 2.99–2.90; 2.79–2.76 into 2.90–2.76) and relabelled the 2.85 envelope, which Mnova called a singlet, as a multiplet.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (rel.) |
|---|---|---|---|---|
| 3.85 | 3.88–3.83 | m (t-like) | ~5.6 | 1.00 |
| 3.15 | 3.21–3.08 | m | – | 1.92 |
| 3.05 | 3.08–3.00 | t | 5.6 | 1.31 |
| 2.94 | 2.99–2.90 | m | – | 1.30 |
| 2.85 | 2.90–2.76 | m | – | 1.03 |

Not compound: 4.85 (HDO, presaturated, distorted) and 0.00 (s, DSS/TSP internal standard).

Verified vs. inferred: the shifts, ranges, integrals and the 5.6 Hz triplet coupling come from the automated analysis of this FID. Inferred: that 3.85 is the 5.6 Hz partner of the 3.05 triplet (an –O/N–CH2CH2– pair), and that the 2.76–3.21 envelopes are overlapping multiplets rather than resolvable first-order patterns — at 600 MHz they are only ~40 Hz apart in places, so the J values there are not extractable from a 1D. The measured ratios fit 3 : 6 : 4 : 4 : 3 (20 H) to within 4 %, but I would not commit to that without the structure; give me the SMILES and I will rescale the integrals to the H count and assign.

```json
{"peaks": [{"shift": 3.85, "range": [3.88, 3.83], "mult": "m", "J": [5.6], "integral": 1.00}, {"shift": 3.15, "range": [3.21, 3.08], "mult": "m", "J": [], "integral": 1.92}, {"shift": 3.05, "range": [3.08, 3.00], "mult": "t", "J": [5.6], "integral": 1.31}, {"shift": 2.94, "range": [2.99, 2.90], "mult": "m", "J": [], "integral": 1.30}, {"shift": 2.85, "range": [2.90, 2.76], "mult": "m", "J": [], "integral": 1.03}]}
```