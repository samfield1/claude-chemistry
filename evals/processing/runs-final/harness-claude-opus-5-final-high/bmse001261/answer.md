## Processing

One pass in MestReNova on `./bmse001261/1H`: Advised Processing (window + FT), automatic phase (ph0 1.4°, ph1 3.1°), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis. 500 MHz, CD3OD.

Reference checks:
- CD3OD confirmed from the residual CHD2 quintet (J = 1.7 Hz) — header solvent agrees.
- TMS present at −0.002 ppm after referencing on the solvent line, i.e. the two readings agree to 2 ppb. No correction applied.

Spectrum plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-211411/spectrum.png`
Processed document: `.../1H-mnova-211411/processed.mnova`

## Peak table

Integrals are Mnova's relative values, which already come out at ~1.0 per signal; I rounded to whole H.

| δ (ppm) | range (ppm) | mult | J (Hz) | H |
|---|---|---|---|---|
| 7.66 | 7.71–7.61 | d | 15.9 | 1 |
| 7.10 | 7.13–7.08 | d | 2.1 | 1 |
| 7.00 | 7.04–6.97 | dd | 8.2, 2.1 | 1 |
| 6.80 | 6.84–6.77 | d | 8.1 | 1 |
| 6.38 | 6.43–6.34 | d | 15.9 | 1 |
| 5.81 | 5.83–5.79 | s | – | 1 |

Removed from the compound list: 4.92 (HDO/exchangeable OH, broad, int ~5) and 3.31 (CD3OD CHD2 quintet). Mnova had flagged both as multiplets it could not fit.

What the pattern says (inferred, not asked for): the 15.9 Hz pair is a *trans*-disubstituted alkene, and 7.10 (d, 2.1) / 7.00 (dd, 8.2, 2.1) / 6.80 (d, 8.1) is a 1,2,4-trisubstituted ring with an oxygen-rich 3,4-pattern — a *trans*-cinnamoyl catechol such as caffeic acid. The 5.81 singlet does not belong to that skeleton; it integrates like a full proton, so it is either an exchangeable/olefinic proton of a different compound in the tube or a co-solute. I left it in the table rather than discarding it, since I cannot name it.

```json
{"peaks": [
  {"shift": 7.66, "range": [7.61, 7.71], "mult": "d", "J": [15.9], "integral": 1.0},
  {"shift": 7.10, "range": [7.08, 7.13], "mult": "d", "J": [2.1], "integral": 1.0},
  {"shift": 7.00, "range": [6.97, 7.04], "mult": "dd", "J": [8.2, 2.1], "integral": 1.0},
  {"shift": 6.80, "range": [6.77, 6.84], "mult": "d", "J": [8.1], "integral": 1.0},
  {"shift": 6.38, "range": [6.34, 6.43], "mult": "d", "J": [15.9], "integral": 1.0},
  {"shift": 5.81, "range": [5.79, 5.83], "mult": "s", "J": [], "integral": 1.0}
]}
```