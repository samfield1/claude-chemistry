## Spectrum

Processed in MestReNova: Advised Processing (FT with the acquisition's apodization/zero-fill), automatic phase (ph0 1.0, ph1 2.5), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis.

Plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-202427/spectrum.png`
Mnova document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-202427/processed.mnova`

Two referencing/solvent notes, since they change every number in the table:

- There is a sharp, intense singlet (S/N ~2000) that the solvent-based reference left at **-0.195 ppm**. In a D2O metabolite sample that line is the internal standard (DSS/TSP, defined as 0.000), so I re-referenced by +0.195 ppm. Supporting evidence: after the shift the aliphatic triplets land at 3.30/3.11 and the aromatics at 7.42/7.29/7.11/6.88, which is where this spin system belongs in D2O; before the shift they sat ~0.2 ppm too high-field.
- The header says D2O and no residual HDO line is present at 4.79 — consistent with water presaturation, which is normal for this kind of dataset. I kept D2O. No exchangeable H (NH, NH2, OH) are observed, as expected.

## Peak table (500 MHz, D2O, ref DSS = 0.00)

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 7.42 | 7.45–7.39 | d | 8.7 | 1 |
| 7.29 | 7.31–7.27 | s | – | 1 |
| 7.11 | 7.14–7.08 | d | 2.4 | 1 |
| 6.88 | 6.92–6.85 | dd | 8.7, 2.4 | 1 |
| 3.30 | 3.35–3.25 | t | 7.0 | 2 |
| 3.11 | 3.14–3.03 | t | 7.0 | 2 |

Touch-ups I made to the automated output: integrals rounded to whole H against the 1,2,4-trisubstituted-arene + CH2CH2 pattern (Mnova's raw relative values were 0.90/0.75/0.92/0.90 and 2.98/3.01 — the CH2:aromatic ratio is inflated because the aromatic doublet windows are cut narrow and clip the wings; the four aromatic lines are equal-area to each other, and the two triplets are equal to each other). The DSS/standard singlet at 0.00 is excluded as not belonging to the compound.

The J values are internally consistent: 8.7 Hz is shared by the 7.42 d and the 6.88 dd (ortho), 2.4 Hz by the 7.11 d and the 6.88 dd (meta), and the isolated singlet has no resolvable ortho partner. That is a 1,2,4-trisubstituted benzene fused to a ring bearing a lone singlet aromatic H, plus an isolated ArCH2CH2X chain — i.e. a 5-substituted indole with a 3-(2-aminoethyl) side chain (serotonin fits; BMRB bmse000757). That assignment is inferred from the spectrum, not verified independently here.

```json
{"peaks": [{"shift": 7.42, "range": [7.45, 7.39], "mult": "d", "J": [8.7], "integral": 1.0}, {"shift": 7.29, "range": [7.31, 7.27], "mult": "s", "J": [], "integral": 1.0}, {"shift": 7.11, "range": [7.14, 7.08], "mult": "d", "J": [2.4], "integral": 1.0}, {"shift": 6.88, "range": [6.92, 6.85], "mult": "dd", "J": [8.7, 2.4], "integral": 1.0}, {"shift": 3.30, "range": [3.35, 3.25], "mult": "t", "J": [7.0], "integral": 2.0}, {"shift": 3.11, "range": [3.14, 3.03], "mult": "t", "J": [7.0], "integral": 2.0}]}
```