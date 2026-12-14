**Spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-190613/spectrum.png` (Mnova document in the same folder).

Processing: Advised Processing (FT + window), automatic phase (ph0 −0.7, ph1 +0.2), full-auto Whittaker baseline, then referenced to the sharp DSS/TSP singlet at 0.000 ppm (S/N 81) rather than to HDO, since HDO drifts with temperature. Solvent confirmed as D2O from the HDO line at 4.79 ppm. 400 MHz.

Peak table (integrals normalised so the smallest resolved signal = 1 H; total 13 H):

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 4.60 | 4.64–4.56 | m (dd-like, J ≈ 5, 8) | – | 1 |
| 4.44 | 4.47–4.40 | dd | 7.9, 4.5 | 1 |
| 3.35 | 3.39–3.30 | ddd | 8.7, 6.2, 4.5 | 1 |
| 3.00 | 3.04–2.95 | dd | 13.1, 5.0 | 1 |
| 2.77 | 2.81–2.73 | d | 13.0 | 1 |
| 2.19 | 2.24–2.13 | t | 7.4 | 2 |
| 1.72 | 1.79–1.66 | m | – | 1 |
| 1.60 | 1.66–1.52 | m | – | 3 |
| 1.40 | 1.46–1.34 | quint | 7.7 | 2 |
| 4.79 | – | HDO (solvent) | – | – |
| 0.00 | – | DSS/TSP reference | – | – |

Touch-ups I made to Mnova's automatic output: the 2.185 ppm multiplet was listed as "td, 1.1, 7.4" — the 1.1 Hz is unresolved long-range coupling, so it is a clean triplet (J = 7.4); the 1.404 "p, 7.7" I kept as a quintet; the 1.722 "dq" sits on the shoulder of the 1.60 envelope and is better reported as m. The 4.80 line is HDO, removed from the compound list.

Inferred, not verified: the pattern (two downfield CH at 4.60/4.44, a CH at 3.35, an AB pair at 3.00/2.77 with J_gem = 13 Hz, a 2 H triplet at 2.19, and 6 H between 1.3 and 1.8) matches biotin — 13 non-exchangeable H, ring CH-N ×2, CH-S, CH2-S, and a -(CH2)4-COOH chain with the α-CH2 at 2.19. The exchangeable NH/CO2H protons are not observed in D2O, consistent with the 13 H total.

```json
{"peaks": [{"shift": 4.60, "range": [4.64, 4.56], "mult": "m", "J": [], "integral": 1.0}, {"shift": 4.44, "range": [4.47, 4.40], "mult": "dd", "J": [7.9, 4.5], "integral": 1.0}, {"shift": 3.35, "range": [3.39, 3.30], "mult": "ddd", "J": [8.7, 6.2, 4.5], "integral": 1.0}, {"shift": 3.00, "range": [3.04, 2.95], "mult": "dd", "J": [13.1, 5.0], "integral": 1.0}, {"shift": 2.77, "range": [2.81, 2.73], "mult": "d", "J": [13.0], "integral": 1.0}, {"shift": 2.19, "range": [2.24, 2.13], "mult": "t", "J": [7.4], "integral": 2.0}, {"shift": 1.72, "range": [1.79, 1.66], "mult": "m", "J": [], "integral": 1.0}, {"shift": 1.60, "range": [1.66, 1.52], "mult": "m", "J": [], "integral": 3.0}, {"shift": 1.40, "range": [1.46, 1.34], "mult": "quint", "J": [7.7], "integral": 2.0}]}
```