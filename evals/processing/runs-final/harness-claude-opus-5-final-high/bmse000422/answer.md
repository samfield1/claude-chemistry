## Processing

One pass in MestReNova: Advised Processing (window + FT), automatic phase (ph0 0.9, ph1 0.2), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis.

- Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-191438/spectrum.png`
- Mnova document (for hand touch-up): `.../1H-mnova-191438/processed.mnova`
- 500 MHz, D2O. Referenced to the DSS singlet at 0.000 ppm (its CH2 lines at 2.91 and 0.63 confirm DSS, so this is firmer than referencing to HDO, which drifts with temperature).

Two decisions I made over the automated output:

1. **Solvent.** The check flagged "CDCl3 at 7.294 with 209 Hz satellites". I rejected that: CHCl3 cannot coexist with DSS and a large HDO line, and the 7.296 line is a 2.0 Hz doublet belonging to the aromatic ring. The flagged "satellites" are noise flanking that doublet. Kept D2O.
2. **Non-compound lines removed.** The 4.78–4.69 cluster (three fragments, ~1.7 H total) is residual HDO; 2.892 and 0.000 are DSS. These are out of the table below.

What is left is nine protons in a 1:1:1:1:1:1:3 pattern: CHO as a doublet (8.2), a trans-alkene pair (15.7), a 1,2,4-trisubstituted aromatic ABX set (d 2.0 / dd 8.3, 2.0 / d 8.2), and a 3H methoxy singlet. That is coniferaldehyde (4-hydroxy-3-methoxycinnamaldehyde); the phenol OH is not observed, exchanged into D2O. Integrals below are normalized to the OMe = 3H and rounded to whole protons (raw values 0.70–1.02 H; CHO and H-5 read slightly low, typical of integration over the broad outer region rather than a real deficit).

## Peak table

| δ (ppm) | Range (ppm) | Mult. | J (Hz) | Integral | Assignment |
|---|---|---|---|---|---|
| 9.46 | 9.48–9.43 | d | 8.2 | 1H | CHO |
| 7.67 | 7.70–7.64 | d | 15.7 | 1H | ArCH= (H-β) |
| 7.30 | 7.32–7.28 | d | 2.0 | 1H | H-2 |
| 7.24 | 7.27–7.21 | dd | 8.3, 2.0 | 1H | H-6 |
| 6.93 | 6.95–6.90 | d | 8.2 | 1H | H-5 |
| 6.68 | 6.72–6.64 | dd | 15.6, 8.2 | 1H | =CH-CHO (H-α) |
| 3.89 | 3.91–3.87 | s | – | 3H | OCH3 |

Not from the compound: 4.78–4.69 (HDO), 2.89 and 0.00 (DSS internal standard). The OH is exchanged.

Note on multiplicities: the CHO is strictly a dd with an unresolved ~0.5 Hz allylic coupling to H-β, and H-β likewise; both are reported as a chemist would write them.

```json
{"peaks": [{"shift": 9.46, "range": [9.48, 9.43], "mult": "d", "J": [8.2], "integral": 1.0}, {"shift": 7.67, "range": [7.70, 7.64], "mult": "d", "J": [15.7], "integral": 1.0}, {"shift": 7.30, "range": [7.32, 7.28], "mult": "d", "J": [2.0], "integral": 1.0}, {"shift": 7.24, "range": [7.27, 7.21], "mult": "dd", "J": [8.3, 2.0], "integral": 1.0}, {"shift": 6.93, "range": [6.95, 6.90], "mult": "d", "J": [8.2], "integral": 1.0}, {"shift": 6.68, "range": [6.72, 6.64], "mult": "dd", "J": [15.6, 8.2], "integral": 1.0}, {"shift": 3.89, "range": [3.91, 3.87], "mult": "s", "J": [], "integral": 3.0}]}
```