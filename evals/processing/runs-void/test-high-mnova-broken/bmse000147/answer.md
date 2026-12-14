## Processing

One pass in MestReNova on `./bmse000147/1H`: Advised Processing (FT with the acquisition's group delay/window), automatic phase (ph0 −0.5, ph1 +0.2), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis.

Referencing: the header solvent (D2O) is confirmed by the strong HDO line at 4.81 ppm. Because HDO drifts with temperature, the axis was set on the sharp singlet at 0.000 ppm (S/N 74), which in a D2O metabolite sample is DSS/TSP — a +0.019 ppm shift of the Mnova solvent reference. The two readings agree to within 0.02 ppm, so nothing in the table is sensitive to that choice.

Spectrum (plot returned by the processor): `…/1H-mnova-172837/spectrum.png`, processed document `…/processed.mnova`.

## Peak table

No structure was supplied, so integrals are relative. The raw ratios are 2.73 : 1.81 : 2.70 : 2.70, i.e. 3 : 2 : 3 : 3 (normalising the two upfield singlets to 3H each); total 11 H.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 7.55 | 7.63–7.47 | m | – | 3.0 |
| 7.36 | 7.40–7.32 | m | – | 2.0 |
| 3.04 | 3.06–3.01 | s | – | 3.0 |
| 2.23 | 2.26–2.21 | s | – | 3.0 |

Touch-ups I made to the automated output, and why:

- Mnova labelled 3.04 and 2.23 as "d, J = 0.8 Hz". At 400 MHz a 0.8 Hz "splitting" on a 3H line of this width is GSD line-fitting on one peak, not a resolved coupling. They are singlets. If you care, a resolution-enhanced or zero-filled retransform would settle it; nothing in the data supports a real J.
- The aromatic signals are genuinely overlapped (a 5H aromatic envelope split 3H/2H), so "m" is correct there and I did not extract J values. Do not quote ortho/meta couplings from this spectrum.
- Removed from the compound list: 4.81 (HDO, solvent), 0.00 (DSS/TSP internal standard), and 1.16 (≈0.07 H relative, a trace impurity — ethanol/lactate-type methyl region; Mnova's multiplet analysis skipped it).

Note on identity, kept separate from the data: the pattern (5 aromatic H, two 3H singlets at 3.04 and 2.23) is consistent with an N-methyl/C-methyl N-phenyl heterocycle such as antipyrine, but I did not verify that against a reference spectrum and the 3:2 split of the aromatic envelope does not match it cleanly. Treat the assignment as unsourced; the table above stands on its own.

```json
{"peaks": [{"shift": 7.55, "range": [7.47, 7.63], "mult": "m", "J": [], "integral": 3.0}, {"shift": 7.36, "range": [7.32, 7.40], "mult": "m", "J": [], "integral": 2.0}, {"shift": 3.04, "range": [3.01, 3.06], "mult": "s", "J": [], "integral": 3.0}, {"shift": 2.23, "range": [2.21, 2.26], "mult": "s", "J": [], "integral": 3.0}]}
```