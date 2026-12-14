**Processed** (MestReNova: advised processing → autophase → Whittaker auto baseline → reference): 500 MHz, solvent **CDCl₃**, not D₂O as the header claims — the 7.26 singlet carries ¹³C satellites (J = 209 Hz). I re-ran with solvent = CDCl₃; the axis is set on that satellite-confirmed line. A sharp singlet sits at −0.027 ppm (TMS/grease); it implies a 0.03 ppm offset that the solvent line does not, so I left the solvent reference. All shifts therefore carry ±0.03 ppm systematic uncertainty.

Plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-184814/spectrum.png`

Integrals are relative (no structure given), normalised so the smallest envelopes ≈1H. The pattern — one olefinic H near 5.71, two sharp methyl singlets (2.10, 0.64), and a dense 0.9–2.5 aliphatic envelope — is a steroid-like skeleton with an enone and an acetyl group; I did not identify the compound.

| δ (ppm) | range | mult | J (Hz) | integral |
|---|---|---|---|---|
| 5.71 | 5.73–5.66 | s (br) | – | 1 |
| 2.51 | 2.55–2.46 | t | 9.0 | 1 |
| 2.33 | 2.46–2.22 | m | – | 4 |
| 2.16 | 2.22–2.11 | m | – | 1 |
| 2.10 | 2.11–2.09 | s | – | 3 (CH₃) |
| 2.03 | 2.09–1.97 | m | – | 2 |
| 1.84 | 1.88–1.78 | m | – | 1 |
| 1.58 | 1.75–1.35 | m | – | 7 |
| 1.20 | 1.31–1.10 | m | – | 5 (overlaps a CH₃ s) |
| 1.00 | 1.10–0.90 | m | – | 2 |
| 0.64 | 0.66–0.57 | s | – | 3 (CH₃) |

The 1.20 region is a methyl singlet superimposed on ring CH/CH₂; Mnova reports it as one 5H multiplet and I left it merged rather than invent a split.

```json
{"peaks": [{"shift": 5.71, "range": [5.66, 5.73], "mult": "s", "J": [], "integral": 1.0}, {"shift": 2.51, "range": [2.46, 2.55], "mult": "t", "J": [9.0], "integral": 1.0}, {"shift": 2.33, "range": [2.22, 2.46], "mult": "m", "J": [], "integral": 4.0}, {"shift": 2.16, "range": [2.11, 2.22], "mult": "m", "J": [], "integral": 1.0}, {"shift": 2.10, "range": [2.09, 2.11], "mult": "s", "J": [], "integral": 3.0}, {"shift": 2.03, "range": [1.97, 2.09], "mult": "m", "J": [], "integral": 2.0}, {"shift": 1.84, "range": [1.78, 1.88], "mult": "m", "J": [], "integral": 1.0}, {"shift": 1.58, "range": [1.35, 1.75], "mult": "m", "J": [], "integral": 7.0}, {"shift": 1.20, "range": [1.10, 1.31], "mult": "m", "J": [], "integral": 5.0}, {"shift": 1.00, "range": [0.90, 1.10], "mult": "m", "J": [], "integral": 2.0}, {"shift": 0.64, "range": [0.57, 0.66], "mult": "s", "J": [], "integral": 3.0}]}
```