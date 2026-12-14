## Processing

One pass in MestReNova: Advised Processing (FT + window + zero-fill), automatic phase (ph0 2.5, ph1 −0.6), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis.

One correction was needed: the acqus header says D2O, but there is no HDO line at 4.79; instead there is a 1.8 Hz quintet at 2.507 (CHD2 of DMSO-d6) with the water line at 3.33. The spectrum was re-referenced on DMSO at 2.50 ppm.

Spectrum plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-171700/spectrum.png`
Processed document: `.../1H-mnova-171700/processed.mnova`

The pattern is a single compound: an AB pair at 7.56/6.48 with J = 15.9 Hz (trans-disubstituted alkene, no further coupling, so it is flanked by aryl and a carbonyl, not an enal), a 1,2,4-trisubstituted ring (d 2.0 / dd 8.2, 2.0 / d 8.1), two 3H singlets, and an exchangeable singlet at 9.60 (phenol in DMSO). That is methyl ferulate, C11H12O4. The 9.60 singlet is the ArOH, not a CHO.

## Peak table (500 MHz, DMSO-d6)

Integrals renormalised so each aryl/vinyl proton = 1H (Mnova's auto-normalisation had divided the 12 H over the solvent lines too).

| δ (ppm) | range (ppm) | mult | J (Hz) | integral | assignment |
|---|---|---|---|---|---|
| 9.60 | 9.62–9.59 | s (br, exch.) | – | 1.0 | ArOH |
| 7.56 | 7.59–7.52 | d | 15.9 | 1.0 | ArCH= |
| 7.32 | 7.34–7.30 | d | 2.0 | 1.0 | H-2 |
| 7.12 | 7.15–7.09 | dd | 8.2, 2.0 | 1.0 | H-6 |
| 6.79 | 6.81–6.75 | d | 8.1 | 1.0 | H-5 |
| 6.48 | 6.51–6.44 | d | 15.9 | 1.0 | =CHC(O) |
| 3.81 | 3.83–3.79 | s | – | 3.0 | ArOCH3 |
| 3.70 | 3.78–3.67 | s | – | 3.1 | CO2CH3 |

Not compound peaks: 3.33 (H2O), 2.50 (DMSO-d6, quintet), 1.23 (grease/aliphatic impurity, ~0.07 H), and trace signals at 6.73 and 3.59 (<0.3 H total; the 3.59 shoulder sits on the ester OMe, so that integral is the one with real uncertainty, ±0.1 H).

```json
{"peaks": [{"shift": 9.60, "range": [9.62, 9.59], "mult": "s", "J": [], "integral": 1.0}, {"shift": 7.56, "range": [7.59, 7.52], "mult": "d", "J": [15.9], "integral": 1.0}, {"shift": 7.32, "range": [7.34, 7.30], "mult": "d", "J": [2.0], "integral": 1.0}, {"shift": 7.12, "range": [7.15, 7.09], "mult": "dd", "J": [8.2, 2.0], "integral": 1.0}, {"shift": 6.79, "range": [6.81, 6.75], "mult": "d", "J": [8.1], "integral": 1.0}, {"shift": 6.48, "range": [6.51, 6.44], "mult": "d", "J": [15.9], "integral": 1.0}, {"shift": 3.81, "range": [3.83, 3.79], "mult": "s", "J": [], "integral": 3.0}, {"shift": 3.70, "range": [3.78, 3.67], "mult": "s", "J": [], "integral": 3.1}]}
```