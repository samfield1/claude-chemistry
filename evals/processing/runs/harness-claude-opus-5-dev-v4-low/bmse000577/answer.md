**Processed** (MestReNova: Advised Processing → autophase ph0 −1.4/ph1 0.1 → auto Whittaker baseline → referenced to the DSS singlet at 0.00 ppm, confirmed by its CH2 lines at 2.91/1.75/0.63). 500 MHz, D2O.

Plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-170325/spectrum.png`
Mnova document: same folder, `processed.mnova`

The aromatic pattern (one downfield 2H region plus a dt and a ddd with J ≈ 8.0, 5.0, 2.0, 0.9 Hz) is a 3-substituted pyridine. The 2.5–2.7 region is inflated by the DSS internal-standard CH2 at 2.91/1.75 and is not reliable as a compound integral; I scaled integrals to the 7.78 dt = 1H.

| δ (ppm) | range | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 8.49 | 8.54–8.44 | m (overlapping d + dd) | – | 1.7 (≈2H, H2 + H6) |
| 7.78 | 7.81–7.75 | dt | 8.0, 2.0 | 1.0 (H4) |
| 7.51 | 7.54–7.47 | ddd | 8.0, 5.0, 0.9 | 1.0 (H5) |
| 4.79 | 4.84–4.74 | s (br) | – | – (HDO, solvent) |
| 2.61 | 2.72–2.49 | m | – | 7.1 (overlaps DSS CH2 at 2.91/1.75; not quantitative) |
| 1.94 | 2.01–1.88 | m | – | 1.3 |
| 0.63 | – | m | – | – (DSS) |
| 0.00 | – | s | – | – (DSS, reference) |

Verified: processing and peak/multiplet analysis are Mnova's output on your FID. Inferred: the 3-substituted-pyridine assignment and the DSS/compound overlap in the aliphatic region.

```json
{"peaks": [{"shift": 8.49, "range": [8.44, 8.54], "mult": "m", "J": [], "integral": 1.7}, {"shift": 7.78, "range": [7.75, 7.81], "mult": "dt", "J": [8.0, 2.0], "integral": 1.0}, {"shift": 7.51, "range": [7.47, 7.54], "mult": "ddd", "J": [8.0, 5.0, 0.9], "integral": 1.0}, {"shift": 2.61, "range": [2.49, 2.72], "mult": "m", "J": [], "integral": 7.1}, {"shift": 1.94, "range": [1.88, 2.01], "mult": "m", "J": [], "integral": 1.3}]}
```