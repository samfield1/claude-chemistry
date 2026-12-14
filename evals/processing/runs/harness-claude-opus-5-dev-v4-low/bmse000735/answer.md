**Spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-171409/spectrum.png` (500 MHz, CD3OD; FT + autophase ph0 −1.3/ph1 0.9, Whittaker auto baseline, referenced on the CD3OD residual 3.33 → 3.31).

Referencing: the sharp 0.005 ppm singlet is consistent with TMS and implies only a +0.005 ppm error, within noise of the solvent reference, so I left the axis as referenced. No structure was given, so integrals are relative; they scale cleanly on a unit of 0.875, which makes the two upfield singlets 3H each (methyls) — table below uses that scaling.

| δ (ppm) | range | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 5.91 | 5.94–5.88 | d | 1.9 | 1 |
| 4.98 | 5.03–4.95 | dd | 18.4, 1.8 | 1 |
| 4.05 | 4.09–4.02 | m (quintet-like) | ~2.8 | 1 |
| 3.39 | 3.44–3.36 | dd | 11.9, 4.2 | 1 |
| 2.15 | 2.21–2.08 | m | – | 1 |
| 1.94 | 2.05–1.85 | m | – | 4 |
| 1.76 | 1.84–1.69 | m | – | 4 |
| 1.63 | 1.69–1.57 | m | ~12.1, 7.9, 6.3 | 3 |
| 1.51 | 1.57–1.43 | m | – | 3 |
| 1.30 | 1.41–1.20 | m | – | 4 |
| 0.98 | 1.03–0.93 | s | – | 3 |
| 0.79 | 0.84–0.74 | s | – | 3 |

Not compound peaks: 4.91 (HDO), 3.33 (CD3OD), 0.00 (TMS). The 1.2–2.2 envelope is heavily overlapped, so those multiplicities are "m" and the Mnova J values there are not reliable.

```json
{"peaks": [{"shift": 5.91, "range": [5.88, 5.94], "mult": "d", "J": [1.9], "integral": 1.0}, {"shift": 4.98, "range": [4.95, 5.03], "mult": "dd", "J": [18.4, 1.8], "integral": 1.0}, {"shift": 4.05, "range": [4.02, 4.09], "mult": "m", "J": [2.8], "integral": 1.0}, {"shift": 3.39, "range": [3.36, 3.44], "mult": "dd", "J": [11.9, 4.2], "integral": 1.0}, {"shift": 2.15, "range": [2.08, 2.21], "mult": "m", "J": [], "integral": 1.0}, {"shift": 1.94, "range": [1.85, 2.05], "mult": "m", "J": [], "integral": 4.0}, {"shift": 1.76, "range": [1.69, 1.84], "mult": "m", "J": [], "integral": 4.0}, {"shift": 1.63, "range": [1.57, 1.69], "mult": "m", "J": [12.1, 7.9, 6.3], "integral": 3.0}, {"shift": 1.51, "range": [1.43, 1.57], "mult": "m", "J": [], "integral": 3.0}, {"shift": 1.3, "range": [1.2, 1.41], "mult": "m", "J": [], "integral": 4.0}, {"shift": 0.98, "range": [0.93, 1.03], "mult": "s", "J": [], "integral": 3.0}, {"shift": 0.79, "range": [0.74, 0.84], "mult": "s", "J": [], "integral": 3.0}]}
```