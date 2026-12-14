**Spectrum** (processed in MestReNova: FT with Advised Processing, autophase ph0 −1.4/ph1 0.1, full‑auto Whittaker baseline, referenced to the DSS singlet at 0.000 ppm; DSS confirmed by its CH2 lines at 2.91/0.63):

![plot] /home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-185002/spectrum.png

Peak table (integrals scaled to the 7.78 multiplet = 1H):

| δ (ppm) | range | mult | J (Hz) | int |
|---|---|---|---|---|
| 8.49 | 8.54–8.44 | m (two overlapped lines) | – | 1.7 (≈2H) |
| 7.78 | 7.81–7.75 | dt | 8.0, 2.0 | 1.0 |
| 7.51 | 7.54–7.47 | ddd | 8.0, 5.0, 0.9 | 1.0 |
| 4.83 | 4.84–4.82 | m (shoulder on HDO) | – | 0.2 |
| 2.61 | 2.72–2.49 | m | – | 7.1 |
| 1.94 | 2.01–1.88 | m | – | 1.3 |

Notes, separating observed from inferred:
- Verified: referencing is internal‑standard based (DSS at 0.000; its 2.91 and 0.63 lines are excluded as impurity). The 4.83 entry sits on the residual HDO edge and is not reliable as a compound signal.
- Inferred: the three aromatic multiplets are the classic 3‑substituted pyridine set (H2/H6 coincident at 8.49, H4 dt with 8.0/2.0, H5 ddd 8.0/5.0/0.9). The 2.61 region is broad and over‑integrated relative to a clean 1:1:1:1 aromatic pattern — it likely contains a second component/buffer in addition to compound CH2; I did not identify it.

```json
{"peaks": [{"shift": 8.49, "range": [8.44, 8.54], "mult": "m", "J": [], "integral": 1.7}, {"shift": 7.78, "range": [7.75, 7.81], "mult": "dt", "J": [8.0, 2.0], "integral": 1.0}, {"shift": 7.51, "range": [7.47, 7.54], "mult": "ddd", "J": [8.0, 5.0, 0.9], "integral": 1.0}, {"shift": 4.83, "range": [4.82, 4.84], "mult": "m", "J": [], "integral": 0.2}, {"shift": 2.61, "range": [2.49, 2.72], "mult": "m", "J": [], "integral": 7.1}, {"shift": 1.94, "range": [1.88, 2.01], "mult": "m", "J": [], "integral": 1.3}]}
```