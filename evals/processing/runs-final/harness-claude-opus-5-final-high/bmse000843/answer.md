## Processing

One pass in MestReNova: Advised Processing (window + FT), automatic phase (ph0 1.6, ph1 1.5), full-auto Whittaker baseline, then reference by solvent. The CDCl₃ residual was confirmed by its ¹³C satellites (±104.5 Hz, J = 209 Hz) and the axis was set with it (7.285 → 7.260 ppm), so the referencing is on solid evidence rather than on a TMS guess.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-203434/spectrum.png`
Processed document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-203434/processed.mnova`

## Peak table

1H NMR (500 MHz, CDCl₃)

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 9.88 | 9.89–9.86 | s | – | 1 |
| 7.39 | 7.43–7.34 | m (2 overlapping dd) | – | 2 |
| 6.93 | 6.96–6.89 | t | 7.5 | 1 |
| 2.27 | 2.29–2.25 | s | – | 3 |

Not compound: the sharp line at 1.61 (0.4 rel.) is water in CDCl₃; the 7.26 singlet with its satellites is residual CHCl₃. Both are excluded above.

Integrals: Mnova's raw relative values were 0.82 / 1.81 / 0.90 / 3.08. Normalising their sum to 7 H gives 0.87 / 1.92 / 0.95 / 3.26, which rounds cleanly to 1:2:1:3. No signal was picked downfield of 9.9 ppm, so if the compound carries an exchangeable OH/NH it is either broadened out or outside the plotted window — worth checking the raw spectral width before you call the proton count complete.

What I verified vs. inferred: the shifts, the 7.5 Hz triplet coupling and the integral ratios come from the processed data. The following is inference, not a measurement — three mutually coupled aromatic H (one of them a clean triplet, J 7.5) plus a 3 H singlet at 2.27 and a 1 H singlet at 9.88 is the pattern of a methyl benzaldehyde with a 1,2,3-trisubstituted ring, e.g. 2-hydroxy-3-methylbenzaldehyde; I did not confirm the identity of the sample, and the missing OH is the open question. If you tell me the structure I can rescale the integrals to the exact H count and assign the 7.39 multiplet into its two dd's.

```json
{"peaks": [
  {"shift": 9.88, "range": [9.86, 9.89], "mult": "s", "J": [], "integral": 1.0},
  {"shift": 7.39, "range": [7.34, 7.43], "mult": "m", "J": [], "integral": 2.0},
  {"shift": 6.93, "range": [6.89, 6.96], "mult": "t", "J": [7.5], "integral": 1.0},
  {"shift": 2.27, "range": [2.25, 2.29], "mult": "s", "J": [], "integral": 3.0}
]}
```