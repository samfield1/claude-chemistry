## Processing

One pass through MestReNova: Advised Processing (apodization, zero-fill, FT), automatic phase (ph0 −1.4°, ph1 +0.9°), full-auto Whittaker baseline, then reference by solvent. 500 MHz, CDCl₃.

Reference checks (both agree, so I left the axis alone):
- Residual CHCl₃ at 7.260 ppm, confirmed by its ¹³C satellites (±104.5 Hz, J = 209 Hz) — not just a guessed line.
- Sharp singlet at 0.007 ppm (S/N 7×10⁴) = TMS, i.e. the axis is off by only +0.007 ppm (3.5 Hz), consistent with the satellite-confirmed solvent line.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-202400/spectrum.png` (processed document `processed.mnova` in the same folder).

## Peak table

No structure was supplied, so integrals are relative. I normalized to the cleanest isolated line, the 8.58 doublet = 1.00 H.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral |
|---|---|---|---|---|
| 8.58 | 8.61–8.56 | d | 8.6 | 1.00 |
| 8.50 | 8.54–8.48 | d | 7.7 | 1.03 |
| 7.86 | 8.04–7.78 | m (≥2 overlapping signals) | — | 5.18 |
| 7.71 | 7.76–7.67 | dd (≈t) | 8.6, 6.9 | 1.35 |
| 7.40 | 7.46–7.34 | m (two overlapping t) | ≈7.4 | 2.43 |

Not from the compound, excluded above: 7.26 (CHCl₃), 1.57 (H₂O), 1.25 and 0.13 (grease), 0.01 (TMS, very intense). Two trace lines at 8.66 and 7.63 (≈0.02 each, <2%) are impurities, not part of the main multiplet set.

What I verified vs. inferred:
- Verified by the software: shifts, J values, the multiplet boundaries, the referencing.
- Inferred/edited by me: Mnova's "dtd, J = 1.2, 7.4, 23.0" at 7.40 is an artifact — a 23 Hz "coupling" there is two overlapping triplets of a fused-aromatic CH–CH pair, so I report it as m. The 8.04–7.78 block was split by Mnova into 0.28 + 3.71; it is one crowded envelope and I merged it.
- Caveat on integration: the whole-spectrum set comes to ~11 H with non-integer ratios (1 : 1 : 5.2 : 1.35 : 2.4). The crowded 7.9–7.7 envelope is the least trustworthy number; a 9–11 ArH unsymmetrical fused aromatic (bay-region doublets at 8.58/8.50, ortho-coupled to the 7.71 triplet) fits the pattern. Give me the structure and I will re-scale the integrals to the H count.

```json
{"peaks": [{"shift": 8.58, "range": [8.61, 8.56], "mult": "d", "J": [8.6], "integral": 1.00}, {"shift": 8.50, "range": [8.54, 8.48], "mult": "d", "J": [7.7], "integral": 1.03}, {"shift": 7.86, "range": [8.04, 7.78], "mult": "m", "J": [], "integral": 5.18}, {"shift": 7.71, "range": [7.76, 7.67], "mult": "dd", "J": [8.6, 6.9], "integral": 1.35}, {"shift": 7.40, "range": [7.46, 7.34], "mult": "m", "J": [], "integral": 2.43}]}
```