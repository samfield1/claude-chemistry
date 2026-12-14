## Processing

One pass in MestReNova: Advised Processing (FT, window, zero-fill), automatic phase (ph0 −3.2, ph1 +0.2), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis.

Two things I corrected rather than accepted:

- **Solvent.** The acqus header says D2O. The spectrum says DMSO-d6: a residual multiplet at 2.51 (the CHD2 quintet), water at 3.37, and — decisively — two exchangeable 1H broad singlets at 8.52 and 8.15 that would be gone in D2O. I re-ran with `solvent=DMSO-d6`.
- **Reference.** A sharp singlet (S/N ≈ 1270) sits at 0.000 after referencing DMSO to 2.500; TMS and the solvent line agree to 0.011 ppm, so the axis is on TMS.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-201023/spectrum.png`
Mnova document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-201023/processed.mnova`

The compound is 1-methylnicotinamide (BMRB-style metabolite standard; counter-ion not seen by 1H). Four aromatic protons in a 1,3-disubstituted pyridinium pattern, a 3H N-methyl singlet at 4.41, and a primary amide NH2 as two separate broad singlets.

## Peak table

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) | assignment |
|---|---|---|---|---|---|
| 9.41 | 9.44–9.38 | d | 1.8 | 1 | H2 (N=CH, between N-Me and C(O)NH2) |
| 9.12 | 9.15–9.08 | d | 6.1 | 1 | H6 |
| 8.91 | 8.95–8.87 | dt | 8.2, 1.5 | 1 | H4 |
| 8.52 | 8.58–8.44 | br s | – | 1 | CONH2 (a) |
| 8.26 | 8.30–8.22 | dd | 8.1, 6.1 | 1 | H5 |
| 8.15 | 8.22–8.08 | br s | – | 1 | CONH2 (b) |
| 4.41 | 4.44–4.38 | s | – | 3 | N-CH3 |

Not from the compound: 3.37 (H2O), 2.51 (DMSO-d6), 0.00 (TMS).

Notes on the automated output I changed: Mnova's 8.52 and 8.15 "s" are the two amide NH protons, broad from restricted rotation — labelled br s. The 9.41 doublet (J = 1.8) is H2 showing only its meta coupling to H4; its couplings to H6 (~1.5) and H5 are unresolved, so some would write it br s. J reciprocity checks out: 6.1 Hz shared by H6/H5 and 8.1–8.2 Hz shared by H4/H5. Integrals scaled to the 9 H of the formula C7H9N2O+; raw relative values were 0.93–0.98 per aromatic/NH and 2.71 for the methyl.

```json
{"peaks": [{"shift": 9.41, "range": [9.38, 9.44], "mult": "d", "J": [1.8], "integral": 1.0}, {"shift": 9.12, "range": [9.08, 9.15], "mult": "d", "J": [6.1], "integral": 1.0}, {"shift": 8.91, "range": [8.87, 8.95], "mult": "dt", "J": [8.2, 1.5], "integral": 1.0}, {"shift": 8.52, "range": [8.44, 8.58], "mult": "br s", "J": [], "integral": 1.0}, {"shift": 8.26, "range": [8.22, 8.30], "mult": "dd", "J": [8.1, 6.1], "integral": 1.0}, {"shift": 8.15, "range": [8.08, 8.22], "mult": "br s", "J": [], "integral": 1.0}, {"shift": 4.41, "range": [4.38, 4.44], "mult": "s", "J": [], "integral": 3.0}]}
```