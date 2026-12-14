## Processing

One pass in MestReNova: Advised Processing (apodization, zero-fill, FT), automatic phase (ph0 −1.5, ph1 0.0), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis. 500 MHz, D₂O.

**Referencing — one correction applied.** Mnova first referenced on the HDO line (4.740 → 4.790), which left the sharp internal-standard singlet at 0.054 ppm. HDO drifts with temperature, so the internal standard wins: I re-referenced that line to 0.000 (−0.054 ppm on the whole axis). Supporting evidence that this is the right axis: the singlet at 3.390 moves to **3.336**, which is methanol in D₂O (3.34) essentially exactly, and HDO lands at 4.746 (reasonable for a sample run slightly above 25 °C).

Spectrum (re-referenced): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-200334/spectrum.png`
Processed document: `…/1H-mnova-200334/processed.mnova` (note: it carries Mnova's solvent reference, not the −0.054 shift).

## Peak table

Integrals are Mnova's relative values, normalized so the aromatic doublet at 7.23 = 2.00 H.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral | note |
|---|---|---|---|---|---|
| 9.43 | 9.45–9.41 | s | – | 0.78 | CHO; no coupling partner in the spectrum → second component (see below) |
| 7.23 | 7.26–7.19 | d (AA′ of AA′BB′) | ≈8.5 (not fitted) | 2.00 | para-disubstituted ring |
| 6.71 | 6.74–6.67 | d (BB′) | ≈8.5 (not fitted) | 1.86 | |
| 6.42 | 6.46–6.38 | dt | 15.9, 1.7 | 0.95 | Ar–CH=, *trans* |
| 6.13 | 6.17–6.08 | dt | 15.9, 5.4 | 1.01 | =CH–CH₂ |
| 4.06 | 4.09–4.03 | dd | 5.5, 1.7 | 2.09 | =CH–**CH₂**–O (Mnova labelled this "td"; only one vicinal partner exists, so it is a dd — a doublet with allylic fine coupling) |
| 3.34 | 3.35–3.32 | s | – | 0.69 | methanol |
| 2.50 | 2.51–2.49 | m | – | 0.28 | unassigned minor |
| 1.24 | 1.24–1.23 | m | – | 0.07 | unassigned minor |

Removed from the compound list: HDO at 4.75 and the standard singlet at 0.00.

What the coupling network says, as opposed to what I am guessing: the 15.9 Hz pair plus the 5.4/5.5 and 1.7 Hz reciprocal couplings define an intact **(E)-Ar–CH=CH–CH₂OH** unit on a *para*-disubstituted ring (2H + 2H at 7.23/6.71), i.e. a p-hydroxycinnamyl (coumaryl) alcohol type skeleton, 8 H accounted for. The 8.5 Hz ortho coupling is the expected value for that pattern but Mnova did not resolve/fit it, so treat it as inferred.

The aldehyde singlet at 9.43 is a genuine, strong line (0.78 H on this scale) with no vicinal partner and no aromatic set of its own that I can separate from the main one — so it is a second species, most plausibly the corresponding cinnamaldehyde/benzaldehyde-type oxidation product whose aryl protons sit under the 7.23/6.71 envelope. That would also explain why the 7.23 integral (2.00) runs a little high relative to 6.71 (1.86) and why the olefinic/CH₂ integrals are not perfectly 1:1:2. I did not deconvolute the overlap.

```json
{"peaks": [{"shift": 9.43, "range": [9.45, 9.41], "mult": "s", "J": [], "integral": 0.78}, {"shift": 7.23, "range": [7.26, 7.19], "mult": "d", "J": [8.5], "integral": 2.0}, {"shift": 6.71, "range": [6.74, 6.67], "mult": "d", "J": [8.5], "integral": 1.86}, {"shift": 6.42, "range": [6.46, 6.38], "mult": "dt", "J": [15.9, 1.7], "integral": 0.95}, {"shift": 6.13, "range": [6.17, 6.08], "mult": "dt", "J": [15.9, 5.4], "integral": 1.01}, {"shift": 4.06, "range": [4.09, 4.03], "mult": "dd", "J": [5.5, 1.7], "integral": 2.09}, {"shift": 3.34, "range": [3.35, 3.32], "mult": "s", "J": [], "integral": 0.69}, {"shift": 2.5, "range": [2.51, 2.49], "mult": "m", "J": [], "integral": 0.28}, {"shift": 1.24, "range": [1.24, 1.23], "mult": "m", "J": [], "integral": 0.07}]}
```