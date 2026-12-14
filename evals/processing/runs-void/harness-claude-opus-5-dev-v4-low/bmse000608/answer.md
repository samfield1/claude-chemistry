**Spectrum** (processed, 500 MHz, DMSO-d6; plot): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-165102/spectrum.png`

Processing: Advised Processing (FT + window), autophase (ph0 −1.6, ph1 +0.1), full-auto Whittaker baseline, referenced on DMSO-d6 at 2.50 ppm (2.508 → 2.500).

The pattern is a 4-O-glucoside of a 3-methoxycinnamyl alcohol (coniferin-like): 3 aromatic H as d(2.0)/d(8.4)/dd, a trans CH=CH (J ≈ 15.8), allylic CH2 at 4.09, OMe 3.78, anomeric d at 4.89 (J 7.2, β), plus sugar OH doublets/triplet between 4.5 and 5.2. The 3.33 singlet is HDO, not compound.

| δ (ppm) | range | mult | J (Hz) | int (H) |
|---|---|---|---|---|
| 7.06 | 7.08–7.04 | d | 2.0 | 1 |
| 7.01 | 7.04–6.98 | d | 8.4 | 1 |
| 6.89 | 6.92–6.86 | dd | 8.4, 2.0 | 1 |
| 6.47 | 6.50–6.43 | d | 15.8 | 1 |
| 6.28 | 6.32–6.23 | dt | 15.8, 5.2 | 1 |
| 5.21 | 5.23–5.19 | d (OH) | 5.0 | 1 |
| 5.06 | 5.09–5.02 | d (OH) | 4.5 | 1 |
| 5.00 | 5.02–4.97 | d (OH) | 5.2 | 1 |
| 4.89 | 4.91–4.85 | d (H-1′) | 7.2 | 1 |
| 4.81 | 4.84–4.78 | t (OH) | 5.4 | 1 |
| 4.52 | 4.55–4.49 | t (OH) | 5.7 | 1 |
| 4.09 | 4.12–4.06 | td | 5.4, 1.7 | 2 |
| 3.78 | 3.80–3.76 | s (OMe) | – | 3 |
| 3.66 | 3.70–3.62 | ddd | 11.8, 5.2, 2.0 | 1 |
| 3.44 | 3.48–3.40 | dt | 11.8, 6.0 | 1 |
| 3.26 | 3.32–3.19 | m | – | 3 |
| 3.15 | 3.19–3.11 | td | 8.8, 5.2 | 1 |

(3.33 s = water, excluded.)

```json
{"peaks": [{"shift": 7.06, "range": [7.04, 7.08], "mult": "d", "J": [2.0], "integral": 1.0}, {"shift": 7.01, "range": [6.98, 7.04], "mult": "d", "J": [8.4], "integral": 1.0}, {"shift": 6.89, "range": [6.86, 6.92], "mult": "dd", "J": [8.4, 2.0], "integral": 1.0}, {"shift": 6.47, "range": [6.43, 6.50], "mult": "d", "J": [15.8], "integral": 1.0}, {"shift": 6.28, "range": [6.23, 6.32], "mult": "dt", "J": [15.8, 5.2], "integral": 1.0}, {"shift": 5.21, "range": [5.19, 5.23], "mult": "d", "J": [5.0], "integral": 1.0}, {"shift": 5.06, "range": [5.02, 5.09], "mult": "d", "J": [4.5], "integral": 1.0}, {"shift": 5.00, "range": [4.97, 5.02], "mult": "d", "J": [5.2], "integral": 1.0}, {"shift": 4.89, "range": [4.85, 4.91], "mult": "d", "J": [7.2], "integral": 1.0}, {"shift": 4.81, "range": [4.78, 4.84], "mult": "t", "J": [5.4], "integral": 1.0}, {"shift": 4.52, "range": [4.49, 4.55], "mult": "t", "J": [5.7], "integral": 1.0}, {"shift": 4.09, "range": [4.06, 4.12], "mult": "td", "J": [5.4, 1.7], "integral": 2.0}, {"shift": 3.78, "range": [3.76, 3.80], "mult": "s", "J": [], "integral": 3.0}, {"shift": 3.66, "range": [3.62, 3.70], "mult": "ddd", "J": [11.8, 5.2, 2.0], "integral": 1.0}, {"shift": 3.44, "range": [3.40, 3.48], "mult": "dt", "J": [11.8, 6.0], "integral": 1.0}, {"shift": 3.26, "range": [3.19, 3.32], "mult": "m", "J": [], "integral": 3.0}, {"shift": 3.15, "range": [3.11, 3.19], "mult": "td", "J": [8.8, 5.2], "integral": 1.0}]}
```