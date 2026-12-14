## Processing

One pass in MestReNova: Advised Processing (window + FT), automatic phase (ph0 1.1, ph1 1.8), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis. 500 MHz, DMSO-d6.

Reference: set on the DMSO-d6 CHD₂ quintet (2.507 → 2.500 ppm; quintet J = 1.9 Hz confirms the solvent, so the header is right). There is a sharp singlet at −0.006 ppm; that is consistent with TMS mis-set by only 6 ppb, so I left the solvent referencing alone rather than chase it.

Spectrum plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-172724/spectrum.png`
Processed document: `.../1H-mnova-172724/processed.mnova`

## What the spectrum is

The ABX set at 5.55 (dd, 13.1/2.9), 3.18 (dd, 16.9/13.1) and 2.77 (dd, 16.9/2.9) is a flavanone C2-H/C3-H₂; 5H of a monosubstituted phenyl; a 1,2,4-trisubstituted ring A (d 3.0 / dd 8.8, 3.1 / d 8.8) with all three protons upfield of 7.2, which puts the OH at C6 (H5 is the meta-coupled d at 7.12, peri to C=O); phenol OH at 9.47. That is 6-hydroxyflavanone, C₁₅H₁₂O₃, 12 H — consistent with the integrals. The structure assignment is my inference from these data, not from the file.

## Peak table

Integrals normalised to 12 H over the compound signals only (Mnova's auto-scaling wrongly included the water peak). Water at 3.38 (broad, 3–4 H equivalent) and residual DMSO-d₆ at 2.50 are solvent, not compound.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral | assignment |
|---|---|---|---|---|---|
| 9.47 | 9.52–9.41 | s | – | 1H | 6-OH |
| 7.53 | 7.56–7.49 | m (d-like, ~7.4) | – | 2H | Ph *ortho* |
| 7.40 | 7.46–7.33 | m | – | 3H | Ph *meta* + *para* |
| 7.12 | 7.14–7.09 | d | 3.0 | 1H | H5 |
| 7.04 | 7.07–7.00 | dd | 8.8, 3.1 | 1H | H7 |
| 6.96 | 6.98–6.93 | d | 8.8 | 1H | H8 |
| 5.55 | 5.58–5.51 | dd | 13.1, 2.9 | 1H | H2 |
| 3.18 | 3.22–3.12 | dd | 16.9, 13.1 | 1H | H3*ax* |
| 2.77 | 2.81–2.71 | dd | 16.9, 2.9 | 1H | H3*eq* |

J values are reciprocal throughout (13.1 shared by 5.55/3.18; 2.9 by 5.55/2.77; 16.9 geminal; 8.8 by 7.04/6.96; 3.0 by 7.12/7.04). Raw relative integrals summed to 11.36 for 12 protons, i.e. each line within ±0.12 H of integer — no hidden extra signal.

```json
{"peaks": [{"shift": 9.47, "range": [9.41, 9.52], "mult": "s", "J": [], "integral": 1.0}, {"shift": 7.53, "range": [7.49, 7.56], "mult": "m", "J": [], "integral": 2.0}, {"shift": 7.40, "range": [7.33, 7.46], "mult": "m", "J": [], "integral": 3.0}, {"shift": 7.12, "range": [7.09, 7.14], "mult": "d", "J": [3.0], "integral": 1.0}, {"shift": 7.04, "range": [7.00, 7.07], "mult": "dd", "J": [8.8, 3.1], "integral": 1.0}, {"shift": 6.96, "range": [6.93, 6.98], "mult": "d", "J": [8.8], "integral": 1.0}, {"shift": 5.55, "range": [5.51, 5.58], "mult": "dd", "J": [13.1, 2.9], "integral": 1.0}, {"shift": 3.18, "range": [3.12, 3.22], "mult": "dd", "J": [16.9, 13.1], "integral": 1.0}, {"shift": 2.77, "range": [2.71, 2.81], "mult": "dd", "J": [16.9, 2.9], "integral": 1.0}]}
```