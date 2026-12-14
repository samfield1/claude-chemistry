## Processing

Bruker `./bmse000375/1H`, 500 MHz. Advised Processing (apodize/zero-fill/FT), automatic phase (ph0 0.7, ph1 ~0), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis in MestReNova.

Two things I corrected:
- **The header solvent is wrong.** It says D2O, but the residual line at 7.26 carries 13C satellites with J = 209 Hz — that is CHCl3. Reprocessed as CDCl3.
- **Referencing.** TMS is present (sharp singlet, S/N ~1700). The solvent-referenced axis (CHCl3 → 7.26) puts TMS at 0.00 within 0.01 ppm, so the two agree; my two manual re-reference attempts each moved it 0.052 ppm in one direction, and I kept the self-consistent solvent/TMS axis. Shifts below are on that axis.

Plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-183405/spectrum.png` (processed document in the same folder).

## Peak table

Integrals normalized to 18 H (three CH3 doublets at 0.84–0.99 plus 9 H of ring/CH envelope — the pattern is that of menthone-type 2-isopropyl-5-methylcyclohexanone; I did not confirm the structure independently).

| δ (ppm) | range | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 2.35 | 2.38–2.30 | ddd | 12.9, 4.0, 2.2 | 1 |
| 2.07 | 2.19–1.99 | m | — | 3 |
| 1.88 | 1.99–1.79 | m | — | 3 |
| 1.36 | 1.44–1.27 | m | — | 2 |
| 0.99 | 1.03–0.95 | d | 6.5 | 3 |
| 0.90 | 0.95–0.87 | d | 6.9 | 3 |
| 0.84 | 0.87–0.79 | d | 6.8 | 3 |

Notes: the tiny 1.64 feature Mnova listed separately (0.1 H relative) is the shoulder of the 1.88 envelope and I folded it in. CHCl3 (7.26) and TMS (0.00) are excluded. The 0.99 signal is a doublet whose inner lines overlap the 0.90 doublet, which is why Mnova labelled it "m".

```json
{"peaks": [{"shift": 2.35, "range": [2.38, 2.30], "mult": "ddd", "J": [12.9, 4.0, 2.2], "integral": 1.0}, {"shift": 2.07, "range": [2.19, 1.99], "mult": "m", "J": [], "integral": 3.0}, {"shift": 1.88, "range": [1.99, 1.79], "mult": "m", "J": [], "integral": 3.0}, {"shift": 1.36, "range": [1.44, 1.27], "mult": "m", "J": [], "integral": 2.0}, {"shift": 0.99, "range": [1.03, 0.95], "mult": "d", "J": [6.5], "integral": 3.0}, {"shift": 0.90, "range": [0.95, 0.87], "mult": "d", "J": [6.9], "integral": 3.0}, {"shift": 0.84, "range": [0.87, 0.79], "mult": "d", "J": [6.8], "integral": 3.0}]}
```