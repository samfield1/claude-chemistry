## Processing

One pass in MestReNova: Advised Processing (apodization + FT), automatic phase (ph0 −3.8, ph1 1.5), full-auto Whittaker baseline, then referencing. The header solvent (DMSO‑d6) is confirmed by the residual CHD2 line at 2.50, and there is a strong, sharp TMS singlet (S/N 10500) which sat at −0.007 ppm after solvent referencing; the axis was shifted +0.007 ppm to put TMS at exactly 0.000. Both references agree to 7 ppb, so the scale is solid.

**Spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-204009/spectrum.png` (processed document in the same folder).

## What the spectrum says about the sample

Not asked for, but it bears on the integral scaling, so I state it as inference, not fact: two 3H singlets at 0.58 and 0.81, a 3H doublet buried at 0.91, three exchangeable doublets at 4.35/4.13/4.04 (OH–CH couplings, only resolved in DMSO), three carbinol CH at 3.78/3.61/3.17, plus an amide NH triplet at 7.70 with an N‑CH2 at ~3.25 and an S‑CH2 at ~2.54. That is the fingerprint of a 3,7,12‑trihydroxy bile acid taurine conjugate (taurocholic acid). Scaling the C18 methyl singlet to 3H makes every other region land within 0.2 H of an integer and the compound total comes to 44 H, against 45 H for C26H45NO7S (the sulfonic acid proton is exchanged into the water line). I used that methyl as the integral anchor; I did not confirm the identity independently.

## Peak table

| δ (ppm) | range | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 7.70 | 7.74–7.66 | t | 5.5 | 1.0 (NH) |
| 4.35 | 4.38–4.31 | d | 4.4 | 1.0 (OH) |
| 4.13 | 4.16–4.09 | d | 3.5 | 1.0 (OH) |
| 4.04 | 4.07–4.00 | d | 3.4 | 1.0 (OH) |
| 3.78 | 3.82–3.70 | m (br) | – | 1.0 (CH–O) |
| 3.61 | 3.66–3.57 | m | – | 1.0 (CH–O) |
| 3.25 | 3.35–3.12 | m | – | 3.0 (N‑CH2 + CH–O) |
| 2.54 | 2.59–2.51 | m | – | 2.0 (S‑CH2, on the DMSO foot) |
| 2.13 | 2.28–2.02 | m | – | 3.0 |
| 1.94 | 2.02–1.84 | m | – | 2.0 |
| 1.70 | 1.83–1.56 | m | – | 6.0 |
| 1.29 | 1.51–1.07 | m | – | 11.0 |
| 0.91 | 1.01–0.82 | m (contains d, J ≈ 6.3) | – | 5.0 (CH3 + 2 CH) |
| 0.81 | 0.82–0.75 | s | – | 3.0 (CH3) |
| 0.58 | 0.64–0.52 | s | – | 3.0 (CH3) |

Not from the compound: **3.38 (HDO, ~5 H equivalent)**, **2.50 (DMSO‑d5)**, **0.00 (TMS)**. Mnova listed all three as compound peaks; they are removed above.

Changes I made to the automatic output: merged the 3.71 shoulder (0.09 H) into the 3.78 multiplet; relabelled Mnova's "q, 3.1 Hz" at 3.78 and "p, 3.0 Hz" at 3.61 as broad multiplets (those are ring carbinol H with many small couplings, not real quartets/pentets); split the DMSO line out of the 2.54 S‑CH2 region; kept 0.91 as a multiplet while noting the 3H doublet inside it. The 3.12–3.35 integral measures 3.6 H because the water line's tail runs into it; the true value is 3 H.

```json
{"peaks": [{"shift": 7.70, "range": [7.66, 7.74], "mult": "t", "J": [5.5], "integral": 1.0}, {"shift": 4.35, "range": [4.31, 4.38], "mult": "d", "J": [4.4], "integral": 1.0}, {"shift": 4.13, "range": [4.09, 4.16], "mult": "d", "J": [3.5], "integral": 1.0}, {"shift": 4.04, "range": [4.00, 4.07], "mult": "d", "J": [3.4], "integral": 1.0}, {"shift": 3.78, "range": [3.70, 3.82], "mult": "m", "J": [], "integral": 1.0}, {"shift": 3.61, "range": [3.57, 3.66], "mult": "m", "J": [], "integral": 1.0}, {"shift": 3.25, "range": [3.12, 3.35], "mult": "m", "J": [], "integral": 3.0}, {"shift": 2.54, "range": [2.51, 2.59], "mult": "m", "J": [], "integral": 2.0}, {"shift": 2.13, "range": [2.02, 2.28], "mult": "m", "J": [], "integral": 3.0}, {"shift": 1.94, "range": [1.84, 2.02], "mult": "m", "J": [], "integral": 2.0}, {"shift": 1.70, "range": [1.56, 1.83], "mult": "m", "J": [], "integral": 6.0}, {"shift": 1.29, "range": [1.07, 1.51], "mult": "m", "J": [], "integral": 11.0}, {"shift": 0.91, "range": [0.82, 1.01], "mult": "m", "J": [6.3], "integral": 5.0}, {"shift": 0.81, "range": [0.75, 0.82], "mult": "s", "J": [], "integral": 3.0}, {"shift": 0.58, "range": [0.52, 0.64], "mult": "s", "J": [], "integral": 3.0}]}
```