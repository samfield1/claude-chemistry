Processed in one pass; CDCl3 confirmed by its 13C satellites, so the 7.26 reference is good (the sharp line at −0.011 is TMS/grease and I left the axis alone).

Plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-174719/spectrum.png`
Processed document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-174719/processed.mnova`

Caveat I will not paper over: Mnova's automatic multiplet analysis declined to fit every signal (the integrated windows it chose are only 0.01–0.03 ppm wide), so no J values were extracted. The shifts and relative integrals below are real; the multiplicities are my reading and the J values are not determined from this automated run. Without a structure (no SMILES given) the integrals stay relative.

| shift (ppm) | range (ppm) | mult | J (Hz) | integral (rel.) |
|---|---|---|---|---|
| 8.13 | 8.15–8.12 | m (br s) | n.d. | 1.2 |
| 7.58 | 7.59–7.58 | m | n.d. | 1.0 |
| 7.11 | 7.11–7.10 | m | n.d. | 0.8 |
| 7.02 | 7.02–7.01 | m | n.d. | 1.2 |
| 6.27 | 6.27–6.24 | m | n.d. | 1.1 |
| 4.26 | 4.28–4.25 | m | n.d. | 4.7 |
| −0.01 | 0.01–(−0.02) | s | – | 4.4 (TMS/grease, not compound) |

If you give me the structure I will rescale the integrals to the H count and set proper multiplet windows so the J values come out.

```json
{"peaks": [{"shift": 8.13, "range": [8.15, 8.12], "mult": "m", "J": [], "integral": 1.2}, {"shift": 7.58, "range": [7.59, 7.58], "mult": "m", "J": [], "integral": 1.0}, {"shift": 7.11, "range": [7.11, 7.10], "mult": "m", "J": [], "integral": 0.8}, {"shift": 7.02, "range": [7.02, 7.01], "mult": "m", "J": [], "integral": 1.2}, {"shift": 6.27, "range": [6.27, 6.24], "mult": "m", "J": [], "integral": 1.1}, {"shift": 4.26, "range": [4.28, 4.25], "mult": "m", "J": [], "integral": 4.7}, {"shift": -0.01, "range": [0.01, -0.02], "mult": "s", "J": [], "integral": 4.4}]}
```