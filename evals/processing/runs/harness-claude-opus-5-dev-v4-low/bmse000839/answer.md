Processed in MestReNova: FT with Advised Processing, automatic phase (ph0 −5.0, ph1 +2.2), full-auto Whittaker baseline, referenced on CDCl3 (7.260 ppm, confirmed by its 13C satellites, J = 209 Hz). The TMS/grease singlet at −0.011 implies only a 0.01 ppm offset, so I left the solvent reference alone.

![spectrum](/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-171727/spectrum.png)

Peak table (integrals relative, normalised to the 1H multiplets; no structure given so they are not scaled to a molecular H count):

| δ (ppm) | range | mult | J (Hz) | int |
|---|---|---|---|---|
| 2.70 | 2.75–2.66 | dt | 15.4, 4.4 | 1.0 |
| 2.48 | 2.53–2.44 | ddd | 14.7, 3.8, 2.2 | 1.0 |
| 2.24 | 2.30–2.18 | dddd | 19.0, 13.6, 3.6, 1.8 | 1.0 |
| 1.97 | 2.05–1.90 | m | – | 4.6 |
| 1.86 | 1.90–1.81 | m | – | 1.0 |
| 1.77 | 1.79–1.75 | br s (d, 1.4) | 1.4 | 3.0 |
| 1.32 | 1.39–1.26 | dddd | 13.0, 12.0, 10.5, 4.7 | 1.0 |
| 0.99 | 1.03–0.95 | d | 6.2 | 3.0 |

Notes: the 1.667 entry Mnova listed (0.17) is the shoulder of the 1.77 singlet, not a separate signal — I merged it. The 1.97 "m" is an overlapped envelope of several protons (~4–5H) and should not be read as one coupling pattern. The 1.77 d (J ≈ 1.4) with 3H is a methyl on an sp2 or otherwise long-range-coupled carbon; 0.99 d is a CH–CH3. −0.01 (TMS/grease) and 7.26 (CDCl3) are excluded as non-compound.

```json
{"peaks": [{"shift": 2.70, "range": [2.66, 2.75], "mult": "dt", "J": [15.4, 4.4], "integral": 1.0}, {"shift": 2.48, "range": [2.44, 2.53], "mult": "ddd", "J": [14.7, 3.8, 2.2], "integral": 1.0}, {"shift": 2.24, "range": [2.18, 2.30], "mult": "dddd", "J": [19.0, 13.6, 3.6, 1.8], "integral": 1.0}, {"shift": 1.97, "range": [1.90, 2.05], "mult": "m", "J": [], "integral": 4.6}, {"shift": 1.86, "range": [1.81, 1.90], "mult": "m", "J": [], "integral": 1.0}, {"shift": 1.77, "range": [1.73, 1.80], "mult": "br s", "J": [1.4], "integral": 3.0}, {"shift": 1.32, "range": [1.26, 1.39], "mult": "dddd", "J": [13.0, 12.0, 10.5, 4.7], "integral": 1.0}, {"shift": 0.99, "range": [0.95, 1.03], "mult": "d", "J": [6.2], "integral": 3.0}]}
```