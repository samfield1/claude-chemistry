**Spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-212027/spectrum.png`
(processed Mnova document in the same folder)

Processing done in MestReNova: Advised Processing (window/FT/zero-fill), automatic phase (ph0 1.4, ph1 3.1), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis. Referencing: the DMSO residual put the axis within 0.004 ppm of the TMS singlet (S/N 66), so the axis sits on TMS at 0.000 ppm. 500 MHz, DMSO-d6.

The pattern — one COOH, one phenol OH, an AA′BB′ pair of 2H, and two mutually coupled 2H triplets (J 7.6 Hz) — is 3-(4-hydroxyphenyl)propanoic acid, which is what BMSE001295 is. Integrals below are scaled to that 10-H formula.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) | assignment |
|---|---|---|---|---|---|
| 12.08 | 12.15–12.02 | s (br) | – | 1 (0.57 obs) | COOH |
| 9.17 | 9.24–9.10 | s (br) | – | 1 (0.66 obs) | ArOH |
| 7.00 | 7.07–6.97 | d (AA′BB′) | ~8.4 | 2 | H-2/H-6 |
| 6.65 | 6.73–6.62 | d (AA′BB′) | ~8.4 | 2 | H-3/H-5 |
| 2.70 | 2.78–2.64 | t | 7.6 | 2 | ArCH2 |
| 2.45 | 2.49–2.39 | t | 7.6 | 2 | CH2CO |

Touch-ups I made to the automated table, and why:

- 3.38 (0.91) and 2.504 (0.27) removed: HDO and the DMSO-d5 residual quintet, not compound. Mnova flagged both as multiplets it skipped.
- 2.451 was auto-labelled "dd, 7.2/8.1". It is one line of a coupled CH2CH2 pair; the two values are the GSD line-spacing scatter around a single triplet coupling. Reported as t, 7.6 Hz, reciprocal with the 2.70 triplet.
- The aromatic signals are an AA′BB′ system, labelled "m" by the automated analysis. A chemist writes them as doublets; the ~8.4 Hz is the ortho coupling expected for a para-disubstituted ring, not a value the auto-analysis resolved — treat it as approximate.
- The two exchangeable protons integrate low (0.57, 0.66 against 1.00 expected) because of exchange broadening with residual water; that is normal and not an integration error. The four CH/CH2 environments come out at 1.83, 1.77, 2.01, 1.99 H, i.e. 2 H each within 10%.

```json
{"peaks": [{"shift": 12.08, "range": [12.15, 12.02], "mult": "s", "J": [], "integral": 1.0}, {"shift": 9.17, "range": [9.24, 9.10], "mult": "s", "J": [], "integral": 1.0}, {"shift": 7.00, "range": [7.07, 6.97], "mult": "d", "J": [8.4], "integral": 2.0}, {"shift": 6.655, "range": [6.73, 6.62], "mult": "d", "J": [8.4], "integral": 2.0}, {"shift": 2.695, "range": [2.78, 2.64], "mult": "t", "J": [7.6], "integral": 2.0}, {"shift": 2.451, "range": [2.49, 2.39], "mult": "t", "J": [7.6], "integral": 2.0}]}
```