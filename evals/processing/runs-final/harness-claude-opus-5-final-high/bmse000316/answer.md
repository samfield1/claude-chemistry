**Processed spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-191005/spectrum.png` (Mnova document alongside it at `processed.mnova`).

What was done, in one pass in MestReNova: Advised Processing (window + FT + zero-fill), automatic phase (ph0 +0.6, ph1 0.0), full-auto Whittaker baseline, then referencing. The header says D2O; there is a sharp singlet at −0.014 ppm with S/N 441, i.e. the internal standard (DSS/TMS in these BMRB metabolomics samples), so the axis was set on that rather than on the temperature-sensitive HDO line. HDO appears at 4.79 ppm and is excluded from the table.

Identity (inferred, not given): the 500 MHz D2O spectrum — 3 aromatic H in a 1,2-dihydroxy-4-substituted pattern, a benzylic CH–OH dd at 4.93, a CH2 at 3.27, an N–CH3 singlet at 2.76 — is epinephrine (adrenaline), which is the BMSE000316 compound. Integrals below are scaled to its 9 non-exchangeable H (OH/NH exchange away in D2O).

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) | assignment |
|---|---|---|---|---|---|
| 6.94 | 6.97–6.91 | m (overlapping d + d) | ~8.3, ~2.1 | 2.0 | H5 (d, 8.3) + H2 (d, 2.1) |
| 6.86 | 6.88–6.83 | dd | 8.3, 2.1 | 1.0 | H6 |
| 4.93 | 4.96–4.90 | dd | 7.6, 5.3 | 1.0 (measures 0.45) | Ar–CH(OH) |
| 3.27 | 3.32–3.22 | m (2 overlapping dd) | — | 2.3 | CH2–NH2+ (diastereotopic) |
| 2.76 | 2.77–2.73 | s | — | 3.3 | N–CH3 |

Notes on the touch-ups I made to the automatic table:
- The 4.93 dd integrates to only ~0.45 H. It sits 0.14 ppm from the residual HDO line and is attenuated by the water suppression and by the baseline fit under the water foot. Treat it as 1 H; this is an artefact, not stoichiometry.
- The 3.27 "m" is the two diastereotopic CH2 protons as two dd's that overlap; the geminal coupling (expected 12–13 Hz) is not resolved out of the envelope, so I have not quoted a J for it. Its vicinal partners are the 7.6 and 5.3 Hz seen on the 4.93 dd.
- The 6.94 "m" is not a true multiplet: it is the ortho doublet (J 8.3, reciprocal with the 6.86 dd) and the meta doublet (J 2.1) sitting on top of each other.
- Integrals of 2.3 and 3.3 for the CH2 and CH3 are inflated because the 4.93 signal lost intensity; relative to each other they are the correct 2:3.

```json
{"peaks": [{"shift": 6.94, "range": [6.97, 6.91], "mult": "m", "J": [8.3, 2.1], "integral": 2.0}, {"shift": 6.86, "range": [6.88, 6.83], "mult": "dd", "J": [8.3, 2.1], "integral": 1.0}, {"shift": 4.93, "range": [4.96, 4.90], "mult": "dd", "J": [7.6, 5.3], "integral": 1.0}, {"shift": 3.27, "range": [3.32, 3.22], "mult": "m", "J": [], "integral": 2.0}, {"shift": 2.76, "range": [2.77, 2.73], "mult": "s", "J": [], "integral": 3.0}]}
```