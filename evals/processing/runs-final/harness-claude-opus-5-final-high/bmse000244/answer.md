## Processing

One pass in MestReNova: Advised Processing (FT, window, zero-fill), automatic phase (ph0 −0.7, ph1 +0.2), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis.

Referencing: the header solvent (D2O) is confirmed by the strong HDO line at 4.81. Since HDO drifts with temperature, the axis was set on the sharp singlet at 0.000 ppm (S/N 106), i.e. DSS/TSP internal standard — a +0.019 ppm shift relative to the HDO-based reference. That is the right choice for a D2O metabolite sample.

Spectrum (plot written by Mnova): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-190716/spectrum.png`
Processed document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-190716/processed.mnova`

## Peak table

Integrals normalized so the smallest resolved line = 1 H (raw Mnova relative values divided by 0.866).

| δ (ppm) | Range (ppm) | Mult | J (Hz) | Integral (H) |
|---|---|---|---|---|
| 7.64 | 7.67–7.62 | q | 1.2 | 1.0 |
| 6.29 | 6.32–6.25 | t | 6.8 | 1.0 |
| 4.46 | 4.50–4.42 | td | 5.3, 3.9 | 1.0 |
| 4.02 | 4.06–3.98 | dt | 4.9, 3.7 | 1.0 |
| 3.84 | 3.88–3.80 | dd | 12.5, 3.6 | 1.0 |
| 3.76 | 3.80–3.71 | dd | 12.5, 5.0 | 1.0 |
| 2.37 | 2.41–2.33 | dd (2H, overlapped) | 6.8, 5.4 | 2.0 |
| 1.89 | 1.91–1.86 | d | 1.2 | 3.0 |

Edits I made to the automated output:
- The 4.87–4.73 "m" (relative integral 25.3) is residual HDO, not compound. Removed.
- The 2.37 signal is listed as a clean dd but it integrates for 2 H: it is the two diastereotopic H2′-type protons overlapping, so the printed J values are an average, not a true first-order dd. Treat it as "m, 2H" if you need to be strict.
- Total non-exchangeable H accounted for: 11. No exchangeable (NH/OH) signals appear, as expected in D2O.

Inference, not verified against a standard: the pattern — olefinic q (J = 1.2) coupled to a 3 H d (J = 1.2), an anomeric-type t at 6.29 (J = 6.8), a 2 H multiplet at 2.37, and a 4.46/4.02/3.84/3.76 sugar set with a 12.5 Hz geminal pair — is thymidine. If you want me to confirm, I can re-scale the integrals against that structure and check the 13C.

```json
{"peaks": [{"shift": 7.64, "range": [7.67, 7.62], "mult": "q", "J": [1.2], "integral": 1.0}, {"shift": 6.29, "range": [6.32, 6.25], "mult": "t", "J": [6.8], "integral": 1.0}, {"shift": 4.46, "range": [4.50, 4.42], "mult": "td", "J": [5.3, 3.9], "integral": 1.0}, {"shift": 4.02, "range": [4.06, 3.98], "mult": "dt", "J": [4.9, 3.7], "integral": 1.0}, {"shift": 3.84, "range": [3.88, 3.80], "mult": "dd", "J": [12.5, 3.6], "integral": 1.0}, {"shift": 3.76, "range": [3.80, 3.71], "mult": "dd", "J": [12.5, 5.0], "integral": 1.0}, {"shift": 2.37, "range": [2.41, 2.33], "mult": "m", "J": [], "integral": 2.0}, {"shift": 1.89, "range": [1.91, 1.86], "mult": "d", "J": [1.2], "integral": 3.0}]}
```