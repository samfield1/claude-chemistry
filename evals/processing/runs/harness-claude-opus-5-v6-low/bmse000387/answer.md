**Spectrum** (processed): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-184740/spectrum.png` — 500 MHz, D2O, referenced on the TMS singlet (S/N 374) at 0.000 ppm. FT/phase (ph0 0.5, ph1 0.2), Whittaker auto baseline, GSD peak picking + automatic multiplets, all in MestReNova.

The pattern is a caffeoyl ester of quinic acid (chlorogenic acid, consistent with BMRB bmse000387): trans-cinnamoyl AB pair with J ≈ 16 Hz, a 1,2,4-trisubstituted aryl ring (d 2.1 / dd 2.1, 8.2 / d 8.2), plus the cyclitol CH's and two CH2.

| δ (ppm) | range | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 7.53 | 7.56–7.49 | d | 15.9 | 1 |
| 7.07 | 7.09–7.05 | d | 2.1 | 1 |
| 7.01 | 7.04–6.97 | dd | 8.2, 2.1 | 1 |
| 6.88 | 6.90–6.84 | d | 8.2 | 1 |
| 6.26 | 6.30–6.21 | d | 15.9 | 1 |
| 5.32 | 5.36–5.27 | ddd | 11.3, 9.8, 4.7 | 1 |
| 4.26 | 4.28–4.23 | m (q-like) | ~3.3 | 1 |
| 3.87 | 3.90–3.83 | dd | 9.9, 3.3 | 1 |
| 2.19 | 2.25–2.10 | m | — | 2 |
| 2.04 | 2.09–1.98 | m | — | 2 |

Dropped from the compound list: 0.00 (TMS), and the 7.10/7.04 stubs, which are shoulders of the adjacent aryl multiplets, not separate signals. OH/COOH are exchanged in D2O (HDO ~4.79 obscures any residual).

```json
{"peaks": [
 {"shift": 7.53, "range": [7.49, 7.56], "mult": "d", "J": [15.9], "integral": 1.0},
 {"shift": 7.07, "range": [7.05, 7.09], "mult": "d", "J": [2.1], "integral": 1.0},
 {"shift": 7.01, "range": [6.97, 7.04], "mult": "dd", "J": [8.2, 2.1], "integral": 1.0},
 {"shift": 6.88, "range": [6.84, 6.90], "mult": "d", "J": [8.2], "integral": 1.0},
 {"shift": 6.26, "range": [6.21, 6.30], "mult": "d", "J": [15.9], "integral": 1.0},
 {"shift": 5.32, "range": [5.27, 5.36], "mult": "ddd", "J": [11.3, 9.8, 4.7], "integral": 1.0},
 {"shift": 4.26, "range": [4.23, 4.28], "mult": "m", "J": [], "integral": 1.0},
 {"shift": 3.87, "range": [3.83, 3.90], "mult": "dd", "J": [9.9, 3.3], "integral": 1.0},
 {"shift": 2.19, "range": [2.10, 2.25], "mult": "m", "J": [], "integral": 2.0},
 {"shift": 2.04, "range": [1.98, 2.09], "mult": "m", "J": [], "integral": 2.0}
]}
```