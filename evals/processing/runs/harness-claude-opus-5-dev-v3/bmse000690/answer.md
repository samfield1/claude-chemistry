## Processing

One pass in MestReNova on `./bmse000690/1H` (Bruker, 499.84 MHz → 500 MHz, `zg30`, 2010 dataset, TopSpin path `CQ-09933-EtOD-111709`, solvent EtOD):

- Advised Processing (apodization, zero-fill, FT)
- automatic phase correction (ph0 −1.2, ph1 +0.6)
- full-auto Whittaker baseline
- referencing: Mnova's solvent reference left a sharp, very intense singlet (S/N 8800) at +0.028 ppm. That is added TMS, not grease, so I re-referenced it to 0.000. The correction is confirmed by the residual ethanol, which then falls at 1.111/3.556 ppm (lit. ~1.11/3.56) instead of 1.139/3.584.
- GSD peak picking + Mnova automatic multiplet analysis.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-163542/spectrum.png` (document `processed.mnova` alongside it, if you want to re-fit multiplets by hand).

## Peak table

Integrals scaled so the 5.07 singlet = 2H (factor 0.885 on Mnova's relative numbers).

| δ (ppm) | range (ppm) | mult | J (Hz) | int (H) | assignment |
|---|---|---|---|---|---|
| 8.08 | 8.11–8.06 | d | 8.2 | 1.0 | peri ArH |
| 7.80 | 7.86–7.73 | m (2 overlapping d, J ≈ 8) | – | 2.0 | ArH |
| 7.47 | 7.57–7.37 | m | – | 3.9 | 4 × ArH |
| 5.07 | 5.09–5.05 | s | – | 2.0 | ArCH2O |
| 4.59 | 4.61–4.58 | s (br) | – | 1.2 | exchangeable OH/HDO |
| 5.33 | 5.35–5.32 | s | – | (14) | **solvent** EtOD/HDO hydroxyl pool |
| 3.56 | 3.57–3.54 | q, 7.0 (Mnova called it "s") | 7.0 | (1.0) | **solvent** residual ethanol CH2 |
| 1.11 | 1.14–1.09 | t, 7.0 (Mnova called it "p, 1.8") | 7.0 | (1.2) | **solvent** residual ethanol CH3 |
| 0.00 | – | s | – | – | TMS |

Touch-ups I made to Mnova's output: the two lines at 3.56 and 1.11 are the residual-ethanol quartet/triplet (Mnova's "s" and "p, J = 1.8" are mis-fits of partially deuterated, low-S/N lines) and are moved out of the compound list along with 5.33 and TMS; integrals rounded to protons.

## What I verified vs. inferred

Verified from the data: the shifts, ranges, multiplicities, J values and relative integrals above, the 500 MHz field, the EtOD solvent (header *and* the residual ethanol lines), and the +0.028 ppm referencing error.

Inferred, not proven: the aromatic pattern (1H d at 8.08 with J = 8.2, 2H near 7.80, 4H near 7.47 = 7 ArH) plus a 2H singlet at 5.07 and one exchangeable H is the signature of a 1-substituted naphthalene bearing CH2OH, i.e. 1-naphthalenemethanol (10 H total, consistent with the scaled integrals). I did not confirm this with a 13C or mass spectrum, and the 4.59 line could equally be residual water rather than the hydroxyl — in neat EtOD the hydroxyl should be averaged into the 5.33 pool, which is the one thing that does not fit cleanly. If the identity matters, a 13C or HSQC on the same sample settles it.

The 7.80 and 7.47 envelopes are genuinely overlapped at this field; I would not quote individual J values there without a resolution-enhanced or higher-field spectrum.

```json
{"peaks": [{"shift": 8.08, "range": [8.06, 8.11], "mult": "d", "J": [8.2], "integral": 1.0}, {"shift": 7.80, "range": [7.73, 7.86], "mult": "m", "J": [], "integral": 2.0}, {"shift": 7.47, "range": [7.37, 7.57], "mult": "m", "J": [], "integral": 4.0}, {"shift": 5.07, "range": [5.05, 5.09], "mult": "s", "J": [], "integral": 2.0}, {"shift": 4.59, "range": [4.58, 4.61], "mult": "br s", "J": [], "integral": 1.0}]}
```