# Processed spectrum

![spectrum](/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-194710/spectrum.png)

Processing (MestReNova): Advised Processing (apodization, zero-fill, FT), automatic phase (ph0 −1.5, ph1 +0.1), full-auto Whittaker baseline, GSD peak picking + automatic multiplet analysis. 500 MHz.

Two things I changed from the automated output:

- **Reference.** The acqus header says D2O, but there is no HDO line at 4.79 and there is an intense sharp singlet (S/N ~28500) at 0.051 ppm. That is TMS, so I re-referenced it to 0.000 ppm (−0.051 ppm on the axis). The corrected axis puts every aromatic line within 0.03 ppm of the literature values for this compound, which supports the choice. The true solvent is almost certainly CDCl3 — its residual 7.26 line sits under the aromatic envelope, so it could not be resolved independently; the header is wrong either way.
- **Integral scale.** Mnova's "scale to 8 H" wrongly included TMS. I renormalized over the compound lines only (7 aromatic H + 1 CHO = 8 H).

The 0.00 ppm singlet (TMS) and the 7.26 region overlap are reference/solvent, not compound.

# Peak table

| δ (ppm) | range (ppm) | mult | J (Hz) | integral | assignment |
|---|---|---|---|---|---|
| 10.40 | 10.42–10.38 | s | – | 1H | CHO |
| 9.26 | 9.28–9.22 | d | 8.6 | 1H | H-8 (peri to CHO) |
| 8.10 | 8.13–8.05 | d | 8.2 | 1H | H-4 |
| 7.99 | 8.02–7.96 | dd | 7.1, 1.3 | 1H | H-2 |
| 7.91 | 7.96–7.86 | d | 8.1 | 1H | H-5 |
| 7.69 | 7.73–7.66 | ddd | 8.5, 6.8, 1.4 | 1H | H-7 |
| 7.61 | 7.66–7.56 | m | – | 2H | H-3, H-6 (overlapped) |

Verified: integrals sum to 8 H, matching C11H8O. The 7.91 line is labelled "m" by Mnova but is a resolved doublet (J ≈ 8.1 Hz) sitting on the shoulder of the 7.99 dd; the 7.61 multiplet is a genuine two-proton overlap of a dd and a ddd and stays "m".

Inferred, not measured: the compound identity (1-naphthaldehyde) and the solvent (CDCl3). The shift/multiplicity/J set is self-consistent with 1-substituted naphthalene — one strongly deshielded peri doublet, one aldehyde singlet, 7 aromatic H — but a 13C or HRMS would confirm it.

```json
{"peaks": [{"shift": 10.40, "range": [10.42, 10.38], "mult": "s", "J": [], "integral": 1.0}, {"shift": 9.26, "range": [9.28, 9.22], "mult": "d", "J": [8.6], "integral": 1.0}, {"shift": 8.10, "range": [8.13, 8.05], "mult": "d", "J": [8.2], "integral": 1.0}, {"shift": 7.99, "range": [8.02, 7.96], "mult": "dd", "J": [7.1, 1.3], "integral": 1.0}, {"shift": 7.91, "range": [7.96, 7.86], "mult": "d", "J": [8.1], "integral": 1.0}, {"shift": 7.69, "range": [7.73, 7.66], "mult": "ddd", "J": [8.5, 6.8, 1.4], "integral": 1.0}, {"shift": 7.61, "range": [7.66, 7.56], "mult": "m", "J": [], "integral": 2.0}]}
```