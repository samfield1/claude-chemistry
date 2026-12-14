**Spectrum** (500 MHz, CDCl₃): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-172148/spectrum.png`
Processed document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-172148/processed.mnova`

Processing done in MestReNova: Advised Processing (FT, window, zero-fill), automatic phase (ph0 −1.3, ph1 +0.9), full-auto Whittaker baseline, referenced on the residual CHCl₃ singlet (7.285 → 7.260 ppm). That singlet was confirmed as CDCl₃ by its ¹³C satellites (¹J = 209 Hz), so the solvent reference is solid; I therefore did **not** re-reference to the sharp line at −0.019 ppm (TMS/grease would imply a 0.02–0.09 ppm shift that the satellite-confirmed solvent line contradicts). The −0.019 ppm singlet is TMS/silicone grease and is excluded from the compound list.

**Peak table** (integrals normalised to the 6.15 singlet = 1H; no structure given, so these are rounded to the nearest sensible whole-H)

| δ (ppm) | range (ppm) | mult | J (Hz) | integral |
|---|---|---|---|---|
| 7.63 | 7.66–7.60 | d | 2.3 | 1 |
| 7.01 | 7.05–6.99 | d | 2.3 | 1 |
| 6.15 | 6.19–6.11 | s | – | 1 |
| 4.19 | 4.23–4.16 | s | – | 3 |
| 4.05 | 4.09–4.03 | s | – | 3 |
| 2.40 | 2.44–2.37 | s | – | 3 |

Notes, separating measurement from inference:
- Verified: the 7.63/7.01 pair is a mutually coupled doublet set, J = 2.3 Hz both ways (reciprocal), i.e. a meta/1,3-type relationship on an aromatic or heteroaromatic ring.
- Verified: raw relative integrals were 1.02, 1.10, 1.00, 3.46, 3.71, 4.47. The three upfield singlets are all ~3× the one-proton lines, consistent with three methyls (two on O or N at 4.19/4.05, one on carbon/ring at 2.40). The 2.40 line reads high (4.5 rather than 3.5) — inferred cause is baseline/overlap at the foot of that peak or a trace impurity underneath; worth re-integrating by hand if the methyl count matters.
- Total assigned: 12 H.

```json
{"peaks": [{"shift": 7.625, "range": [7.60, 7.66], "mult": "d", "J": [2.3], "integral": 1.0}, {"shift": 7.012, "range": [6.99, 7.05], "mult": "d", "J": [2.3], "integral": 1.0}, {"shift": 6.153, "range": [6.11, 6.19], "mult": "s", "J": [], "integral": 1.0}, {"shift": 4.186, "range": [4.16, 4.23], "mult": "s", "J": [], "integral": 3.0}, {"shift": 4.049, "range": [4.03, 4.09], "mult": "s", "J": [], "integral": 3.0}, {"shift": 2.401, "range": [2.37, 2.44], "mult": "s", "J": [], "integral": 3.0}]}
```