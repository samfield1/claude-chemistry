Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-183421/spectrum.png` (processed document alongside it).

Processing: Mnova Advised Processing (FT, window, zero-fill), automatic phase (ph0 0.7, ph1 0), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis. Two notes you should know about:

- The acqus header says D2O, but the residual solvent is CDCl3 (7.26, 13C satellites J = 209 Hz). I reprocessed with solvent = CDCl3.
- There is a sharp intense singlet (S/N ~1100) that lands at −0.027 ppm on the CDCl3-referenced axis. I referenced to that singlet as TMS, which is self-consistent with the rest of the spectrum (the methyl singlets then fall at 2.13/0.67, not 2.10/0.64). The shifts below are TMS-referenced; subtract 0.027 if you prefer the CDCl3 reference.

The pattern (one olefinic H near 5.73, an acetyl singlet at 2.13, methyl singlets at 1.23 and 0.67, 30 H total) is progesterone; integrals are scaled to 30 H.

| δ (ppm) | range | mult | J (Hz) | integral |
|---|---|---|---|---|
| 5.73 | 5.76–5.69 | s (br) | – | 1 |
| 2.54 | 2.58–2.49 | t | 9.0 | 1 |
| 2.36 | 2.49–2.25 | m | – | 4 |
| 2.19 | 2.25–2.14 | m | – | 1 |
| 2.13 | 2.14–2.12 | s | – | 3 |
| 2.06 | 2.12–2.00 | m | – | 2 |
| 1.87 | 1.91–1.81 | m | – | 1 |
| 1.60 | 1.77–1.38 | m | – | 7 |
| 1.23 | 1.33–1.12 | m (contains 3H s, 19-CH3) | – | 5 |
| 1.03 | 1.12–0.93 | m | – | 2 |
| 0.67 | 0.69–0.60 | s | – | 3 |

Only one J is resolvable from the automated analysis (the H17 triplet); the ring-CH2 envelopes between 1.0 and 2.5 ppm are overlapped and higher-order, so they are properly reported as multiplets.

```json
{"peaks": [{"shift": 5.73, "range": [5.76, 5.69], "mult": "s", "J": [], "integral": 1.0}, {"shift": 2.54, "range": [2.58, 2.49], "mult": "t", "J": [9.0], "integral": 1.0}, {"shift": 2.36, "range": [2.49, 2.25], "mult": "m", "J": [], "integral": 4.0}, {"shift": 2.19, "range": [2.25, 2.14], "mult": "m", "J": [], "integral": 1.0}, {"shift": 2.13, "range": [2.14, 2.12], "mult": "s", "J": [], "integral": 3.0}, {"shift": 2.06, "range": [2.12, 2.00], "mult": "m", "J": [], "integral": 2.0}, {"shift": 1.87, "range": [1.91, 1.81], "mult": "m", "J": [], "integral": 1.0}, {"shift": 1.60, "range": [1.77, 1.38], "mult": "m", "J": [], "integral": 7.0}, {"shift": 1.23, "range": [1.33, 1.12], "mult": "m", "J": [], "integral": 5.0}, {"shift": 1.03, "range": [1.12, 0.93], "mult": "m", "J": [], "integral": 2.0}, {"shift": 0.67, "range": [0.69, 0.60], "mult": "s", "J": [], "integral": 3.0}]}
```