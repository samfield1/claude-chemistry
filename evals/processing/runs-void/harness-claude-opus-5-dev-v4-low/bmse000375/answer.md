**Processing.** One `nmr_process` run did FT (Advised Processing), autophase (ph0 0.7), full-auto Whittaker baseline, then GSD peak picking and automatic multiplets. Two corrections to the automated output:

- Header says D2O, but the residual solvent line carries 13C satellites (J = 209 Hz) → **CDCl3**.
- Reference: the CDCl3 line sat at 7.304 and TMS at 0.035, i.e. the axis was **+0.04 ppm too high**. I applied −0.04 to the table below (my second, solvent-set call moved the axis the wrong way, so the numbers here come from the first run corrected by hand).

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-164913/spectrum.png` (processed document in the same folder).

The pattern — two 3H doublets at ~0.85/0.91 (J ≈ 6.9), a 3H doublet-ish envelope near 1.00, and 2.0–2.4 ring methylenes with no olefinic or heteroatom-bound H — is consistent with a saturated cyclohexanone such as menthone; integrals are scaled to 18 H on that assumption.

| δ (ppm) | range | mult | J (Hz) | int (H) |
|---|---|---|---|---|
| 2.35 | 2.39–2.30 | ddd | 12.9, 4.0, 2.2 | 1 |
| 2.08 | 2.19–1.99 | m | – | 3 |
| 1.89 | 1.99–1.80 | m | – | 2 |
| 1.37 | 1.44–1.28 | m | – | 2 |
| 1.00 | 1.03–0.95 | m | – | 3 |
| 0.91 | 0.95–0.87 | d | 6.9 | 3 |
| 0.85 | 0.87–0.79 | d | 6.8 | 3 |

Not compound peaks: TMS 0.00 (s), CHCl3 7.26.

```json
{"peaks": [{"shift": 2.35, "range": [2.30, 2.39], "mult": "ddd", "J": [12.9, 4.0, 2.2], "integral": 1.0}, {"shift": 2.08, "range": [1.99, 2.19], "mult": "m", "J": [], "integral": 3.0}, {"shift": 1.89, "range": [1.80, 1.99], "mult": "m", "J": [], "integral": 2.0}, {"shift": 1.37, "range": [1.28, 1.44], "mult": "m", "J": [], "integral": 2.0}, {"shift": 1.00, "range": [0.95, 1.03], "mult": "m", "J": [], "integral": 3.0}, {"shift": 0.91, "range": [0.87, 0.95], "mult": "d", "J": [6.9], "integral": 3.0}, {"shift": 0.85, "range": [0.79, 0.87], "mult": "d", "J": [6.8], "integral": 3.0}]}
```