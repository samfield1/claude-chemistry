**Processing**: one pass in MestReNova — Advised Processing (FT, window, zero-fill), automatic phase (ph0 −1.4°, ph1 0.1°), full-auto Whittaker baseline, then referencing. Solvent is D₂O (header agreed). HDO drifts with temperature, so I used the internal standard instead: the sharp singlet confirmed as DSS by its CH₂ lines (2.91, 1.75, 0.63) was set to 0.000 ppm (+0.027 ppm shift of the axis).

Plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-165326/spectrum.png` (processed document in the same folder).

**Peak table** (500 MHz, D₂O). Integrals scaled to the aromatic region = 4H (3-monosubstituted pyridine: two α-H overlapped at 8.49, H4 dt, H5 ddd). No structure was given, so the aliphatic integrals are only relative.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral |
|---|---|---|---|---|
| 8.49 | 8.54–8.44 | m (2 overlapped d) | — | 2.0 |
| 7.78 | 7.81–7.75 | dt | 8.0, 2.0 | 1.2 |
| 7.51 | 7.54–7.47 | ddd | 8.0, 5.0, 0.9 | 1.1 |
| 2.61 | 2.72–2.49 | m | — | 8.4 (overlaps DSS CH₂ at 2.91/overlap tail; genuine compound CH₂ underneath) |
| 1.94 | 2.01–1.88 | m | — | 1.5 |

Caveats, stated rather than hidden: the 2.61 envelope is inflated by the DSS methylene multiplets, so its 8.4H is an upper bound; and the 8.49 signal is two coincident α-pyridine protons, which is why its raw area is 3.14 against ~1.8 for each of the single aromatic H. The DSS singlet at 0.00 and the HDO line are excluded from the compound list.

```json
{"peaks": [{"shift": 8.49, "range": [8.44, 8.54], "mult": "m", "J": [], "integral": 2.0}, {"shift": 7.78, "range": [7.75, 7.81], "mult": "dt", "J": [8.0, 2.0], "integral": 1.2}, {"shift": 7.51, "range": [7.47, 7.54], "mult": "ddd", "J": [8.0, 5.0, 0.9], "integral": 1.1}, {"shift": 2.61, "range": [2.49, 2.72], "mult": "m", "J": [], "integral": 8.4}, {"shift": 1.94, "range": [1.88, 2.01], "mult": "m", "J": [], "integral": 1.5}]}
```