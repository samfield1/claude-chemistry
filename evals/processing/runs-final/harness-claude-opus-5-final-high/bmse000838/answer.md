Processed in MestReNova: Advised Processing (FT, window, zero-fill), automatic phase (ph0 −4.7, ph1 +1.9), full-auto Whittaker baseline, referenced on the TMS singlet at 0.000 ppm (S/N 4806; the DMSO residual sits at 2.500 after referencing, so the two agree). 500 MHz, DMSO-d6.

Spectrum (plot): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-203328/spectrum.png`
Processed document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-203328/processed.mnova`

## Peak table

Integrals normalized so that each of the five aromatic CH = 1.00 H.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) | assignment |
|---|---|---|---|---|---|
| 10.87 | 10.94–10.81 | d (br) | 2.4 | 1.0 | indole N1–H (coupled to H2) |
| 8.31 | 8.38–8.25 | d | 8.0 | 1.0 | amide N–H |
| 7.53 | 7.56–7.50 | dd | 8.0, 1.1 | 1.0 | indole H4 |
| 7.33 | 7.36–7.30 | dd | 8.1, 1.0 | 1.0 | indole H7 |
| 7.18 | 7.21–7.16 | d | 2.3 | 1.0 | indole H2 |
| 7.06 | 7.09–7.03 | ddd (t-like) | 8.1, 6.9, 1.2 | 1.0 | indole H6 |
| 6.96 | 6.99–6.92 | ddd (t-like) | 7.9, 6.9, 1.0 | 1.0 | indole H5 |
| 4.55 | 4.59–4.51 | ddd | 8.1, 6.9, 5.7 | 1.0 | α-CH (NH, CH2) |
| 3.55 | 3.58–3.53 | s | – | 2.2 | Ar–CH2–C=O |
| 2.70 | 2.74–2.65 | dd | 16.6, 5.7 | 1.1 | CH2 (one of two, diastereotopic) |
| 2.60 | 2.65–2.54 | dd | 16.6, 6.9 | 1.1 | CH2 (other) |

Not compound: 3.39 (br, HDO), 2.50 (DMSO-d6 residual quintet), 0.00 (TMS), 1.06 (trace, ~0.03 H, aliphatic impurity). Carboxylic OH protons are not observed (broad/exchanged, expected ~12.4).

What I verified vs inferred: the shifts, multiplicities and J values are from the processed data. J reciprocity is internally consistent — the α-CH ddd (8.1, 6.9, 5.7) matches the amide NH d (8.0) and the two CH2 dd's (5.7 and 6.9, common geminal 16.6); the NH d (2.4) matches H2 d (2.3). The structural assignment (an N-acyl aspartate of indole-3-acetic acid, C14H14N2O5, drawn above) is my inference from the pattern — 3-substituted indole 5-H set, a 2H ArCH2CO singlet at 3.55, and an aspartate ABX — not something the data alone proves; the α-stereocenter is not determined by a 1H spectrum. Treat the assignment column as tentative; the table itself stands on its own.

```json
{"peaks": [
  {"shift": 10.87, "range": [10.94, 10.81], "mult": "d", "J": [2.4], "integral": 1.0},
  {"shift": 8.31, "range": [8.38, 8.25], "mult": "d", "J": [8.0], "integral": 1.0},
  {"shift": 7.53, "range": [7.56, 7.50], "mult": "dd", "J": [8.0, 1.1], "integral": 1.0},
  {"shift": 7.33, "range": [7.36, 7.30], "mult": "dd", "J": [8.1, 1.0], "integral": 1.0},
  {"shift": 7.18, "range": [7.21, 7.16], "mult": "d", "J": [2.3], "integral": 1.0},
  {"shift": 7.06, "range": [7.09, 7.03], "mult": "ddd", "J": [8.1, 6.9, 1.2], "integral": 1.0},
  {"shift": 6.96, "range": [6.99, 6.92], "mult": "ddd", "J": [7.9, 6.9, 1.0], "integral": 1.0},
  {"shift": 4.55, "range": [4.59, 4.51], "mult": "ddd", "J": [8.1, 6.9, 5.7], "integral": 1.0},
  {"shift": 3.55, "range": [3.58, 3.53], "mult": "s", "J": [], "integral": 2.2},
  {"shift": 2.70, "range": [2.74, 2.65], "mult": "dd", "J": [16.6, 5.7], "integral": 1.1},
  {"shift": 2.60, "range": [2.65, 2.54], "mult": "dd", "J": [16.6, 6.9], "integral": 1.1}
]}
```