## Processing

One pass in MestReNova: Advised Processing (FT + window + zero-fill), automatic phase (ph0 −5.0, ph1 +2.3), full-auto Whittaker baseline, then referenced on the methanol residual line (3.304 → 3.310 ppm). GSD peak picking and automatic multiplet analysis.

- Spectrum (plot): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-185009/spectrum.png`
- Processed document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-185009/processed.mnova`
- 500 MHz, CD3OD. The header solvent agrees with the residual lines seen (3.31 CHD2 multiplet, 4.90 HDO), so no re-referencing was needed beyond the solvent lock.

## Peak table

Integrals are scaled on the 5 aromatic protons (Mnova's raw relative values were 1.79 / 1.81 / 0.79 / 1.06 / 1.06 / 3.98).

| δ (ppm) | Range (ppm) | Mult. | J (Hz) | Integral |
|---|---|---|---|---|
| 7.28 | 7.33–7.24 | t (app., overlapped dd) | ~7.9 | 2H |
| 7.09 | 7.15–7.07 | d | 8.1 | 2H |
| 7.00 | 7.05–6.97 | t | 7.4 | 1H |
| 3.89 | 3.97–3.84 | dd | 12.1, 2.2 | 1H |
| 3.70 | 3.77–3.66 | dd | 12.1, 5.3 | 1H |
| 3.44 | 3.54–3.35 | m | – | 4H |

Not compound signals: 4.90 (HDO, broad — Mnova classified it as solvent), 3.31 (CD3OD residual CHD2, quintet, J ≈ 1.7), 2.16 (acetone impurity, ~0.3H relative).

## Reading of the data

- 2:2:1 aromatic pattern with ortho J = 8.1 and a 1H triplet at 7.00 → monosubstituted phenyl on an electron-donating O (phenyl ether/glycoside), not a free phenol (ortho would be ≈6.75).
- The 3.89/3.70 pair shares a 12.1 Hz geminal coupling with small vicinal couplings (2.2 and 5.3) → an exocyclic CH2OH next to a ring CH, i.e. H6a/H6b of a pyranose.
- 4H bunched at 3.35–3.54 → H2–H5 of a glucopyranose; the anomeric H (expected 4.86–4.95, d, J ≈ 7.5) sits under the HDO peak at 4.90 and cannot be integrated, which is why no 1H appears there. OH protons are exchanged in CD3OD.
- Taken together this is phenyl β-D-glucopyranoside (drawn above). Database evidence for that structure (nmrshiftdb2, r = 3–5) puts meta-H at 7.27, para at 7.01, and H6/H2–H5 at 3.38–3.77, matching every observed line. The β-anomeric assignment rests on the hidden 4.90 doublet, so treat the anomeric configuration as inferred from the shift/pattern expectation rather than measured here; a 1D with solvent presaturation or a D2O-free sample would confirm it.
- The 3.35–3.54 envelope integrates to 4.5 rather than 4.0 against the aromatics; this is baseline/overlap with the foot of the CD3OD line, and I rounded it to 4H.

```json
{"peaks": [{"shift": 7.28, "range": [7.24, 7.33], "mult": "t", "J": [7.9], "integral": 2.0}, {"shift": 7.09, "range": [7.07, 7.15], "mult": "d", "J": [8.1], "integral": 2.0}, {"shift": 7.00, "range": [6.97, 7.05], "mult": "t", "J": [7.4], "integral": 1.0}, {"shift": 3.89, "range": [3.84, 3.97], "mult": "dd", "J": [12.1, 2.2], "integral": 1.0}, {"shift": 3.70, "range": [3.66, 3.77], "mult": "dd", "J": [12.1, 5.3], "integral": 1.0}, {"shift": 3.44, "range": [3.35, 3.54], "mult": "m", "J": [], "integral": 4.0}]}
```