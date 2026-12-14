Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-185224/spectrum.png` (500 MHz, CD3OD; FT + autophase + Whittaker baseline, referenced on the TMS singlet at 0.000, S/N 4910). Solvent lines at 4.90 (HDO/CD3OD OH) and 3.33 (CD3OD CHD2) are excluded from the compound table.

Integrals were relative, so I scaled on the two methyl singlets (0.97, 0.78 = 3H each); one unit ≈ 0.875 of Mnova's scale. That makes every other line a clean whole number.

| δ (ppm) | range | mult | J (Hz) | H |
|---|---|---|---|---|
| 5.91 | 5.93–5.88 | d | 1.9 | 1 |
| 4.98 | 5.02–4.94 | dd | 18.4, 1.8 | 1 |
| 4.05 | 4.09–4.01 | m (quint-like) | ~2.8 | 1 |
| 3.39 | 3.43–3.36 | dd | 11.9, 4.2 | 1 |
| 2.15 | 2.21–2.08 | m | – | 1 |
| 1.94 | 2.04–1.84 | m | – | 4 |
| 1.76 | 1.84–1.68 | m | – | 4 |
| 1.63 | 1.68–1.56 | m | ~12.1, 7.9, 6.3 | 3 |
| 1.51 | 1.56–1.43 | m | – | 3 |
| 1.29 | 1.40–1.19 | m | – | 4 |
| 0.97 | 1.03–0.93 | s | – | 3 |
| 0.78 | 0.84–0.74 | s | – | 3 |

Notes: the 4.98 "dd" with an 18.4 Hz spacing is more likely two overlapping lines sitting on the edge of the solvent signal at 4.90 than a genuine geminal coupling; treat that J with caution. The 1.19–2.04 envelope is a set of overlapped diastereotopic ring CH2 protons, so the region boundaries (and hence the 4/4/3/3/4 split) are somewhat arbitrary — the total over 1.19–2.21 is 19H. No structure was supplied, so the H count is unverified against a formula.

```json
{"peaks": [
 {"shift": 5.905, "range": [5.88, 5.93], "mult": "d", "J": [1.9], "integral": 1.0},
 {"shift": 4.976, "range": [4.94, 5.02], "mult": "dd", "J": [18.4, 1.8], "integral": 1.0},
 {"shift": 4.049, "range": [4.01, 4.09], "mult": "m", "J": [2.8], "integral": 1.0},
 {"shift": 3.385, "range": [3.36, 3.43], "mult": "dd", "J": [11.9, 4.2], "integral": 1.0},
 {"shift": 2.145, "range": [2.08, 2.21], "mult": "m", "J": [], "integral": 1.0},
 {"shift": 1.937, "range": [1.84, 2.04], "mult": "m", "J": [], "integral": 4.0},
 {"shift": 1.755, "range": [1.68, 1.84], "mult": "m", "J": [], "integral": 4.0},
 {"shift": 1.626, "range": [1.56, 1.68], "mult": "m", "J": [12.1, 7.9, 6.3], "integral": 3.0},
 {"shift": 1.505, "range": [1.43, 1.56], "mult": "m", "J": [], "integral": 3.0},
 {"shift": 1.294, "range": [1.19, 1.40], "mult": "m", "J": [], "integral": 4.0},
 {"shift": 0.973, "range": [0.93, 1.03], "mult": "s", "J": [], "integral": 3.0},
 {"shift": 0.782, "range": [0.74, 0.84], "mult": "s", "J": [], "integral": 3.0}
]}
```