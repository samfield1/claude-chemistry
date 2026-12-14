## Processing

One pass in MestReNova: Advised Processing (apodization, zero-fill, FT), automatic phase (ph0 −1.6°, ph1 +0.1°), full-auto Whittaker baseline, referenced on the DMSO-d6 residual (2.508 → 2.500 ppm). Spectrum is 500 MHz. The plot is above (processed document: `.../1H-mnova-163204/processed.mnova`).

Checks: header solvent DMSO-d6 agrees with what is in the spectrum (residual CHD2 multiplet at 2.50, HDO at 3.33). No TMS singlet, so the solvent reference is the right anchor. No further correction needed.

## Peak table

Integrals are Mnova's relative values rounded to whole protons; they sum to 22 H, which matches C16H22O8. The spectrum is coniferin (coniferyl alcohol 4-O-β-D-glucoside) — that is my inference from the data, not something you supplied.

| δ (ppm) | range | mult | J (Hz) | integral | assignment (inferred) |
|---|---|---|---|---|---|
| 7.06 | 7.08–7.04 | d | 2.0 | 1H | ArH-2 |
| 7.01 | 7.04–6.99 | d | 8.4 | 1H | ArH-5 |
| 6.89 | 6.92–6.86 | dd | 8.4, 2.0 | 1H | ArH-6 |
| 6.47 | 6.50–6.43 | dt | 15.8, 1.6 | 1H | ArCH= (trans) |
| 6.28 | 6.32–6.23 | dt | 15.8, 5.2 | 1H | =CH–CH2 |
| 5.21 | 5.23–5.19 | d | 5.0 | 1H | sugar OH |
| 5.06 | 5.09–5.02 | d | 4.5 | 1H | sugar OH |
| 5.00 | 5.02–4.97 | d | 5.2 | 1H | sugar OH |
| 4.89 | 4.91–4.85 | d | 7.2 | 1H | anomeric H-1′ (β) |
| 4.81 | 4.84–4.78 | t | 5.4 | 1H | allylic CH2–OH |
| 4.52 | 4.55–4.49 | t | 5.7 | 1H | 6′-OH |
| 4.09 | 4.12–4.06 | td | 5.4, 1.7 | 2H | =CH–CH2O |
| 3.78 | 3.80–3.76 | s | – | 3H | OCH3 |
| 3.66 | 3.70–3.62 | ddd | 11.8, 5.2, 2.0 | 1H | H-6′a |
| 3.44 | 3.48–3.40 | dt | 11.8, 6.0 | 1H | H-6′b |
| 3.26 | 3.32–3.19 | m | – | 3H | H-3′, H-4′, H-5′ |
| 3.15 | 3.19–3.11 | td | 8.8, 5.2 | 1H | H-2′ |

Notes on the raw numbers, so you can judge them:
- The three OH doublets and the two OH triplets integrate low in the automatic fit (0.73, 0.44, 0.65 vs ~0.95 for the CH signals) because of exchange broadening with the residual HDO. I rounded them to 1H each on structural grounds; if you want the honest machine values use the Mnova document.
- 3.33 (s, 2.9 rel.) is HDO and 2.50 is DMSO-d6; both are excluded from the table.
- The 3.19–3.32 "m" sits on the water foot, so its 3H integral is the least reliable number here (Mnova read 3.25).
- Mnova reported the two alkene J values as 15.7 and 15.9; reciprocity says one value, 15.8 Hz. Same for the geminal pair at 3.66/3.44 (11.8 Hz) and the 4.52 OH, which Mnova fit as a dd (5.2, 6.3) but is a triplet, J ≈ 5.7.

```json
{"peaks": [
  {"shift": 7.06, "range": [7.08, 7.04], "mult": "d", "J": [2.0], "integral": 1.0},
  {"shift": 7.01, "range": [7.04, 6.99], "mult": "d", "J": [8.4], "integral": 1.0},
  {"shift": 6.89, "range": [6.92, 6.86], "mult": "dd", "J": [8.4, 2.0], "integral": 1.0},
  {"shift": 6.47, "range": [6.50, 6.43], "mult": "dt", "J": [15.8, 1.6], "integral": 1.0},
  {"shift": 6.28, "range": [6.32, 6.23], "mult": "dt", "J": [15.8, 5.2], "integral": 1.0},
  {"shift": 5.21, "range": [5.23, 5.19], "mult": "d", "J": [5.0], "integral": 1.0},
  {"shift": 5.06, "range": [5.09, 5.02], "mult": "d", "J": [4.5], "integral": 1.0},
  {"shift": 5.00, "range": [5.02, 4.97], "mult": "d", "J": [5.2], "integral": 1.0},
  {"shift": 4.89, "range": [4.91, 4.85], "mult": "d", "J": [7.2], "integral": 1.0},
  {"shift": 4.81, "range": [4.84, 4.78], "mult": "t", "J": [5.4], "integral": 1.0},
  {"shift": 4.52, "range": [4.55, 4.49], "mult": "t", "J": [5.7], "integral": 1.0},
  {"shift": 4.09, "range": [4.12, 4.06], "mult": "td", "J": [5.4, 1.7], "integral": 2.0},
  {"shift": 3.78, "range": [3.80, 3.76], "mult": "s", "J": [], "integral": 3.0},
  {"shift": 3.66, "range": [3.70, 3.62], "mult": "ddd", "J": [11.8, 5.2, 2.0], "integral": 1.0},
  {"shift": 3.44, "range": [3.48, 3.40], "mult": "dt", "J": [11.8, 6.0], "integral": 1.0},
  {"shift": 3.26, "range": [3.32, 3.19], "mult": "m", "J": [], "integral": 3.0},
  {"shift": 3.15, "range": [3.19, 3.11], "mult": "td", "J": [8.8, 5.2], "integral": 1.0}
]}
```