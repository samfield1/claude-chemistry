## Processing

One pass in MestReNova on `./bmse000206/1H`: Advised Processing (window + FT), automatic phase (ph0 −0.6, ph1 +0.2), full‑auto Whittaker baseline, then referencing. The header solvent (D2O) is confirmed by the strong HDO line at 4.83 ppm; since HDO drifts with temperature, the axis was set on the sharp internal‑standard singlet at 0.000 ppm (DSS/TSP, S/N 73), a +0.038 ppm correction to Mnova's solvent reference.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-190456/spectrum.png`
Processed document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-190456/processed.mnova`

## Peak table

Relative integrals came out 0.88 : 2.64 : 2.65 : 2.66, i.e. 1 : 3 : 3 : 3; I rounded to whole protons (10 H total). The sub‑hertz "t, 0.8 / d, 0.9" that Mnova's GSD attached to each line is lineshape fitting noise, not coupling — all four signals are singlets (the 7.88 line is an isolated aromatic/imidazole CH, the other three are N‑CH3 or O‑CH3 type methyls).

| δ (ppm) | Range (ppm) | Mult. | J (Hz) | Integral (H) |
|---|---|---|---|---|
| 7.88 | 7.90–7.85 | s | – | 1 |
| 3.88 | 3.91–3.85 | s | – | 3 |
| 3.40 | 3.43–3.37 | s | – | 3 |
| 3.23 | 3.27–3.21 | s | – | 3 |

Not compound: 4.83 (HDO, solvent), 0.00 (DSS/TSP reference standard).

Inferred, not verified from the data alone: a 1H singlet at 7.88 with three 3H singlets at 3.88/3.40/3.23 in D2O is the classic caffeine pattern (H‑8 plus N1/N3/N7 methyls, 10 H = C8H10N4O2). If you want that confirmed, a 13C or HSQC on the same sample would settle it; I did not check the BMRB entry metadata.

```json
{"peaks": [{"shift": 7.88, "range": [7.85, 7.90], "mult": "s", "J": [], "integral": 1.0}, {"shift": 3.88, "range": [3.85, 3.91], "mult": "s", "J": [], "integral": 3.0}, {"shift": 3.40, "range": [3.37, 3.43], "mult": "s", "J": [], "integral": 3.0}, {"shift": 3.23, "range": [3.21, 3.27], "mult": "s", "J": [], "integral": 3.0}]}
```