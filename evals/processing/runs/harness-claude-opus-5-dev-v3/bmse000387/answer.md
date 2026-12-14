## Processing

One pass in MestReNova: Advised Processing (window, FT, zero-fill), automatic phase (ph0 0.5, ph1 0.2), full-auto Whittaker baseline, then referencing. 500 MHz, D2O.

Referencing note: Mnova first referenced on the residual HDO (4.651 → 4.790). The sample also has a sharp singlet (S/N 373) at −0.010 ppm, which in a D2O metabolomics sample is the internal standard (DSS/TMS at 0.000). I re-referenced on that line, +0.010 ppm to the whole axis. The correction is 5 Hz, so it changes nothing qualitatively.

Integral note: I rescaled by hand. The SMILES I passed carries 6 exchangeable H (4 OH + CO2H), which are invisible in D2O, so Mnova's "18 H" normalisation is wrong; the correct basis is 12 non-exchangeable H. The relative integrals divide cleanly as 1:1:1:1:1:1:1:1:2:2 = 12 H.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-162754/spectrum.png` (processed document `processed.mnova` in the same folder; it carries Mnova's solvent reference, not the +0.010 re-reference).

## Peak table

1H NMR (500 MHz, D2O, DSS 0.00 ppm)

| δ (ppm) | Range (ppm) | Mult | J (Hz) | Integral (H) |
|---|---|---|---|---|
| 7.55 | 7.58–7.51 | d | 15.9 | 1 |
| 7.09 | 7.11–7.07 | d | 2.1 | 1 |
| 7.03 | 7.06–7.00 | dd | 8.2, 2.1 | 1 |
| 6.90 | 6.92–6.87 | d | 8.2 | 1 |
| 6.28 | 6.31–6.24 | d | 16.0 | 1 |
| 5.34 | 5.38–5.29 | ddd | 11.3, 9.8, 4.7 | 1 |
| 4.28 | 4.31–4.25 | app q | 3.3 | 1 |
| 3.89 | 3.92–3.86 | dd | 9.9, 3.3 | 1 |
| 2.21 | 2.27–2.14 | m | — | 2 |
| 2.06 | 2.11–2.00 | m | — | 2 |

Not part of the compound: HDO ~4.79, DSS/TMS singlet 0.00 (plus its DSS methylene multiplets if present near 0.6/1.7/2.9 — excluded from the table above by Mnova's compound selection).

Touch-ups I made to the automated output: labelled 7.03 as dd with J ordered large-to-small, kept 4.28 as an apparent quartet (it is a ddd with three similar ~3.3 Hz couplings, not a true quartet), and left 2.21/2.06 as multiplets — these are the two diastereotopic ring CH2 groups whose four protons overlap into two 2H envelopes.

## What the spectrum says (inferred, not tool-verified)

The pattern is chlorogenic acid (caffeoylquinic acid), consistent with the dataset ID:
- 7.55/6.28, J = 16 Hz: *trans* cinnamoyl CH=CH.
- 7.09 (d, 2.1), 7.03 (dd, 8.2/2.1), 6.90 (d, 8.2): 1,2,4-trisubstituted catechol ring.
- From the J network, the cyclohexane fragment is CH2–CH(O-acyl, 5.34)–CH(OH, 3.89)–CH(OH, 4.28)–CH2, with the 11.3/9.8 Hz couplings at 5.34 marking axial–axial relationships.

Which of the two equivalent-by-symmetry-of-numbering positions bears the caffeoyl group (3-O- vs 5-O-, i.e. the 3-CQA/5-CQA naming conflict) cannot be settled from this 1D alone; it needs HMBC or a reference standard. I did not verify the identity against a database structure.

```json
{"peaks": [{"shift": 7.55, "range": [7.51, 7.58], "mult": "d", "J": [15.9], "integral": 1.0}, {"shift": 7.09, "range": [7.07, 7.11], "mult": "d", "J": [2.1], "integral": 1.0}, {"shift": 7.03, "range": [7.00, 7.06], "mult": "dd", "J": [8.2, 2.1], "integral": 1.0}, {"shift": 6.90, "range": [6.87, 6.92], "mult": "d", "J": [8.2], "integral": 1.0}, {"shift": 6.28, "range": [6.24, 6.31], "mult": "d", "J": [16.0], "integral": 1.0}, {"shift": 5.34, "range": [5.29, 5.38], "mult": "ddd", "J": [11.3, 9.8, 4.7], "integral": 1.0}, {"shift": 4.28, "range": [4.25, 4.31], "mult": "q", "J": [3.3], "integral": 1.0}, {"shift": 3.89, "range": [3.86, 3.92], "mult": "dd", "J": [9.9, 3.3], "integral": 1.0}, {"shift": 2.21, "range": [2.14, 2.27], "mult": "m", "J": [], "integral": 2.0}, {"shift": 2.06, "range": [2.00, 2.11], "mult": "m", "J": [], "integral": 2.0}]}
```