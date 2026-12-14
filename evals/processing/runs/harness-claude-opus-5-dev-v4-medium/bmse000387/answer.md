## Processing

One pass in MestReNova: Advised Processing (FT with the acquisition-matched window and zero-fill), automatic phase (ph0 0.5, ph1 0.2), full-auto Whittaker baseline, then referencing. 500 MHz, D2O.

Referencing: Mnova first set HDO to 4.790. There is a sharp singlet (S/N 374) at 0.012 ppm — in a D2O BMRB-style sample that is the DSS/TSP internal standard, which is a better zero than temperature-sensitive HDO, so I re-referenced that line to 0.000 (a −0.012 ppm shift of the whole axis). All numbers below are on the DSS scale.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-170231/spectrum.png` (processed document in the same folder).

## Peak table

Compound integrals sum to 11.2 relative units for 10 multiplets; scaling to 12 non-exchangeable H gives whole numbers cleanly (the OH/CO2H protons are exchanged away in D2O).

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 7.53 | 7.56–7.49 | d | 15.9 | 1 |
| 7.07 | 7.10–7.05 | d | 2.1 | 1 |
| 7.01 | 7.04–6.97 | dd | 8.2, 2.1 | 1 |
| 6.88 | 6.90–6.84 | d | 8.2 | 1 |
| 6.26 | 6.30–6.21 | d | 15.9 | 1 |
| 5.32 | 5.36–5.27 | ddd | 11.3, 9.8, 4.7 | 1 |
| 4.26 | 4.28–4.23 | m (app. q) | ~3.3 | 1 |
| 3.87 | 3.90–3.83 | dd | 9.9, 3.3 | 1 |
| 2.19 | 2.25–2.10 | m | — | 2 |
| 2.04 | 2.09–1.98 | m | — | 2 |

Excluded, not compound: 0.00 (s, DSS/TSP reference) and the tiny 7.10 / 7.05 entries Mnova picked separately, which are shoulders/lines belonging to the 7.07 d and 7.01 dd.

What I changed from the automated output: merged the two spurious shoulder entries, wrote the 4.26 signal as a multiplet (apparent quartet, J ≈ 3.3 Hz — it is really a ddd with similar couplings), matched the trans-alkene J pair to 15.9 Hz on both partners, and rounded integrals to whole protons.

Structural read (inferred, not asked for): trans-CH=CH with J = 15.9, a 1,2,4-trisubstituted catechol ring (2.1 / 8.2 Hz pattern), one CHO-ester at 5.32, two more oxymethines and two diastereotopic CH2 near 2.0–2.2 — i.e. a caffeoyl ester of quinic acid (chlorogenic acid), consistent with BMSE000387.

```json
{"peaks": [{"shift": 7.53, "range": [7.49, 7.56], "mult": "d", "J": [15.9], "integral": 1.0}, {"shift": 7.07, "range": [7.05, 7.10], "mult": "d", "J": [2.1], "integral": 1.0}, {"shift": 7.01, "range": [6.97, 7.04], "mult": "dd", "J": [8.2, 2.1], "integral": 1.0}, {"shift": 6.88, "range": [6.84, 6.90], "mult": "d", "J": [8.2], "integral": 1.0}, {"shift": 6.26, "range": [6.21, 6.30], "mult": "d", "J": [15.9], "integral": 1.0}, {"shift": 5.32, "range": [5.27, 5.36], "mult": "ddd", "J": [11.3, 9.8, 4.7], "integral": 1.0}, {"shift": 4.26, "range": [4.23, 4.28], "mult": "m", "J": [], "integral": 1.0}, {"shift": 3.87, "range": [3.83, 3.90], "mult": "dd", "J": [9.9, 3.3], "integral": 1.0}, {"shift": 2.19, "range": [2.10, 2.25], "mult": "m", "J": [], "integral": 2.0}, {"shift": 2.04, "range": [1.98, 2.09], "mult": "m", "J": [], "integral": 2.0}]}
```