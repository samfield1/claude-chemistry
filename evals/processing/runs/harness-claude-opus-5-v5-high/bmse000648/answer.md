**Spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-184605/spectrum.png` (processed document alongside it, `processed.mnova`).

Processing: Mnova Advised Processing (apodization/zero-fill/FT), automatic phase (ph0 −3.4, ph1 +0.3), full-auto Whittaker baseline, referenced on the CD3OD CHD2 quintet at 3.310 ppm — TMS independently reads 0.000, so the two references agree to within 0.002 ppm.

One header correction: the acqus says D2O, but the residual solvent is a 1.7 Hz quintet at 3.310 ppm, i.e. CD3OD. I reprocessed with CD3OD. Integrals below are rescaled to the 11 non-exchangeable protons (Mnova's auto-scale had spread them over all 16 H in the formula, including the 5 OH that are exchanged away in methanol).

| δ (ppm) | range (ppm) | mult | J (Hz) | integral | assignment |
|---|---|---|---|---|---|
| 7.55 | 7.60–7.51 | d | 15.9 | 1H | caffeoyl H-7′ (CH=) |
| 7.04 | 7.07–7.01 | d | 2.1 | 1H | caffeoyl H-2′ |
| 6.95 | 6.99–6.91 | dd | 8.3, 2.1 | 1H | caffeoyl H-6′ |
| 6.77 | 6.81–6.73 | m (d 8.2 + d 2.0 overlapped) | — | 2H | caffeoyl H-5′ + DHPL H-2 |
| 6.70 | 6.73–6.66 | d | 8.0 | 1H | DHPL H-5 |
| 6.61 | 6.65–6.58 | dd | 8.1, 2.1 | 1H | DHPL H-6 |
| 6.27 | 6.31–6.22 | d | 15.9 | 1H | caffeoyl H-8′ (=CH–CO) |
| 5.19 | 5.23–5.15 | dd | 8.3, 4.4 | 1H | H-8 (O–CH) |
| 3.10 | 3.15–3.06 | dd | 14.3, 4.4 | 1H | H-7a (ArCH2) |
| 3.01 | 3.06–2.96 | dd | 14.3, 8.3 | 1H | H-7b (ArCH2) |

Not compound peaks, excluded: 4.91 (HDO), 3.31 (CD3OD CHD2), 0.00 (TMS). Phenol/carboxyl OH are not observed (exchange with CD3OD).

Touch-ups I made to the automated table: 6.77 is labelled "m" by Mnova but is two overlapping doublets (the 8.2 Hz partner of the 6.95 dd and the 2.0 Hz partner of the 6.61 dd) — it should not be quoted as a single coupling. J reciprocity checks out across the table: 15.9/15.9 for the trans alkene, 14.3/14.3 geminal, 4.4 and 8.3 shared between H-8 and the two CH2 protons, 2.1 and ~8.1 within each aromatic ring. The 15.9 Hz alkene coupling fixes the cinnamoyl double bond as *E*. This 1H spectrum does not define the C-8 configuration (natural rosmarinic acid is *R*); that is an inference from the compound's identity, not from the data.

```json
{"peaks": [{"shift": 7.55, "range": [7.60, 7.51], "mult": "d", "J": [15.9], "integral": 1.0}, {"shift": 7.04, "range": [7.07, 7.01], "mult": "d", "J": [2.1], "integral": 1.0}, {"shift": 6.95, "range": [6.99, 6.91], "mult": "dd", "J": [8.3, 2.1], "integral": 1.0}, {"shift": 6.77, "range": [6.81, 6.73], "mult": "m", "J": [], "integral": 2.0}, {"shift": 6.70, "range": [6.73, 6.66], "mult": "d", "J": [8.0], "integral": 1.0}, {"shift": 6.61, "range": [6.65, 6.58], "mult": "dd", "J": [8.1, 2.1], "integral": 1.0}, {"shift": 6.27, "range": [6.31, 6.22], "mult": "d", "J": [15.9], "integral": 1.0}, {"shift": 5.19, "range": [5.23, 5.15], "mult": "dd", "J": [8.3, 4.4], "integral": 1.0}, {"shift": 3.10, "range": [3.15, 3.06], "mult": "dd", "J": [14.3, 4.4], "integral": 1.0}, {"shift": 3.01, "range": [3.06, 2.96], "mult": "dd", "J": [14.3, 8.3], "integral": 1.0}]}
```