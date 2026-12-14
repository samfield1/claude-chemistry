**Spectrum** (processed in MestReNova: Advised Processing → autophase → Whittaker auto baseline → referenced to the DSS singlet at 0.000 ppm; D2O confirmed by HDO at 4.59):

![plot] /home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-183232/spectrum.png

Notes on the automated table before the compound list:
- 0.000 (s), 2.91, 1.75, 0.63 are DSS (internal standard), not compound.
- 4.59 is residual HDO.
- The 1.66–1.48 region is one methyl cluster that Mnova split into several "s" lines; I merged it into two signals (≈1.61 and ≈1.52) as a chemist would report it.
- No structure was given, so integrals are relative; I normalised to the 5.50 olefinic signal = 1.0 H (it is a broad triplet-like signal, reported by Mnova as d, J ≈ 4.2 Hz — vinyl H of a trisubstituted alkene).

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (rel.) |
|---|---|---|---|---|
| 5.50 | 5.53–5.46 | t (br) | 4.2 | 1.0 |
| 4.17 | 4.19–4.15 | d (br) | — | 0.77 |
| 3.67 | 3.68–3.66 | m | — | 0.03 (trace impurity) |
| 3.50 | 3.51–3.49 | m | — | 0.07 (trace impurity) |
| 1.61 | 1.66–1.56 | s (overlapping CH3) | — | 4.9 |
| 1.52 | 1.55–1.48 | s | — | 4.4 |
| 1.24 | 1.27–1.21 | m | — | 0.46 (impurity/aliphatic) |

Verified: processing, referencing and peak picking are Mnova output; the DSS/HDO assignments come from the tool's satellite/fine-structure checks. Inferred: which lines are impurity vs compound, and the merging of the methyl cluster — with no structure supplied the H-scaling is relative only.

```json
{"peaks": [{"shift": 5.50, "range": [5.46, 5.53], "mult": "t", "J": [4.2], "integral": 1.0}, {"shift": 4.17, "range": [4.15, 4.19], "mult": "d", "J": [], "integral": 0.77}, {"shift": 3.67, "range": [3.66, 3.68], "mult": "m", "J": [], "integral": 0.03}, {"shift": 3.50, "range": [3.49, 3.51], "mult": "m", "J": [], "integral": 0.07}, {"shift": 1.61, "range": [1.56, 1.66], "mult": "s", "J": [], "integral": 4.9}, {"shift": 1.52, "range": [1.48, 1.55], "mult": "s", "J": [], "integral": 4.4}, {"shift": 1.24, "range": [1.21, 1.27], "mult": "m", "J": [], "integral": 0.46}]}
```