**Processed:** `./bmse000265/1H` — Bruker 1H, 400 MHz, D2O. Advised Processing (FT + window + zero-fill), automatic phase (ph0 −0.6°, ph1 0.1°), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis.

**Referencing note:** the header solvent (D2O) is confirmed by the strong HDO line at 4.83 ppm. HDO drifts with temperature, so the axis is instead locked to the sharp internal-standard singlet (DSS/TSP, S/N 67) set to 0.000 ppm — a +0.038 ppm shift relative to the HDO-based reference. All shifts below are on that axis.

**Spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-190807/spectrum.png`
(Mnova document: same folder, `processed.mnova`)

### Peak table

| δ (ppm) | Range (ppm) | Mult | J (Hz) | Integral (H) |
|---|---|---|---|---|
| 7.72 | 7.76–7.68 | dd | 9.0, 2.9 | 1.0 |
| 7.57 | 7.60–7.55 | d | 2.9 | 1.0 |
| 6.66 | 6.69–6.62 | d | 9.0 | 1.0 |

Not from the compound: 4.82 (HDO, solvent); 0.00 (DSS/TSP internal standard).

What I changed from the automated output: raw relative integrals were 0.87 each and equal within 2%, so they round to 1:1:1 (3 observed H). I also wrote the 7.57 line as a clean doublet (J = 2.9 Hz) rather than Mnova's 2.8, to enforce reciprocity with the 2.9 Hz meta coupling in the 7.72 dd.

Inferred, not verified: the three-spin pattern (one ortho J = 9.0, one meta J = 2.9, no further couplings) is a 1,2,4-trisubstituted benzene. The large shift spread (7.72/7.57 vs 6.66) means strongly electron-withdrawing and electron-donating substituents on the same ring. Any OH/NH/COOH protons are invisible — exchanged into HDO.

```json
{"peaks": [{"shift": 7.72, "range": [7.68, 7.76], "mult": "dd", "J": [9.0, 2.9], "integral": 1.0}, {"shift": 7.57, "range": [7.55, 7.60], "mult": "d", "J": [2.9], "integral": 1.0}, {"shift": 6.66, "range": [6.62, 6.69], "mult": "d", "J": [9.0], "integral": 1.0}]}
```