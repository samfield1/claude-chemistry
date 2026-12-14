## Processing

One pass in MestReNova: Advised Processing (FT with the acqus group delay, window, zero-fill), automatic phase (ph0 1.4°, ph1 3.0°), full-auto Whittaker baseline, then GSD peak picking + automatic multiplet analysis. 500 MHz, CDCl₃.

Spectrum (plot): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-212507/spectrum.png`
Processed document: `.../1H-mnova-212507/processed.mnova`

**Referencing — one judgement call.** Two internal references disagree by 0.185 ppm:

- A very sharp singlet at 0.000 ppm, S/N 16800 → TMS.
- The residual CHCl₃ line, confirmed by its ¹³C satellites at ±104.5 Hz (¹J_CH ≈ 209 Hz, diagnostic for CHCl₃), sits at 7.445 ppm, not 7.26.

I kept **TMS = 0.000** (the axis as reported above) rather than taking the tool's suggested −0.185 ppm shift, for two reasons: nothing but TMS gives a singlet of that intensity and sharpness at exactly 0, and the alkyl pair at 3.87/1.244 (d, 6.2 Hz) lands on the literature position for a CH₃–CH(O) unit (and for the isopropanol impurity, 4.0/1.22) with the TMS reference, whereas the solvent-based axis would put them at 3.69/1.06. Residual CHCl₃ moving ~0.2 ppm downfield is expected in a concentrated sample containing an H-bond acceptor (there is an OH/CH–O here), so the solvent line is the unreliable one. Consequence: **the 7.445 multiplet has the CHCl₃ residual sitting on top of it**, so its integral is not trustworthy, even though the fitted fine structure (t, 1.7 Hz) is real compound signal.

Integrals are Mnova's relative values, rescaled so the 8.07 proton = 1.00. Without a structure they cannot be pinned to an absolute H count; the ≈H column is my rounding.

## Peak table

| δ (ppm) | Range (ppm) | Mult. | J (Hz) | Integral | ≈ H |
|---|---|---|---|---|---|
| 8.070 | 8.12–8.05 | t | 1.1 | 1.00 | 1 |
| 7.445 | 7.52–7.42 | t | 1.7 | 0.96* | 1* |
| 6.779 | 6.84–6.74 | dd | 2.0, 0.8 | 0.99 | 1 |
| 3.873 | 3.94–3.82 | dqd | 8.3, 6.2, 3.8 | 1.46 | 1–1.5 |
| 2.924 | 2.96–2.88 | t | 7.1 | 3.93 | 4 |
| 1.926 | 2.00–1.85 | m (dtd-like, J_gem ≈ 14.4, 7.3, 3.8) | 14.4, 7.3, 3.8 | 2.64 | 2–3 |
| 1.798 | 1.85–1.72 | m (ddt-like, J_gem ≈ 14.1, 8.4, 6.9) | 14.1, 8.4, 6.9 | 2.27 | 2 |
| 1.293 | 1.33–1.28 | m (unresolved; overlaps the 1.244 d, likely an impurity/H₂O shoulder) | – | 0.49 | 0.5 |
| 1.244 | 1.27–1.13 | d | 6.2 | 7.10 | 7 |

\* δ 7.445 is coincident with the ¹³C-satellite-confirmed residual CHCl₃; the integral is inflated by solvent.

Not listed as compound: TMS 0.000 (reference), residual CHCl₃ under 7.445.

Structural reading, offered as inference only: the 1.244 d (6.2 Hz) + 3.873 dqd pair is a CH₃–CH(O)– coupled to a diastereotopic CH₂ (3.8 and 8.3 Hz), with the geminal partners at 1.93/1.80 (J_gem ≈ 14.2 Hz); the 2.92 t (7.1 Hz) is a CH₂ next to an unsubstituted CH₂; the three low-field 1H signals show only small (1–2 Hz) couplings, i.e. no ortho relationship — a meta-type or heteroaromatic (furan/pyrazole/1,3,5-pattern) arrangement. Part of the 1.24/3.87 intensity may be a 2-propanol impurity. Give me the structure and I will rescale the integrals to the H count and assign.

```json
{"peaks": [{"shift": 8.070, "range": [8.05, 8.12], "mult": "t", "J": [1.1], "integral": 1.00}, {"shift": 7.445, "range": [7.42, 7.52], "mult": "t", "J": [1.7], "integral": 0.96}, {"shift": 6.779, "range": [6.74, 6.84], "mult": "dd", "J": [2.0, 0.8], "integral": 0.99}, {"shift": 3.873, "range": [3.82, 3.94], "mult": "dqd", "J": [8.3, 6.2, 3.8], "integral": 1.46}, {"shift": 2.924, "range": [2.88, 2.96], "mult": "t", "J": [7.1], "integral": 3.93}, {"shift": 1.926, "range": [1.85, 2.00], "mult": "m", "J": [14.4, 7.3, 3.8], "integral": 2.64}, {"shift": 1.798, "range": [1.72, 1.85], "mult": "m", "J": [14.1, 8.4, 6.9], "integral": 2.27}, {"shift": 1.293, "range": [1.28, 1.33], "mult": "m", "J": [], "integral": 0.49}, {"shift": 1.244, "range": [1.13, 1.27], "mult": "d", "J": [6.2], "integral": 7.10}]}
```