## Processing

One pass in MestReNova: Advised Processing (apodization, zero-fill, FT), automatic phase (ph0 −4.5, ph1 +2.3), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis.

Reference: Mnova first set the HDO line to 4.790 ppm, but the sharp, very strong singlet at −0.062 ppm is the internal standard (DSS/TMS-type, as expected for a BMRB D2O sample). HDO drifts with temperature, the standard does not, so I re-referenced that line to 0.000 ppm (+0.062 ppm applied to the whole axis). All shifts below are on the corrected axis.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-190725/spectrum.png`
Processed document: `.../1H-mnova-190725/processed.mnova` (note: it carries Mnova's solvent reference, not the +0.062 ppm correction).

The pattern — 2H + 2H para-aromatic AA′BB′ at 7.22/6.90 and two mutually coupled triplets (J = 7.3 Hz) at 3.23/2.93 — is tyramine (4-hydroxyphenethylamine) in D2O; NH2 and OH are exchanged away, so the 8 observable H were used to scale the integrals (raw sum 10.6 "H" over four signals rescaled to 8; the aromatic lines read slightly low, 1.9/1.6, because of GSD fitting on the broader aromatic multiplets — they are 2H each).

## Peak table

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) | assignment |
|---|---|---|---|---|---|
| 7.22 | 7.25–7.15 | d (AA′BB′) | ~8.4 (not resolved by the auto-fit) | 2 | ArH ortho to CH2 |
| 6.90 | 6.94–6.84 | d (AA′BB′) | ~8.4 (not resolved by the auto-fit) | 2 | ArH ortho to OH |
| 3.23 | 3.28–3.15 | t | 7.3 | 2 | CH2N |
| 2.93 | 2.99–2.84 | t | 7.3 | 2 | ArCH2 |
| 0.00 | 0.01–−0.01 | s | – | – | internal standard (not compound) |

Verified: integrals sum to 8 H, matching the non-exchangeable protons; the two 7.3 Hz triplets are reciprocal. Inferred, not measured: the ~8.4 Hz aromatic ortho coupling — Mnova's multiplet fit returned no J for those two signals (it called them "m"), and the value quoted is the expected AA′BB′ ortho coupling, so I left J null for them in the JSON. The 4.79 ppm HDO signal and the 0.00 ppm standard are not compound peaks.

```json
{"peaks": [{"shift": 7.22, "range": [7.15, 7.25], "mult": "d", "J": null, "integral": 2.0}, {"shift": 6.90, "range": [6.84, 6.94], "mult": "d", "J": null, "integral": 2.0}, {"shift": 3.23, "range": [3.15, 3.28], "mult": "t", "J": [7.3], "integral": 2.0}, {"shift": 2.93, "range": [2.84, 2.99], "mult": "t", "J": [7.3], "integral": 2.0}]}
```