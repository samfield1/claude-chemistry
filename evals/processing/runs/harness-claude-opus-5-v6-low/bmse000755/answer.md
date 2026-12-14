**Spectrum** (500 MHz, CDCl3, TMS at 0.00): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-185240/spectrum.png`

Processing: Advised Processing (FT + window), autophase (ph0 −1.4, ph1 +0.9), full-auto Whittaker baseline, referenced on the TMS singlet (S/N 5.8×10⁴) at 0.000 ppm. Mnova's solvent reference disagreed by +0.028 ppm; with TMS present at that intensity the TMS line is the better reference, so the axis is on TMS. Residual CHCl3 then falls at 7.225 (confirmed by its ¹³C satellites, J ≈ 209 Hz), i.e. 0.035 ppm from the nominal 7.26 — that is the shim/concentration offset, not a referencing error.

No structure was given, so integrals are relative, not scaled to an H count. The smallest well-resolved one-proton multiplets (2.47, 1.78, 1.34) are ~0.86, so one proton ≈ 0.86 in these units.

| δ (ppm) | range | mult | J (Hz) | integral (rel.) |
|---|---|---|---|---|
| 7.36 | 7.42–7.30 | m | | 3.29 |
| 7.24 | 7.28–7.19 | m | | 0.77 (overlaps residual CHCl3) |
| 3.72 | 3.79–3.66 | m | | 1.74 |
| 3.20 | 3.27–3.16 | m | | 0.92 |
| 3.11 | 3.16–3.04 | m | | 1.00 |
| 2.79 | 2.85–2.73 | dq | 11.2, 7.8 | 0.88 |
| 2.63 | 2.72–2.54 | m | | 2.64 |
| 2.47 | 2.52–2.43 | ddd | 13.3, 10.3, 5.1 | 0.86 |
| 2.16 | 2.23–2.08 | m | ~15.9, 11.1, 8.8, 4.2 | 1.72 |
| 2.00 | 2.06–1.93 | m | | 2.58 |
| 1.78 | 1.82–1.72 | dq | 12.4, 3.0 | 0.87 |
| 1.63 | 1.70–1.54 | m | ~15.1, 12.1, 6.0 | 2.62 |
| 1.34 | 1.39–1.30 | m | | 0.86 |
| 1.08 | 1.27–0.90 | m | | 4.44 |

Dropped from the compound list: 0.00 (TMS), 0.13 (silicone grease), and the 7.288 fragment, which is the upfield ¹³C satellite shoulder of CHCl3. The 3.11 line Mnova called "s" is not a singlet — it is an unresolved multiplet on the shoulder of 3.20; I relabelled it m. The 2.16 and 1.63 regions carry ~2H each and their listed J sets come from only part of the envelope, so I quote them as approximate.

```json
{"peaks": [{"shift": 7.36, "range": [7.30, 7.42], "mult": "m", "J": [], "integral": 3.29}, {"shift": 7.24, "range": [7.19, 7.28], "mult": "m", "J": [], "integral": 0.77}, {"shift": 3.72, "range": [3.66, 3.79], "mult": "m", "J": [], "integral": 1.74}, {"shift": 3.20, "range": [3.16, 3.27], "mult": "m", "J": [], "integral": 0.92}, {"shift": 3.11, "range": [3.04, 3.16], "mult": "m", "J": [], "integral": 1.00}, {"shift": 2.79, "range": [2.73, 2.85], "mult": "dq", "J": [11.2, 7.8], "integral": 0.88}, {"shift": 2.63, "range": [2.54, 2.72], "mult": "m", "J": [], "integral": 2.64}, {"shift": 2.47, "range": [2.43, 2.52], "mult": "ddd", "J": [13.3, 10.3, 5.1], "integral": 0.86}, {"shift": 2.16, "range": [2.08, 2.23], "mult": "m", "J": [15.9, 11.1, 8.8, 4.2], "integral": 1.72}, {"shift": 2.00, "range": [1.93, 2.06], "mult": "m", "J": [], "integral": 2.58}, {"shift": 1.78, "range": [1.72, 1.82], "mult": "dq", "J": [12.4, 3.0], "integral": 0.87}, {"shift": 1.63, "range": [1.54, 1.70], "mult": "m", "J": [15.1, 12.1, 6.0], "integral": 2.62}, {"shift": 1.34, "range": [1.30, 1.39], "mult": "m", "J": [], "integral": 0.86}, {"shift": 1.08, "range": [0.90, 1.27], "mult": "m", "J": [], "integral": 4.44}]}
```