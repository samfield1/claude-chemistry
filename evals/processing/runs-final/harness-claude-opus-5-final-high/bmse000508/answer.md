## Processing

One pass in MestReNova: Advised Processing (apodization, zero-fill, FT), automatic phase (ph0 = 1.8, ph1 = 0.0), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis. 400 MHz.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-193546/spectrum.png`
Processed document: `.../1H-mnova-193546/processed.mnova`

Two referencing/solvent notes, both resolved in favour of what the spectrum shows, not the header:

- A sharp singlet at 0.021 ppm (S/N 61) is TMS. The axis was shifted −0.021 ppm to put it at exactly 0.000. All values below carry that correction.
- The acqus header says D2O, but there is no HDO line at 4.79. With TMS present and the shift pattern below, this is an organic solvent (CDCl3 is the obvious candidate); no residual fine structure was resolved, so I left the TMS reference in place rather than re-referencing to a solvent line I cannot see. If you know the sample was in CDCl3, nothing changes — TMS is the better reference anyway.

## Peak table

Integrals scaled to 12 H and rounded; the 8.03 line is excluded from the compound count (see note).

| δ (ppm) | range (ppm) | mult | J (Hz) | integral |
|---|---|---|---|---|
| 9.97 | 10.00–9.95 | s | – | 1H |
| 8.03 | 8.05–8.03 | s (br) | – | 0.2H — impurity, not integral |
| 7.82 | 7.85–7.78 | d | 8.0 | 2H |
| 7.36 | 7.42–7.30 | d | 8.0 | 2H |
| 2.99 | 3.05–2.94 | sept | 6.9 | 1H |
| 1.28 | 1.32–1.23 | d | 7.0 | 6H |

Touch-ups I made to Mnova's automatic output, so you can audit them:

- 7.36 was reported as "dd, J = 8.2, 24.5 Hz". 24.5 Hz is not a coupling; GSD fitted the two lines of an AA'BB' doublet as a dd. It is a d, J ≈ 8.0 Hz, matched to the 7.82 doublet (para-disubstituted ring, ortho coupling).
- 7.82 was labelled "m"; it is the partner doublet, J ≈ 8.0 Hz.
- 2.99 was labelled a pentet; a CH coupled to six equivalent methyl protons is a septet, J = 6.9 Hz, reciprocal with the 1.28 doublet (7.0 Hz).
- The 8.03 line (0.2H, which Mnova's multiplet analysis skipped) does not belong to the 1:2:2:1:6 set. Most likely a trace aromatic impurity — e.g. the corresponding benzoic acid from aldehyde autoxidation. I cannot name it from one line, so it stays in the table, flagged.
- TMS at 0.000 omitted as the reference line.

The pattern (CHO singlet, AA'BB' pair, isopropyl septet/doublet, 1:2:2:1:6) is 4-isopropylbenzaldehyde (cuminaldehyde), which is consistent with the integral scaling to C10H12O.

```json
{"peaks": [{"shift": 9.97, "range": [10.00, 9.95], "mult": "s", "J": [], "integral": 1.0}, {"shift": 8.03, "range": [8.05, 8.03], "mult": "s", "J": [], "integral": 0.2, "note": "impurity"}, {"shift": 7.82, "range": [7.85, 7.78], "mult": "d", "J": [8.0], "integral": 2.0}, {"shift": 7.36, "range": [7.42, 7.30], "mult": "d", "J": [8.0], "integral": 2.0}, {"shift": 2.99, "range": [3.05, 2.94], "mult": "sept", "J": [6.9], "integral": 1.0}, {"shift": 1.28, "range": [1.32, 1.23], "mult": "d", "J": [7.0], "integral": 6.0}]}
```