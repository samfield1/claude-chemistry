## Processing

One pass through MestReNova: Advised Processing (window + FT), automatic phase (ph0 −1.6, ph1 +0.2), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis. 500 MHz.

One correction was needed. The acqus header says **D2O**, but there is no HDO line at 4.79; instead there is a pair at 2.50 and 3.33 — the DMSO-d6 CHD2 residual and its water. I re-referenced on DMSO-d6 (2.511 → 2.500). The 1.22 line is a trace impurity/grease.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-200628/spectrum.png`
Processed document: `.../processed.mnova`

## Peak table

Integrals normalised to 8 compound protons (solvent/impurity lines excluded from the normalisation; Mnova's raw scaling had included them).

| δ (ppm) | range (ppm) | mult | J (Hz) | integral |
|---|---|---|---|---|
| 10.19 | 10.21–10.16 | s (br, exchangeable) | – | 1H |
| 9.58 | 9.60–9.55 | d | 7.9 | 1H |
| 7.60 | 7.65–7.56 | m (overlapped d, 8.5 + d, 15.8) | 8.5, 15.8 | 3H |
| 6.84 | 6.87–6.79 | d (AA′BB′ half) | ≈8.5 | 2H |
| 6.65 | 6.69–6.61 | dd | 7.9, 15.8 | 1H |

Not from the compound: 3.33 (s, H2O in DMSO-d6), 2.50 (quintet, DMSO-d6), 1.22 (impurity).

## What the couplings say

- 9.58 (d, 7.9) ↔ 6.65 (dd, 7.9, 15.8): reciprocal 7.9 Hz — an aldehyde CHO coupled across to the α-CH of a conjugated enal.
- 15.8 Hz in the 6.65 dd, matched by the 15.8 Hz doublet buried under the 7.60 multiplet: **E** (trans) double bond.
- 8.5 Hz AA′BB′ pattern (7.60, 2H / 6.84, 2H) plus a 1H exchangeable singlet at 10.19: para-disubstituted phenol.

This is consistent with *trans*-4-hydroxycinnamaldehyde (p-coumaraldehyde), which I used only to scale the integrals to 8 H; the assignment follows from the couplings, not from the file name. The one soft number is the 8.5 Hz aromatic J — the 7.60 doublet is overlapped with the vinyl β-H, so that value is read from the 6.84 half of the AA′BB′ and is ±0.3 Hz.

```json
{"peaks": [{"shift": 10.19, "range": [10.21, 10.16], "mult": "s", "J": [], "integral": 1.0}, {"shift": 9.58, "range": [9.60, 9.55], "mult": "d", "J": [7.9], "integral": 1.0}, {"shift": 7.60, "range": [7.65, 7.56], "mult": "m", "J": [8.5, 15.8], "integral": 3.0}, {"shift": 6.84, "range": [6.87, 6.79], "mult": "d", "J": [8.5], "integral": 2.0}, {"shift": 6.65, "range": [6.69, 6.61], "mult": "dd", "J": [7.9, 15.8], "integral": 1.0}]}
```