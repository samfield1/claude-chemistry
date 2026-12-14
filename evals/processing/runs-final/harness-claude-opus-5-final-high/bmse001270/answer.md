## Processing

One pass in MestReNova (Advised Processing → auto phase → full-auto Whittaker baseline → reference), then GSD peak picking and automatic multiplet analysis.

- FT/apodisation: Mnova Advised Processing, 1H
- Phase: automatic, ph0 −5.0, ph1 3.1
- Baseline: Whittaker, auto
- Referencing: the automatic solvent reference landed on the line at 7.26, but that line has **no 13C satellites** at ±104.5 Hz even though its S/N (1.4 × 10⁴) would show them easily — it is a compound aromatic proton, not residual CHCl₃. There is an intense sharp singlet at 0.030 (S/N 2.8 × 10⁴) = TMS. I re-referenced on TMS (0.030 → 0.000), which shifts the whole axis −0.030 ppm. All values below are on the TMS scale.
- 500 MHz, header solvent CDCl₃ (consistent; residual CHCl₃ is buried under the 7.21–7.28 multiplet).

Spectrum (plot): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-211638/spectrum.png`
Processed document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-211638/processed.mnova` (note: it carries Mnova's own solvent reference, so it reads 0.030 ppm higher than the table).

## Peak table

No structure/formula was given, so integrals are relative. Mnova's normalisation already comes out close to a 1H unit; I scaled so that a single proton = 1.00 (×1.105 on the raw values) and rounded.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 7.47 | 7.50–7.44 | m (probably d, J ≈ 7.8) | – | 1 |
| 7.24 | 7.28–7.21 | m (probably d, J ≈ 8.0) | – | 1 |
| 7.14 | 7.19–7.09 | m (2 overlapping t) | – | 2 |
| 6.12 | 6.15–6.10 | s | – | 1 |
| 4.43 | 4.50–4.36 | m | – | 2 |
| 4.15 | 4.20–4.12 | d | 2.6 | 1 |
| 3.35 | 3.40–3.31 | m | – | 1 |
| 3.25 | 3.31–3.20 | ddd | 13.7, 11.4, 5.3 | 1 |
| 3.03 | 3.09–2.97 | dddd | 16.2, 11.4, 6.0, 2.7 | 1 |
| 2.62 | 2.69–2.56 | dd (2 overlapping H) | 9.2, 2.8 | 2 |
| 2.50 | 2.55–2.46 | ddd | 16.3, 5.1, 2.3 | 1 |
| 1.91 | 2.00–1.82 | m | – | 2 |
| 1.72 | 1.79–1.65 | m | – | 1 |
| 1.52 | 1.59–1.47 | dd | 13.7, 3.5 | 1 |
| 1.40 | 1.47–1.36 | t | 7.1 | 3 |
| 1.01 | 1.11–0.96 | m (contains a CH₃ t) | – | 3 |
| 0.00 | 0.01–(−0.01) | s | – | – (TMS, excluded) |

Total 25 H of compound signal (TMS removed from the compound list).

What I checked and what I inferred:
- Verified by the data: the J reciprocities are self-consistent — 13.7 Hz links 3.25 and 1.52 (a geminal pair), 16.2/16.3 Hz links 3.03 and 2.50 (a second geminal pair), 11.4 Hz links 3.25 and 3.03.
- Inferred/uncertain: the two aromatic multiplets at 7.47 and 7.24 are almost certainly doublets but Mnova did not resolve them cleanly; I did not relabel them with a fitted J. Mnova's "qdd 13.3, 7.7, 3.2" at 1.72 is an overlap artefact over a 0.14 ppm window — I call it m.
- The 1.40 (t) and 1.01 multiplets both integrate ~15–20 % high against the 1H lines (raw 3.34 and 3.50 vs ~0.90 per proton). Either an extra proton is buried near 1.01, or the baseline under those two regions is slightly high. The 1.47–1.59 window can also contain H₂O (1.56 in CDCl₃), which would inflate the 1.52 dd. Give me the molecular formula and I will re-normalise properly.

```json
{"peaks": [{"shift": 7.47, "range": [7.44, 7.50], "mult": "m", "J": [], "integral": 1.0}, {"shift": 7.24, "range": [7.21, 7.28], "mult": "m", "J": [], "integral": 1.0}, {"shift": 7.14, "range": [7.09, 7.19], "mult": "m", "J": [], "integral": 2.0}, {"shift": 6.12, "range": [6.10, 6.15], "mult": "s", "J": [], "integral": 1.0}, {"shift": 4.43, "range": [4.36, 4.50], "mult": "m", "J": [], "integral": 2.0}, {"shift": 4.15, "range": [4.12, 4.20], "mult": "d", "J": [2.6], "integral": 1.0}, {"shift": 3.35, "range": [3.31, 3.40], "mult": "m", "J": [], "integral": 1.0}, {"shift": 3.25, "range": [3.20, 3.31], "mult": "ddd", "J": [13.7, 11.4, 5.3], "integral": 1.0}, {"shift": 3.03, "range": [2.97, 3.09], "mult": "dddd", "J": [16.2, 11.4, 6.0, 2.7], "integral": 1.0}, {"shift": 2.62, "range": [2.56, 2.69], "mult": "dd", "J": [9.2, 2.8], "integral": 2.0}, {"shift": 2.50, "range": [2.46, 2.55], "mult": "ddd", "J": [16.3, 5.1, 2.3], "integral": 1.0}, {"shift": 1.91, "range": [1.82, 2.00], "mult": "m", "J": [], "integral": 2.0}, {"shift": 1.72, "range": [1.65, 1.79], "mult": "m", "J": [], "integral": 1.0}, {"shift": 1.52, "range": [1.47, 1.59], "mult": "dd", "J": [13.7, 3.5], "integral": 1.0}, {"shift": 1.40, "range": [1.36, 1.47], "mult": "t", "J": [7.1], "integral": 3.0}, {"shift": 1.01, "range": [0.96, 1.11], "mult": "m", "J": [], "integral": 3.0}]}
```