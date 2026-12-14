## Processing

One pass of Advised Processing in MestReNova (FT with the advised window and zero-fill, automatic phase ph0 −1.3 / ph1 0.0, full-auto Whittaker baseline), 500 MHz, CDCl₃.

Referencing needed a correction. Mnova's automatic solvent reference landed on the wrong line (it set a peak at 7.542 to 7.26). The residual CHCl₃ is identifiable unambiguously from its ¹³C satellites (±104.5 Hz, ¹J = 209 Hz), and after shifting the axis by −0.060 ppm that satellite-confirmed singlet sits at 7.257 ppm. The check now reports the reference as consistent. All shifts below are on that corrected axis.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-213438/spectrum.png`
Processed document (carries Mnova's own reference, not the −0.060 correction): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-213438/processed.mnova`

## Peak table

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (rel.) | note |
|---|---|---|---|---|---|
| 7.27 | 7.34–7.21 | m | n.r. | 5.42 | phenyl envelope; **contains residual CHCl₃ at 7.257** |
| 7.20 | 7.20–7.19 | m | n.r. | 0.20 | shoulder of the envelope |
| 6.45 | 6.46–6.43 | m | n.r. | 0.28 | minor component |
| 3.88 | 3.89–3.87 | m | n.r. | 0.08 | minor component |
| 3.11 | 3.17–3.02 | m | n.r. | 8.21 | broad overlapped envelope, ~75 Hz wide |
| 0.80 | 0.85–0.73 | m (br) | n.r. | 0.66 | Mnova labelled this "s"; it spans ~60 Hz, so it is not a singlet |
| 0.44 | 0.44–0.43 | m | n.r. | 0.05 | minor component |

What I verified versus what I judged:

- Verified by the tool: shifts, integrated ranges, relative integrals, and that the solvent is CDCl₃ with the residual line at 7.257 ppm.
- No J values are reportable. Every multiplet here is an unresolved envelope — GSD peak picking plus Mnova's automatic multiplet analysis returned no coupling constants for any of the seven signals, and it declined to analyse four of them outright. The two main features (7.34–7.21 and 3.17–3.02) are broad overlapped envelopes rather than resolvable first-order patterns. "n.r." = not resolved; do not quote a J from this spectrum.
- I relabelled the 0.80 signal from Mnova's "s" to a broad multiplet on width grounds.

Integrals are relative (Mnova normalisation), not absolute H counts, because no structure was supplied. They are internally consistent with the 3.17–3.02 envelope being 8 H and the aromatic region ~5 H plus the CHCl₃ contribution (scale factor 0.974), but that is my inference, not a measurement. Give me the SMILES and I will rescale to the true H count and reassign the minor lines as impurity, grease or satellite.

One caveat on the big aliphatic envelope: an 8-proton unresolved mass at 3.11 ppm with a 5-proton arene is the kind of pattern that often means a broadened/exchanging or conformationally mobile system. If you need J values from it, a VT experiment or more acquisition (and resolution enhancement) would be the way, not further reprocessing of this FID.

```json
{"peaks": [{"shift": 7.27, "range": [7.21, 7.34], "mult": "m", "J": [], "integral": 5.42}, {"shift": 7.20, "range": [7.19, 7.20], "mult": "m", "J": [], "integral": 0.20}, {"shift": 6.45, "range": [6.43, 6.46], "mult": "m", "J": [], "integral": 0.28}, {"shift": 3.88, "range": [3.87, 3.89], "mult": "m", "J": [], "integral": 0.08}, {"shift": 3.11, "range": [3.02, 3.17], "mult": "m", "J": [], "integral": 8.21}, {"shift": 0.80, "range": [0.73, 0.85], "mult": "m", "J": [], "integral": 0.66}, {"shift": 0.44, "range": [0.43, 0.44], "mult": "m", "J": [], "integral": 0.05}]}
```