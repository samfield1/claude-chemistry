**Spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-203539/spectrum.png` (Mnova document alongside it if you want to touch it up by hand).

Processing: Advised Processing (FT + window), automatic phase (ph0 −5.0, ph1 +2.2), full-auto Whittaker baseline, referenced on residual CHCl3 at 7.260 ppm (7.287 → 7.260). Checks: the solvent line was confirmed by its 13C satellites (±104.5 Hz, J = 209 Hz), and the sharp singlet at −0.008 ppm is TMS, implying the axis is off by only 0.008 ppm — within picking error, so I left the reference as the solvent set it.

**Peak table** (500 MHz, CDCl3; integrals scaled to 14 H)

| δ (ppm) | range (ppm) | mult | J (Hz) | integral | assignment |
|---|---|---|---|---|---|
| 7.72 | 7.76–7.68 | dd | 5.7, 3.3 | 2H | H3/H6 (AA' of AA'BB') |
| 7.53 | 7.56–7.49 | dd | 5.7, 3.3 | 2H | H4/H5 (BB') |
| 4.36 | 4.41–4.32 | q | 7.1 | 4H | 2 × OCH2 |
| 1.37 | 1.40–1.33 | t | 7.2 | 6H | 2 × CH3 |

Not compound peaks, excluded: 7.260 (residual CHCl3) and −0.01 (TMS).

Notes on the touch-ups I made to Mnova's output: raw relative integrals were 1.81 / 2.02 / 3.74 / 6.43, i.e. 2:2:4:6 within the usual few-percent error on narrow aromatic windows — rounded to whole H. The two aromatic signals are strictly the AA'BB' halves of an *ortho*-disubstituted ring, not true dd's; "dd, J = 5.7, 3.3" is how it is conventionally reported, and the apparent J values are second-order-contaminated. The quartet and triplet J values (7.1 and 7.2) are the same coupling and should be quoted as J = 7.1 Hz for both.

The data are consistent with diethyl phthalate (14 H, two equivalent ethyl esters, one *ortho*-disubstituted ring, no other signals). That identification is inferred from this spectrum only; I did not check it against the BMRB entry metadata.

```json
{"peaks": [{"shift": 7.72, "range": [7.68, 7.76], "mult": "dd", "J": [5.7, 3.3], "integral": 2.0}, {"shift": 7.53, "range": [7.49, 7.56], "mult": "dd", "J": [5.7, 3.3], "integral": 2.0}, {"shift": 4.36, "range": [4.32, 4.41], "mult": "q", "J": [7.1], "integral": 4.0}, {"shift": 1.37, "range": [1.33, 1.40], "mult": "t", "J": [7.1], "integral": 6.0}]}
```