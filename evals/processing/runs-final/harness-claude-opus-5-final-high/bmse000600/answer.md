## Processing

One pass of Advised Processing (FT with Mnova's advised window/zero‑fill, automatic phase ph0 1.3 / ph1 −0.1, full‑auto Whittaker baseline), then GSD peak picking and automatic multiplet analysis. 500 MHz.

Two referencing/solvent issues, both resolved:

- **The header solvent is wrong.** `acqus` says D2O, but there is no HDO line; instead there is a singlet at 7.249 ppm carrying ¹³C satellites with J ≈ 209 Hz — residual CHCl₃. The sample is in **CDCl₃**, and there is TMS in it.
- **Referencing.** The first automatic pass set the reference on the wrong line (it put a peak at 4.79 as if it were HDO), which left TMS at −0.128 ppm. I re-referenced the sharp, very intense singlet (S/N 1400) to TMS = 0.000. That puts the satellite-confirmed CHCl₃ line at 7.249 ppm, i.e. 0.011 ppm (5 Hz) from 7.26 — the two independent references agree, so the axis is right. (A third pass in which I also let Mnova apply its own CDCl₃ reference double-corrected by +0.128 ppm; I discarded it.)

Spectrum (TMS-referenced): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-200453/spectrum.png`
Mnova document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-200453/processed.mnova`

## Peak table

All compound signals are aliphatic, 0.8–2.7 ppm; nothing downfield of the solvent line. Integrals are relative (no structure given, so they are not scaled to an H count); the right-hand column is the same data normalised to the 2.60 triplet = 2H.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (rel.) | ×2.78 |
|---|---|---|---|---|---|
| 2.60 | 2.65–2.52 | t | 6.8 | 0.72 | 2.0 |
| 2.16 | 2.22–2.14 | s | – | 1.03 | 2.9 |
| 2.11 | 2.14–2.06 | s | – | 2.09 | 5.8 |
| 1.78 | 1.86–1.66 | m | – | 0.81 | 2.3 |
| 1.53 | 1.63–1.43 | m | – | 1.37 | 3.8 |
| 1.37 | 1.43–1.32 | m | – | 1.55 | 4.3 |
| 1.16 | 1.32–1.00 | m | – | 7.04 | 19.6 |
| 0.85 | 0.89–0.77 | m | – | 4.80 | 13.3 |

Changes I made to the automated table:

- Mnova fitted the 1.53 envelope as "dddd, J = 8.2, 12.5, 23.8, 26.6 Hz" and the 1.37 envelope as "dp, J = 5.8, 16.3 Hz". Those J values are GSD line-fitting artefacts across overlapping multiplets — 24–27 Hz is not a real coupling in a saturated chain. Both are reported as **m**.
- Only the 2.60 triplet has a defensible J (6.8 Hz, CH₂ flanked by a CH₂).
- TMS (0.000) and residual CHCl₃ (7.249) are removed from the compound list.
- The two singlets at 2.16 and 2.11 are 24 Hz apart with unequal areas, so they are two independent singlets (methyls on N, S, or acetyl), not one doublet.

Two caveats worth flagging before you use this: the 1.00–1.46 region is a continuous envelope, so the boundaries at 1.32 and 1.43 are arbitrary and those three integrals (1.37/1.55/7.04) should be treated as one block of ~10 relative units; and the integral pattern (≈2:3:6:2:4:4:20:13 on the 2H scale) does not close on a single small molecule, so check whether this sample is a mixture or contains a long-chain contaminant.

```json
{"peaks": [
  {"shift": 2.60, "range": [2.52, 2.65], "mult": "t", "J": [6.8], "integral": 0.72},
  {"shift": 2.16, "range": [2.14, 2.22], "mult": "s", "J": [], "integral": 1.03},
  {"shift": 2.11, "range": [2.06, 2.14], "mult": "s", "J": [], "integral": 2.09},
  {"shift": 1.78, "range": [1.66, 1.86], "mult": "m", "J": [], "integral": 0.81},
  {"shift": 1.53, "range": [1.43, 1.63], "mult": "m", "J": [], "integral": 1.37},
  {"shift": 1.37, "range": [1.32, 1.43], "mult": "m", "J": [], "integral": 1.55},
  {"shift": 1.16, "range": [1.00, 1.32], "mult": "m", "J": [], "integral": 7.04},
  {"shift": 0.85, "range": [0.77, 0.89], "mult": "m", "J": [], "integral": 4.80}
]}
```