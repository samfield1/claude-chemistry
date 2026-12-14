## Processing

One pass in MestReNova, no touch-up needed:

- Advised Processing (apodisation, zero-fill, FT), automatic phase (ph0 −1.6, ph1 +0.1), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis.
- 499.84 MHz, 300 K, 5 mm TXI, TD 32768, SW 14.01 ppm, NS 4.
- Plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-171427/spectrum.png`
  (processed document: `.../processed.mnova`)

**On the solvent flag.** Mnova warned that the header says D2O but there is no residual HDO line at 4.79. The acquisition file explains it and the header is right: `PULPROG = zgpr` (1D with f1 presaturation) and `O1 = 2349.75 Hz` on `SFO1 = 499.8423 MHz`, i.e. the saturation was placed at **4.70 ppm**. The water line is burned out by design, so there is nothing to re-reference to; I kept D2O and left the axis as found (a sharp line at 0.000 ppm, DSS/TSP, was used as the reference and needed no shift). Treat 4.5–4.9 ppm as a dead zone — any compound resonance there is suppressed and not quantifiable.

## Peak table

Integrals are relative (no structure given); I scaled them so that the three resolved one-proton dd's at 2.23/2.11/2.04 are 1H, which puts every other signal within 0.1 H of a whole number.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 7.28 | 7.32–7.24 | m | – | 2 |
| 7.08 | 7.11–7.03 | m | – | 2 |
| 3.55 | 3.60–3.50 | m (apparent dqd, 12.4, 6.1, 2.1) | – | 2 |
| 3.33 | 3.36–3.30 | s | – | 0.5 (methanol impurity) |
| 2.69 | 2.75–2.63 | m | – | 3 |
| 2.23 | 2.27–2.18 | dd | 13.3, 8.5 | 1 |
| 2.11 | 2.15–2.08 | dd | 11.9, 7.3 | 1 |
| 2.04 | 2.08–2.00 | dd | 11.9, 7.4 | 1 |
| 1.94 | 1.99–1.88 | m | ~13.9, 6.9 | 1 |
| 1.54 | 1.60–1.46 | m | – | 2 |
| 1.26 | 1.29–1.19 | s | – | 9 |
| 1.04 | 1.08–0.97 | m (two overlapping d) | ~6.3 | 6 |
| 0.77 | 0.81–0.72 | d | 6.5 | 3 |

Changes I made to Mnova's automatic labels, and why:

- 1.54: Mnova called it "dt 10.6, 21.1". A 21 Hz coupling here is not physical; the fit is reading two overlapping signals. Reported as m.
- 3.55 and 1.94: the multi-J fits (dqd, dq) are plausible in form but the lines are not clean enough at this S/N to quote J; reported as m with the apparent values in parentheses.
- 1.04: Mnova's "dd 2.6, 6.3" is two methyl doublets (6H) sitting on top of each other, not a dd.
- 3.33 s moved out of the compound list — methanol in D2O. Its presence is itself consistent with the D2O assignment.
- 1.26 is a sharp 9H singlet. If your compound has no tert-butyl, this is tert-butanol/contaminant and should come out of the compound integral too; I left it in the table because I don't have the structure.

Two things I did not check: the identity of the compound (I was not given one, and the 4 aromatic H + 9H singlet + three methyl-region doublets pattern looks like it may be a mixture rather than one species), and absolute quantitation (no internal standard concentration supplied).

```json
{"peaks": [{"shift": 7.28, "range": [7.24, 7.32], "mult": "m", "J": [], "integral": 2.0}, {"shift": 7.08, "range": [7.03, 7.11], "mult": "m", "J": [], "integral": 2.0}, {"shift": 3.55, "range": [3.50, 3.60], "mult": "m", "J": [], "integral": 2.0}, {"shift": 3.33, "range": [3.30, 3.36], "mult": "s", "J": [], "integral": 0.5}, {"shift": 2.69, "range": [2.63, 2.75], "mult": "m", "J": [], "integral": 3.0}, {"shift": 2.23, "range": [2.18, 2.27], "mult": "dd", "J": [13.3, 8.5], "integral": 1.0}, {"shift": 2.11, "range": [2.08, 2.15], "mult": "dd", "J": [11.9, 7.3], "integral": 1.0}, {"shift": 2.04, "range": [2.00, 2.08], "mult": "dd", "J": [11.9, 7.4], "integral": 1.0}, {"shift": 1.94, "range": [1.88, 1.99], "mult": "m", "J": [], "integral": 1.0}, {"shift": 1.54, "range": [1.46, 1.60], "mult": "m", "J": [], "integral": 2.0}, {"shift": 1.26, "range": [1.19, 1.29], "mult": "s", "J": [], "integral": 9.0}, {"shift": 1.04, "range": [0.97, 1.08], "mult": "m", "J": [6.3], "integral": 6.0}, {"shift": 0.77, "range": [0.72, 0.81], "mult": "d", "J": [6.5], "integral": 3.0}]}
```