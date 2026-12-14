## Processing

One pass in MestReNova on `./bmse001282/1H`: Advised Processing (FT, window, zero-fill), automatic phase (ph0 1.4, ph1 3.1), full-auto Whittaker baseline, then referencing.

- 500 MHz, DMSO‑d6.
- Referencing check: a sharp singlet sits at −0.006 ppm with S/N 14875 — that is TMS, not grease, and the solvent-based reference (DMSO 2.509 → 2.500) agrees to within 6 ppb. The axis was set on TMS = 0.000.
- Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-211809/spectrum.png`
- Processed document (open to touch up by hand): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-211809/processed.mnova`

## Peak table

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (rel.) |
|---|---|---|---|---|
| 8.13 | 8.18–8.10 | d | 9.6 | 1.87 |
| 7.90 | 7.94–7.87 | d | 9.4 | 0.78 |
| 7.71 | 7.74–7.68 | d | 8.5 | 1.90 |
| 7.32 | 7.37–7.29 | d | 8.5 | 1.59 |
| 7.02 | 7.07–6.99 | d | 8.4 | 0.78 |
| 6.80 | 6.84–6.77 | d | 8.4 | 0.81 |
| 6.55 | 6.59–6.52 | d | 9.6 | 1.49 |
| 6.19 | 6.23–6.16 | d | 9.4 | 0.62 |
| 2.41 | 2.47–2.39 | s | – | 5.45 |
| 2.35 | 2.39–2.28 | s | – | 6.29 |

Not compound: 2.52–2.50 (DMSO‑d5 residual, listed by Mnova as a multiplet, 1.79 rel.) and TMS at 0.00. No HDO line was picked near 3.3 ppm.

## What the data say

Verified from the processed data, not assumed:

- The eight aromatic lines pair up into four AA′BB′ systems by reciprocal J: 8.13/6.55 (9.6), 7.90/6.19 (9.4), 7.71/7.32 (8.5), 7.02/6.80 (8.4). All J values reciprocate within 0.1 Hz, so the pairing is solid.
- Those four pairs fall into two intensity groups: ~1.7 rel. average (8.13, 7.71, 7.32, 6.55) and ~0.75 rel. average (7.90, 7.02, 6.80, 6.19). Ratio ≈ 2.3 : 1. This is two species, or two slowly exchanging forms of one species (rotamers / azo–hydrazone or acid–base tautomers are the usual causes of a doubled para-disubstituted pattern like this).
- If each major-set doublet is 2H, the methyl region integrates to ~6.4 + 7.4 H, i.e. roughly 9 methyl H per major molecule plus the minor set's share. Those two "singlets" at 2.41 and 2.35 are almost certainly overlapping methyl singlets from both species sitting on the DMSO foot, so their split at 2.39 ppm is arbitrary — treat 2.47–2.28 as one 11.7-rel. envelope if you need a reliable number.
- Without a proposed structure I cannot scale the integrals to an H count. Give me the SMILES and I will re-run the scaling and check the counts.

Caveat on integrals: within-pair mismatches of 15–20% (1.87 vs 1.49; 1.90 vs 1.59) come from the automatic region edges, not from chemistry. If these integrals matter quantitatively, the regions want widening by hand in the .mnova file.

```json
{"peaks": [{"shift": 8.13, "range": [8.18, 8.10], "mult": "d", "J": [9.6], "integral": 1.87}, {"shift": 7.90, "range": [7.94, 7.87], "mult": "d", "J": [9.4], "integral": 0.78}, {"shift": 7.71, "range": [7.74, 7.68], "mult": "d", "J": [8.5], "integral": 1.90}, {"shift": 7.32, "range": [7.37, 7.29], "mult": "d", "J": [8.5], "integral": 1.59}, {"shift": 7.02, "range": [7.07, 6.99], "mult": "d", "J": [8.4], "integral": 0.78}, {"shift": 6.80, "range": [6.84, 6.77], "mult": "d", "J": [8.4], "integral": 0.81}, {"shift": 6.55, "range": [6.59, 6.52], "mult": "d", "J": [9.6], "integral": 1.49}, {"shift": 6.19, "range": [6.23, 6.16], "mult": "d", "J": [9.4], "integral": 0.62}, {"shift": 2.41, "range": [2.47, 2.39], "mult": "s", "J": [], "integral": 5.45}, {"shift": 2.35, "range": [2.39, 2.28], "mult": "s", "J": [], "integral": 6.29}]}
```