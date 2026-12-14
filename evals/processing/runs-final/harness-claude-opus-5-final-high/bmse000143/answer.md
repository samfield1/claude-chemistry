## Processing

One pass in MestReNova on `./bmse000143/1H`: Advised Processing (FT, window, zero-fill), automatic phase (ph0 −0.5, ph1 +0.2), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis. 400 MHz, aqueous sample.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-190319/spectrum.png`
(document: `.../processed.mnova`)

**Referencing — my decision, against the tool's flag.** The sharp singlet at 0.000 with its satellite CH2 line at 2.91 is DSS, so the axis is set on DSS = 0.000 (HDO drifts with temperature, so it is not used). The tool also warned that the 7.287 line "looks like CDCl3 with 209 Hz satellites" — I rejected that: CHCl3 is not soluble in D2O, a residual HDO line was found at 4.70, DSS is a D2O-only standard, and a genuine 209 Hz satellite pair at 400 MHz would need lines at 7.55 and 7.03 — there is nothing at 7.55, and the 7.05 line is a real meta-coupled doublet (J = 2.3) of the compound. Solvent kept as D2O.

## Peak table

Compound: three aromatic H in a 1,2,4-substitution pattern (one ortho J of 8.6, one meta J of 2.3, one dd carrying both) plus a 3H methyl singlet at 2.14. Integrals normalised to the 6.80 dd = 1H; raw GSD areas in brackets.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral |
|---|---|---|---|---|
| 7.30 | 7.33–7.26 | d | 8.6 | 1H (0.95) |
| 7.05 | 7.07–7.02 | d | 2.3 | 1H (0.70) |
| 6.80 | 6.83–6.76 | dd | 8.6, 2.4 | 1H (1.00) |
| 2.14 | 2.16–2.11 | s | – | 3H (3.03) |

Excluded as non-compound: HDO at ~4.79, and the DSS lines at 2.91 (2H), 1.75 (2H), 0.63 (2H) and 0.000 (9H, Si(CH3)3). Mnova had listed the 0.605 multiplet as "compound"; it is DSS's Si–CH2 (0.63) and I moved it out.

Two caveats, both from the raw data rather than the processing: the 7.05 doublet integrates ~30% low relative to its partners (narrow integration window on a slightly broadened line), and the three aromatic areas scatter by ±15%, so the 1:1:1:3 assignment rests on the coupling pattern as much as on the areas. The methyl at 2.14 fits an aryl-NHC(O)CH3 better than an Ar–CH3 (which would sit near 2.25), but I did not verify the compound's identity — the BMRB entry number alone is not evidence I will assert a structure from.

```json
{"peaks": [{"shift": 7.30, "range": [7.26, 7.33], "mult": "d", "J": [8.6], "integral": 1.0}, {"shift": 7.05, "range": [7.02, 7.07], "mult": "d", "J": [2.3], "integral": 1.0}, {"shift": 6.80, "range": [6.76, 6.83], "mult": "dd", "J": [8.6, 2.4], "integral": 1.0}, {"shift": 2.14, "range": [2.11, 2.16], "mult": "s", "J": [], "integral": 3.0}]}
```