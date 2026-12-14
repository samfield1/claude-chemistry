## Processing

One pass in MestReNova: Advised Processing (FT with the advised window + zero-filling), automatic phase (ph0 0.9, ph1 −0.1), full-auto Whittaker baseline, then referencing. 500 MHz.

Two things needed fixing, both now settled:

- **Header solvent is wrong.** The file says D2O, but the residual line at 7.26 carries 13C satellites of ±104.5 Hz (J = 209 Hz) — that is CHCl3, not HDO. Reprocessed with `solvent='CDCl3'`.
- **Reference.** With CDCl3 set to 7.26, the sharp singlet (S/N ~1780) lands at −0.007 ppm, i.e. TMS at 0.00 within 0.01 ppm. Solvent line and TMS agree, so no manual shift was applied. (An earlier manual nudge of −0.037 was an over-correction and was discarded.)

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-171435/spectrum.png`
Mnova document: `…/1H-mnova-171435/processed.mnova`

## Peak table

Integrals scaled to 20 H (C10H20O; the data match neomenthol — the carbinol H at 4.10 is a narrow quartet, J ≈ 3 Hz, i.e. equatorial H / axial OH, not the 3.4 ppm td of menthol). Two Mnova "signals" that it skipped (1.302, 0.996) are shoulders of their neighbours and are merged into the adjacent regions.

| δ (ppm) | range (ppm) | mult | J (Hz) | int (H) |
|---|---|---|---|---|
| 4.10 | 4.13–4.06 | q (narrow m) | 2.9 | 1 |
| 1.83 | 1.87–1.78 | dq | 13.8, 3.4 | 1 |
| 1.69 | 1.78–1.59 | m | – | 3 |
| 1.52 | 1.59–1.45 | m (septet-like) | 6.6, 9.3 | 1 |
| 1.26 | 1.31–1.20 | m | – | 2 |
| 1.08 | 1.13–1.03 | ddd | 14.1, 12.2, 2.5 | 1 |
| 0.88 | 0.98–0.79 | m (3 overlapping d, J ≈ 6.6) | – | 11 |

Notes on what I changed versus the automated output: the 1.52 multiplet is labelled "dhept" by Mnova — it is the isopropyl CH, and with the 9.3 Hz coupling to H2 it is better written as m with J ≈ 6.6; the 0.88 envelope (11 H) is the three methyl doublets (9 H) plus 1–2 axial ring protons and the OH, not a resolvable multiplet. The OH is not separately visible; it sits under 1.2–1.5 or the 0.88 envelope. Integrals rounded to whole H sum to 20.

```json
{"peaks": [{"shift": 4.10, "range": [4.13, 4.06], "mult": "q", "J": [2.9], "integral": 1.0}, {"shift": 1.83, "range": [1.87, 1.78], "mult": "dq", "J": [13.8, 3.4], "integral": 1.0}, {"shift": 1.69, "range": [1.78, 1.59], "mult": "m", "J": [], "integral": 3.0}, {"shift": 1.52, "range": [1.59, 1.45], "mult": "m", "J": [6.6], "integral": 1.0}, {"shift": 1.26, "range": [1.31, 1.20], "mult": "m", "J": [], "integral": 2.0}, {"shift": 1.08, "range": [1.13, 1.03], "mult": "ddd", "J": [14.1, 12.2, 2.5], "integral": 1.0}, {"shift": 0.88, "range": [0.98, 0.79], "mult": "m", "J": [6.6], "integral": 11.0}]}
```