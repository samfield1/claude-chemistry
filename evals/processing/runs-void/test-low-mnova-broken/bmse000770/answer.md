**Processed** (one MestReNova pass: Advised Processing → autophase ph0 −5.0/ph1 +2.3 → Whittaker auto baseline → referenced on the CD3OD residual at 3.31 ppm). 500 MHz, CD3OD.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-174740/spectrum.png`
(Mnova doc: same folder, `processed.mnova`)

Integrals are relative (no structure given). I scaled them on the assumption that the three aromatic signals are a monosubstituted-phenyl 2:2:1 set, which the raw ratios (37.2 : 37.8 : 16.3 ≈ 2.3 : 2.3 : 1) support; everything else follows from that unit and comes out at clean 1H values.

| δ (ppm) | range | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 7.28 | 7.31–7.25 | m | – | 2.0 |
| 7.10 | 7.12–7.08 | m | – | 2.0 |
| 7.00 | 7.02–6.98 | m | – | 1.0 |
| 3.88 | 3.92–3.87 | m | – | 1.0 |
| 3.71 | 3.73–3.68 | m | – | 1.0 |
| 3.46 | 3.50–3.38 | m | – | 4.5 |
| 2.16 | 2.16–2.13 | m | – | 0.3 (impurity) |

Not compound peaks: 4.92 (HDO) and 3.31 (CD3OD residual, used as reference).

What I verified vs. inferred: the processing, referencing, peak positions and raw integral areas come from the run. The 2:2:1 aromatic assumption, and hence the absolute H scaling, is my inference. Mnova's automatic multiplet analysis was skipped on every signal, so I have **no measured J values** — I am not going to invent them. The 3.88/3.71 pair at 1H each looks like a diastereotopic CH2 (expect Jgem 11–14 Hz) and 3.46 is a congested multi-proton region that probably hides more than one environment. If you want J's, I can re-run with the structure supplied so the multiplet fitting has something to key on, or expand those regions by hand.

```json
{"peaks": [{"shift": 7.279, "range": [7.25, 7.31], "mult": "m", "J": [], "integral": 2.0}, {"shift": 7.102, "range": [7.08, 7.12], "mult": "m", "J": [], "integral": 2.0}, {"shift": 7.001, "range": [6.98, 7.02], "mult": "m", "J": [], "integral": 1.0}, {"shift": 3.883, "range": [3.87, 3.92], "mult": "m", "J": [], "integral": 1.0}, {"shift": 3.711, "range": [3.68, 3.73], "mult": "m", "J": [], "integral": 1.0}, {"shift": 3.463, "range": [3.38, 3.50], "mult": "m", "J": [], "integral": 4.5}, {"shift": 2.156, "range": [2.13, 2.16], "mult": "m", "J": [], "integral": 0.3}]}
```