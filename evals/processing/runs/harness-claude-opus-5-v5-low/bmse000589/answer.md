## Spectrum

![processed 1H](/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-183626/spectrum.png)

Processing: Mnova Advised Processing (FT, window, zero-fill), automatic phase (ph0 −1.5, ph1 0.1), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis.

One correction was needed: the acquisition header says D2O, but there is no HDO line at 4.79; instead there is the DMSO-d6 CHD2 multiplet at 2.50 and the DMSO water line at 3.33. I re-referenced on DMSO-d6 (TMS lands at −0.003 ppm, confirming the axis).

The data match **sinapic acid** (3,5-dimethoxy-4-hydroxycinnamic acid): 6H OMe singlet, 2H equivalent aromatic singlet, and an AB pair with J = 15.9 Hz (trans alkene). Integrals below are normalised to the 6H methoxy singlet; the COOH is not observed (broad/exchanged).

| δ (ppm) | range | mult | J (Hz) | integral (H) | assignment |
|---|---|---|---|---|---|
| 8.96 | 8.98–8.94 | s (br) | – | 0.5 | 4-OH (partially exchanged) |
| 7.56 | 7.60–7.53 | d | 15.9 | 1.0 | ArCH= |
| 7.03 | 7.05–7.01 | s | – | 2.1 | H-2, H-6 |
| 6.54 | 6.57–6.50 | d | 15.9 | 1.0 | =CHCO2H |
| 3.80 | 3.82–3.77 | s | – | 6.0 | 2 × OCH3 |
| 3.70 | 3.73–3.68 | s | – | 2.7 | impurity (not part of the compound) |
| 3.33 | 3.35–3.31 | s (br) | – | – | H2O in DMSO-d6 |
| 2.50 | 2.53–2.48 | quint | 1.8 | – | DMSO-d6 |

Verified: the 15.9 Hz reciprocity between 7.56 and 6.54, and the TMS/DMSO reference agreement. Inferred: the compound identity (from shifts and symmetry, consistent with BMSE000589) and that the 3.70 singlet is an impurity rather than a third methoxy — it does not integrate as 3H against the 6H OMe.

```json
{"peaks": [{"shift": 8.96, "range": [8.94, 8.98], "mult": "s", "J": [], "integral": 0.5}, {"shift": 7.56, "range": [7.53, 7.60], "mult": "d", "J": [15.9], "integral": 1.0}, {"shift": 7.03, "range": [7.01, 7.05], "mult": "s", "J": [], "integral": 2.1}, {"shift": 6.54, "range": [6.50, 6.57], "mult": "d", "J": [15.9], "integral": 1.0}, {"shift": 3.80, "range": [3.77, 3.82], "mult": "s", "J": [], "integral": 6.0}]}
```