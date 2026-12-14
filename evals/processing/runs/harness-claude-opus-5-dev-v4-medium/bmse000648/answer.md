## Processing

- Advised Processing (FT, window, zero-fill), automatic phase (ph0 −3.4, ph1 0.3), full-auto Whittaker baseline.
- **Header solvent was wrong**: it says D2O, but the residual line is a CHD2 quintet at 3.31 (J = 1.7 Hz) — CD3OD. Reprocessed as CD3OD.
- Referenced on the sharp singlet at 0.018 → 0.000 (TMS); the CD3OD line then falls at 3.310, so the two referencings agree to 0.001 ppm.
- Spectrum plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-172024/spectrum.png` (Mnova doc `processed.mnova` in the same folder).

The spectrum is rosmarinic acid (BMRB bmse000648): two catechol rings, a *trans* alkene (J = 15.9 Hz), an ester OCH at 5.19 and a diastereotopic benzylic CH2. Integrals below are scaled to the 10 non-exchangeable H; the 4 OH/COOH protons are not observed in CD3OD.

## Peak table

| δ (ppm) | range (ppm) | mult | J (Hz) | H | assignment |
|---|---|---|---|---|---|
| 7.55 | 7.60–7.51 | d | 15.9 | 1 | caffeoyl H-7 (=CH–Ar) |
| 7.04 | 7.07–7.01 | d | 2.1 | 1 | caffeoyl H-2 |
| 6.95 | 6.99–6.91 | dd | 8.3, 2.1 | 1 | caffeoyl H-6 |
| 6.77 | 6.81–6.73 | m | — | 2 | caffeoyl H-5 + DHPL H-2′ (overlapped d, 8.1 and ~2.0) |
| 6.70 | 6.73–6.66 | d | 8.0 | 1 | DHPL H-5′ |
| 6.61 | 6.65–6.58 | dd | 8.1, 2.1 | 1 | DHPL H-6′ |
| 6.27 | 6.31–6.22 | d | 15.9 | 1 | caffeoyl H-8 (=CH–CO) |
| 5.19 | 5.23–5.15 | dd | 8.3, 4.4 | 1 | OCH (C-8′) |
| 3.10 | 3.15–3.06 | dd | 14.3, 4.4 | 1 | ArCH2 (one of pair) |
| 3.01 | 3.06–2.96 | dd | 14.3, 8.3 | 1 | ArCH2 (other) |

Not compound peaks: 4.91 (HOD), 3.31 (CD3OD CHD2 quintet), 0.00 (TMS).

```json
{"peaks": [
  {"shift": 7.55, "range": [7.60, 7.51], "mult": "d", "J": [15.9], "integral": 1.0},
  {"shift": 7.04, "range": [7.07, 7.01], "mult": "d", "J": [2.1], "integral": 1.0},
  {"shift": 6.95, "range": [6.99, 6.91], "mult": "dd", "J": [8.3, 2.1], "integral": 1.0},
  {"shift": 6.77, "range": [6.81, 6.73], "mult": "m", "J": [], "integral": 2.0},
  {"shift": 6.70, "range": [6.73, 6.66], "mult": "d", "J": [8.0], "integral": 1.0},
  {"shift": 6.61, "range": [6.65, 6.58], "mult": "dd", "J": [8.1, 2.1], "integral": 1.0},
  {"shift": 6.27, "range": [6.31, 6.22], "mult": "d", "J": [15.9], "integral": 1.0},
  {"shift": 5.19, "range": [5.23, 5.15], "mult": "dd", "J": [8.3, 4.4], "integral": 1.0},
  {"shift": 3.10, "range": [3.15, 3.06], "mult": "dd", "J": [14.3, 4.4], "integral": 1.0},
  {"shift": 3.01, "range": [3.06, 2.96], "mult": "dd", "J": [14.3, 8.3], "integral": 1.0}
]}
```