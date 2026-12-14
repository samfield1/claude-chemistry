## Processing

One pass in MestReNova on `./bmse000522/1H` (Bruker fid + acqus): Advised Processing (apodisation, zero-fill, FT), automatic phase (ph0 −1.2, ph1 0.0), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis. 500 MHz.

**Spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-194032/spectrum.png`
(Mnova document: `.../processed.mnova`)

Two referencing points I had to settle, both verified rather than assumed:

- **The header solvent is wrong.** It says D2O, but the residual line at 7.26–7.28 carries ¹³C satellites at ±104.5 Hz (¹J = 209 Hz), which is CHCl₃. Reprocessed as CDCl₃.
- **Reference set on TMS.** There is a sharp, very intense singlet (S/N ≈ 1370) that reads −0.020 ppm on the CHCl₃ = 7.26 axis. Silicone grease would sit at +0.07 and would not be that sharp or that strong, so this is added TMS. Axis referenced to TMS = 0.000, which puts residual CHCl₃ at 7.28 — normal for a concentrated CDCl₃ sample. The choice shifts every line by only 0.02 ppm.

No structure was supplied, so integrals are relative. They normalise cleanly on the two resolved one-proton *ddd*s at 2.77/2.58 (factor 1.09); the two sharp 3H-sized lines at 1.44 and 0.88 then come out at 2.9 and 3.0, which is self-consistent. Total ≈ 24–25 H.

## Peak table (500 MHz, CDCl₃, TMS = 0.00)

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (rel.) | ≈ H |
|---|---|---|---|---|---|
| 5.74 | 5.78–5.70 | m (br) | – | 0.75 | 1 |
| 2.77 | 2.82–2.72 | ddd | 13.6, 5.1, 3.2 | 1.00 | 1 |
| 2.58 | 2.63–2.54 | ddd | 19.5, 9.2, 1.2 | 0.99 | 1 |
| 2.48 | 2.54–2.40 | m | – | 3.05 | 3 |
| 2.32 | 2.40–2.23 | m | – | 4.11 | 4 |
| 2.12 | 2.21–2.00 | m | – | 3.19 | 3 |
| 1.91 | 1.97–1.86 | m | – | 1.98 | 2 |
| 1.68 | 1.76–1.58 | m | – | 2.29 | 2 |
| 1.44 | 1.47–1.38 | s | – | 2.89 | 3 |
| 1.31 | 1.38–1.23 | m | – | 1.17 | 1 |
| 0.88 | 0.92–0.81 | m | – | 3.03 | 3 |

Notes on the table, as distinct from what Mnova printed:

- The 19.5 Hz coupling at 2.58 is a geminal J — that size means a CH₂ in a five-membered ketone ring or an α,β-unsaturated ketone α-CH₂, not a freely rotating chain.
- One olefinic H at 5.74 with everything else below 2.8 ppm, plus two sharp methyl-sized lines, is the signature of a cyclic enone terpenoid/steroid. I did not identify the compound; that was not asked and the data alone (no ¹³C, no formula) leaves several candidates.
- The 1.68 and 1.31 regions are the ones to distrust: residual H₂O in CDCl₃ (1.5–1.7, concentration dependent) and aliphatic/grease contamination (1.26) can both sit there, which is the likely reason those two integrals are non-integral (2.29 and 1.17). I left them in the compound list because I cannot name them as anything else.
- Region boundaries in the 2.0–2.5 ppm envelope are chosen by the automated multiplet analysis; with this much overlap the 3/4/3 H split between 2.48, 2.32 and 2.12 is soft by roughly ±0.3 H.

```json
{"peaks": [{"shift": 5.74, "range": [5.78, 5.70], "mult": "m", "J": null, "integral": 1.0}, {"shift": 2.77, "range": [2.82, 2.72], "mult": "ddd", "J": [13.6, 5.1, 3.2], "integral": 1.0}, {"shift": 2.58, "range": [2.63, 2.54], "mult": "ddd", "J": [19.5, 9.2, 1.2], "integral": 1.0}, {"shift": 2.48, "range": [2.54, 2.40], "mult": "m", "J": null, "integral": 3.0}, {"shift": 2.32, "range": [2.40, 2.23], "mult": "m", "J": null, "integral": 4.0}, {"shift": 2.12, "range": [2.21, 2.00], "mult": "m", "J": null, "integral": 3.0}, {"shift": 1.91, "range": [1.97, 1.86], "mult": "m", "J": null, "integral": 2.0}, {"shift": 1.68, "range": [1.76, 1.58], "mult": "m", "J": null, "integral": 2.0}, {"shift": 1.44, "range": [1.47, 1.38], "mult": "s", "J": null, "integral": 3.0}, {"shift": 1.31, "range": [1.38, 1.23], "mult": "m", "J": null, "integral": 1.0}, {"shift": 0.88, "range": [0.92, 0.81], "mult": "m", "J": null, "integral": 3.0}]}
```