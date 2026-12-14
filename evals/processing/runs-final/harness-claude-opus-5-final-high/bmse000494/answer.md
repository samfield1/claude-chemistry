## Processing

One `nmr_process` run (Advised Processing → autophase → Whittaker auto baseline → GSD peak pick + automatic multiplets), then referencing fixed by hand:

- **Header solvent is wrong.** It says D2O, but there is no HDO line at 4.79. There is a 0.09 H singlet at 7.30 and a strong sharp singlet near 0.04 — residual CHCl₃ + TMS. Solvent set to **CDCl₃**.
- **Axis offset.** After Mnova's own solvent reference the TMS line still reads +0.035 and CHCl₃ +0.040 relative to where they belong; the two agree, so the axis is **0.037 ppm too high**. I applied −0.037 ppm to the shifts and ranges below (the tool's own re-reference call over- then under-shot; the correction is arithmetic on a well-defined pair of internal standards, so I did it explicitly rather than iterating further). With it, CHCl₃ = 7.263 and TMS = 0.000.
- Plot (final processing): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-192919/spectrum.png` — shifts on that image still carry the +0.037 offset.

**Compound: ergosterol** (BMSE000494), C₂₈H₄₄O, 44 H. The 5,7-diene pair (dd, J = 5.7, 2.5), the 22E olefin 2 H at 5.20, the 3α-H tt (J = 11.3, 4.3), one methyl singlet + three methyl doublets fit it; integrals are scaled to 44 H on that basis.

## Peak table (1H, 500 MHz, CDCl₃)

| δ (ppm) | range | mult | J (Hz) | int (H) | assignment |
|---|---|---|---|---|---|
| 5.57 | 5.59–5.50 | dd | 5.7, 2.5 | 1 | H-6 |
| 5.38 | 5.41–5.32 | dd | 5.7, 2.8 | 1 | H-7 |
| 5.20 | 5.26–5.10 | m (AB of trans CH=CH, J ≈ 15.3, 7.5) | – | 2 | H-22, H-23 |
| 3.64 | 3.68–3.55 | tt | 11.3, 4.3 | 1 | H-3α (axial) |
| 2.47 | 2.50–2.39 | ddd | 14.4, 4.8, 2.4 | 1 | H-4β |
| 2.28 | 2.33–2.21 | m | – | 1 | H-4α |
| 2.03 | 2.10–1.93 | m | – | 3 | H-9, H-14, H-16a |
| 1.87 | 1.93–1.80 | m | – | 4 | ring CH/CH₂ |
| 1.67 | 1.80–1.54 | m | – | 5 | ring CH₂ + OH |
| 1.48 | 1.54–1.42 | m | – | 2 | ring CH₂ |
| 1.31 | 1.42–1.15 | m | – | 5 | ring CH₂, H-25 |
| 1.035 | 1.06–0.97 | d | 6.6 | 3 | 21-CH₃ |
| 0.92 | 0.97–0.86 | s + d (J ≈ 6.8) overlapped | – | 6 | 19-CH₃ (s) + 28-CH₃ (d) |
| 0.81 | 0.86–0.72 | 2 × d | 6.8 | 6 | 26-CH₃, 27-CH₃ |
| 0.63 | 0.65–0.54 | s | – | 3 | 18-CH₃ |

Not compound: 7.263 (CHCl₃), 0.000 (TMS). The 0.72 and 0.54 "peaks" Mnova listed (0.05–0.10 H) are shoulders of the adjacent methyl multiplets, not separate signals. The OH is not resolved; it sits under the 1.54–1.80 envelope (that region integrates ~1 H high for the carbon skeleton alone).

Verified: FT/phase/baseline/peak-pick by Mnova; solvent identity and the 0.037 ppm offset from the CHCl₃/TMS pair; formula and H count from the SMILES. Inferred, not proven by this 1D: the H-6/H-7 ordering and the individual methyl assignments (taken from standard ergosterol assignments); a COSY/HSQC would settle them.

```json
{"peaks": [
 {"shift": 5.57, "range": [5.59, 5.50], "mult": "dd", "J": [5.7, 2.5], "integral": 1.0},
 {"shift": 5.38, "range": [5.41, 5.32], "mult": "dd", "J": [5.7, 2.8], "integral": 1.0},
 {"shift": 5.20, "range": [5.26, 5.10], "mult": "m", "J": [], "integral": 2.0},
 {"shift": 3.64, "range": [3.68, 3.55], "mult": "tt", "J": [11.3, 4.3], "integral": 1.0},
 {"shift": 2.47, "range": [2.50, 2.39], "mult": "ddd", "J": [14.4, 4.8, 2.4], "integral": 1.0},
 {"shift": 2.28, "range": [2.33, 2.21], "mult": "m", "J": [], "integral": 1.0},
 {"shift": 2.03, "range": [2.10, 1.93], "mult": "m", "J": [], "integral": 3.0},
 {"shift": 1.87, "range": [1.93, 1.80], "mult": "m", "J": [], "integral": 4.0},
 {"shift": 1.67, "range": [1.80, 1.54], "mult": "m", "J": [], "integral": 5.0},
 {"shift": 1.48, "range": [1.54, 1.42], "mult": "m", "J": [], "integral": 2.0},
 {"shift": 1.31, "range": [1.42, 1.15], "mult": "m", "J": [], "integral": 5.0},
 {"shift": 1.035, "range": [1.06, 0.97], "mult": "d", "J": [6.6], "integral": 3.0},
 {"shift": 0.92, "range": [0.97, 0.86], "mult": "m", "J": [], "integral": 6.0},
 {"shift": 0.81, "range": [0.86, 0.72], "mult": "d", "J": [6.8], "integral": 6.0},
 {"shift": 0.63, "range": [0.65, 0.54], "mult": "s", "J": [], "integral": 3.0}
]}
```