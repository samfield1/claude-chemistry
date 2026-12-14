Processed: FT + Advised Processing, autophase (ph0 −1.3, ph1 0.9), full-auto Whittaker baseline, referenced on the TMS singlet (S/N 4910) at 0.000 ppm. Solvent is CD3OD (residual 3.31, HDO 4.90). 500 MHz.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-183807/spectrum.png` (Mnova doc alongside it).

Mnova's relative integrals come out as near-exact multiples of 0.88, so scaling by that gives whole protons (1:1:1:1:4:4:3:3:4:3:3 plus the 0.80 olefinic one). Table, with my labels rather than Mnova's raw ones:

| δ (ppm) | range | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 5.91 | 5.93–5.88 | d | 1.9 | 1 |
| 4.98 | 5.02–4.94 | m (2 overlapping d) | ~1.8 | 1 |
| 4.05 | 4.09–4.01 | m ("p", 2.8) | 1 |
| 3.39 | 3.43–3.36 | dd | 11.9, 4.2 | 1 |
| 2.15 | 2.21–2.08 | m | — | 1 |
| 1.94 | 2.04–1.84 | m | — | 4 |
| 1.76 | 1.84–1.68 | m | — | 4 |
| 1.63 | 1.68–1.56 | m | ~12.1, 7.9, 6.3 | 3 |
| 1.51 | 1.56–1.43 | m | — | 3 |
| 1.29 | 1.40–1.19 | m | — | 4 |
| 0.97 | 1.03–0.93 | s | — | 3 |
| 0.78 | 0.84–0.74 | s | — | 3 |

Notes, separating observation from inference: the 18.4 Hz "J" Mnova fitted at 4.98 is the gap between two independent lines, not a real coupling — treat it as two overlapping narrow doublets sitting on the edge of the HDO peak, so its integral (and the 5.91 one, 0.80 vs 1.00 scaled) is the least reliable number here. Peaks at 4.90 and 3.33 are solvent and excluded. Two 3H singlets plus a broad 1.2–2.2 envelope and a CHOH-type dd at 3.39 is a methylated polycyclic terpenoid/steroid pattern; I did not attempt a structure.

```json
{"peaks": [{"shift": 5.91, "range": [5.88, 5.93], "mult": "d", "J": [1.9], "integral": 1.0}, {"shift": 4.98, "range": [4.94, 5.02], "mult": "m", "J": [1.8], "integral": 1.0}, {"shift": 4.05, "range": [4.01, 4.09], "mult": "m", "J": [2.8], "integral": 1.0}, {"shift": 3.39, "range": [3.36, 3.43], "mult": "dd", "J": [11.9, 4.2], "integral": 1.0}, {"shift": 2.15, "range": [2.08, 2.21], "mult": "m", "J": [], "integral": 1.0}, {"shift": 1.94, "range": [1.84, 2.04], "mult": "m", "J": [], "integral": 4.0}, {"shift": 1.76, "range": [1.68, 1.84], "mult": "m", "J": [], "integral": 4.0}, {"shift": 1.63, "range": [1.56, 1.68], "mult": "m", "J": [12.1, 7.9, 6.3], "integral": 3.0}, {"shift": 1.51, "range": [1.43, 1.56], "mult": "m", "J": [], "integral": 3.0}, {"shift": 1.29, "range": [1.19, 1.40], "mult": "m", "J": [], "integral": 4.0}, {"shift": 0.97, "range": [0.93, 1.03], "mult": "s", "J": [], "integral": 3.0}, {"shift": 0.78, "range": [0.74, 0.84], "mult": "s", "J": [], "integral": 3.0}]}
```