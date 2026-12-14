## Processing

One pass in MestReNova was enough: Advised Processing (FT + window + zero-fill), automatic phase (ph0 1.4°, ph1 3.1°), full-auto Whittaker baseline, then reference by solvent.

- Residual CHCl3 found at 7.306 ppm and confirmed as CDCl3 by its ¹³C satellites (±104.5 Hz, ¹J = 209 Hz); the axis was shifted −0.046 ppm to put it at 7.260.
- That correction independently puts the sharp singlet at **−0.004 ppm**, i.e. TMS at 0.00. Two independent references agree, so no manual re-referencing was applied.
- 500 MHz, CDCl3.

Spectrum (plot): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-211809/spectrum.png`
Processed document: `.../1H-mnova-211809/processed.mnova`

## Peak table

No structure was supplied, so integrals are relative. I set the scale from the four clean one-proton multiplets (2.54, 2.30, 1.86, 2.74), which all come out at 0.94–1.02, so **1.00 ≈ 1 H** on this scale.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral | note |
|---|---|---|---|---|---|
| 7.36 | 7.40–7.34 | t | 1.7 | 0.62 | β-substituted-furan-type H-5 |
| 7.23 | 7.31–7.21 | m | – | 1.12 | overlaps residual CHCl3 (7.26); compound part ≈0.6 |
| 6.27 | 6.31–6.25 | dd | 1.8, 0.9 | 0.68 | furan-type H-4 |
| 2.74 | 2.79–2.70 | qd | 6.7, 0.8 | 0.94 | CH of the 1.12 CH3 doublet |
| 2.54 | 2.59–2.49 | dddd | 14.5, 11.4, 5.7, 1.1 | 1.02 | geminal partner of 1.86 |
| 2.44 | 2.49–2.38 | m | – | 2.05 | |
| 2.30 | 2.36–2.25 | t (≈dd) | 13.9, 0.9 | 1.01 | |
| 1.99 | 2.06–1.92 | m | – | 1.89 | |
| 1.86 | 1.92–1.81 | ddd | 14.5, 11.1, 5.7 | 0.99 | geminal partner of 2.54 |
| 1.62 | 1.74–1.52 | m | – | 3.34 | |
| 1.45 | 1.52–1.39 | m | – | 2.49 | |
| 1.20 | 1.28–1.14 | m | – | 4.23 | |
| 1.12 | 1.14–1.06 | d | 6.7 | 3.01 | CH3 |
| 0.89 | 0.96–0.81 | m | – | 6.35 | two overlapping CH3 doublets, ~6 H |

Touch-ups I made to Mnova's automatic output, and why:

- **0.00 ppm (s, 0.80) removed** from the compound list: that is TMS, the internal reference.
- **7.23** was labelled "p, J = 1.2". It is a broad furan H-2-type singlet sitting under the residual CHCl3 line; it is not a pentet. Its integral is not usable for the compound.
- **0.89** was labelled "d, J = 12.0 Hz". A 12 Hz methyl doublet is not chemically possible; GSD fitted one doublet across two methyl doublets whose centres are ~12 Hz (0.024 ppm) apart. Reported as a 6 H multiplet; if you need the individual J values (expect ~6.6 Hz each) they want resolution enhancement or a higher-field re-run.
- **2.30** "td, 13.9, 0.9" is better read as an apparent t (geminal + one axial vicinal ≈ 13.9).

One thing worth flagging: the three furan-type protons integrate to ~0.65 H each against a 3.00 H methyl doublet and ~1.00 H methine multiplets. Those ratios are not reconcilable with a single compound, so the sample is most likely a **mixture** (an aromatic/furanoid component at roughly 0.6–0.7 relative, plus a saturated component carrying the 1.12 d and the two 0.89 doublets), or the aromatic region is under-integrated. Total aliphatic integral is ~26–27 H. Give me the expected structure and I will rescale the integrals to the proton count and assign.

```json
{"peaks": [
  {"shift": 7.36, "range": [7.40, 7.34], "mult": "t", "J": [1.7], "integral": 0.62},
  {"shift": 7.23, "range": [7.31, 7.21], "mult": "m", "J": [], "integral": 1.12},
  {"shift": 6.27, "range": [6.31, 6.25], "mult": "dd", "J": [1.8, 0.9], "integral": 0.68},
  {"shift": 2.74, "range": [2.79, 2.70], "mult": "qd", "J": [6.7, 0.8], "integral": 0.94},
  {"shift": 2.54, "range": [2.59, 2.49], "mult": "dddd", "J": [14.5, 11.4, 5.7, 1.1], "integral": 1.02},
  {"shift": 2.44, "range": [2.49, 2.38], "mult": "m", "J": [], "integral": 2.05},
  {"shift": 2.30, "range": [2.36, 2.25], "mult": "t", "J": [13.9], "integral": 1.01},
  {"shift": 1.99, "range": [2.06, 1.92], "mult": "m", "J": [], "integral": 1.89},
  {"shift": 1.86, "range": [1.92, 1.81], "mult": "ddd", "J": [14.5, 11.1, 5.7], "integral": 0.99},
  {"shift": 1.62, "range": [1.74, 1.52], "mult": "m", "J": [], "integral": 3.34},
  {"shift": 1.45, "range": [1.52, 1.39], "mult": "m", "J": [], "integral": 2.49},
  {"shift": 1.20, "range": [1.28, 1.14], "mult": "m", "J": [], "integral": 4.23},
  {"shift": 1.12, "range": [1.14, 1.06], "mult": "d", "J": [6.7], "integral": 3.01},
  {"shift": 0.89, "range": [0.96, 0.81], "mult": "m", "J": [], "integral": 6.35}
]}
```