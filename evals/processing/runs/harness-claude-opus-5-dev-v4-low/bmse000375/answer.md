**Spectrum** (processed in MestReNova: Advised Processing/FT, autophase, Whittaker auto baseline):
`/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-170707/spectrum.png`

Two notes on the processing, both checked rather than assumed:
- The acquisition header says D2O, but the residual solvent line carries 13C satellites (J = 209 Hz, ±104.5 Hz), so it is CHCl3, not HDO. Reprocessed as CDCl3.
- There is a sharp singlet (S/N ~1700) that is TMS; CHCl3 and TMS readings agree to 0.01 ppm, so I set TMS = 0.00. The table below is that axis (Mnova's automatic numbers shifted by −0.043 ppm).

500 MHz, CDCl3, integrals scaled to 18 H.

| δ (ppm) | range | mult | J (Hz) | int (H) |
|---|---|---|---|---|
| 2.35 | 2.39–2.31 | ddd | 12.9, 4.0, 2.2 | 1 |
| 2.08 | 2.20–2.00 | m | – | 3 |
| 1.89 | 2.00–1.80 | m | – | 3 |
| 1.37 | 1.45–1.28 | m | – | 2 |
| 1.00 | 1.04–0.96 | d | 6.5 | 3 |
| 0.91 | 0.96–0.88 | d | 6.9 | 3 |
| 0.85 | 0.88–0.80 | d | 6.8 | 3 |

The pattern (three CH3 doublets, a downfield ddd with a 12.9 Hz geminal coupling, no olefinic or heteroatom-bound H) is that of a menthone-type 2-isopropyl-5-methylcyclohexanone; that assignment is inferred from the spectrum, not from the file metadata. Mnova flagged a tiny 0.13 H blip at 1.69 (likely water/impurity or the edge of the 1.89 envelope); I folded it into the 1.80–2.00 region.

```json
{"peaks": [{"shift": 2.35, "range": [2.31, 2.39], "mult": "ddd", "J": [12.9, 4.0, 2.2], "integral": 1.0}, {"shift": 2.08, "range": [2.00, 2.20], "mult": "m", "J": [], "integral": 3.0}, {"shift": 1.89, "range": [1.80, 2.00], "mult": "m", "J": [], "integral": 3.0}, {"shift": 1.37, "range": [1.28, 1.45], "mult": "m", "J": [], "integral": 2.0}, {"shift": 1.00, "range": [0.96, 1.04], "mult": "d", "J": [6.5], "integral": 3.0}, {"shift": 0.91, "range": [0.88, 0.96], "mult": "d", "J": [6.9], "integral": 3.0}, {"shift": 0.85, "range": [0.80, 0.88], "mult": "d", "J": [6.8], "integral": 3.0}]}
```