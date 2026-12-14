## Processing

One pass in MestReNova on `./bmse000105/1H` (Bruker, zg, 400.13 MHz, 32 k points, D2O): Advised Processing (DC + window + zero-fill + FT), automatic phase (ph0 −0.7, ph1 +0.3), full-auto Whittaker baseline, then referencing.

Referencing note: the header solvent D2O is confirmed by the strong HDO line, but HDO drifts with temperature, so the axis was set on the sharp internal-standard singlet (DSS/TSP, S/N 81) at 0.000 ppm — a +0.036 ppm shift off the HDO-based scale. All shifts below are on the DSS = 0.000 axis.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-183244/spectrum.png`
Processed document (phase/baseline/picking preserved): `.../1H-mnova-183244/processed.mnova`

**What it is.** The integrals normalize cleanly onto 14 H with a 3-substituted pyridine (4 ArH) plus an N-methylpyrrolidine (NCH₃ 3 H singlet, one NCH at 4.42, NCH₂ diastereotopic at 3.80/3.33, two further CH₂): this is nicotine, C₁₀H₁₄N₂ (verified formula, MW 162.24, exact mass 162.1157, InChIKey SNICXCGAKADSCV-JTQLQIEISA-N), N-protonated at the pyrrolidine nitrogen (NCH₃ at 2.75 and NCH at 4.42 are both ~0.6–1.1 ppm downfield of the free base). Integrals in the table are scaled to 14 H.

**How the J values were obtained (be aware).** Mnova's automatic multiplet analysis returned ranges and integrals but skipped the J fitting on 7 of 10 multiplets. I therefore measured line positions directly from the same FID (independently FT'd, 0.3 Hz LB, 256 k zero-fill, 0.15 Hz/pt) and converted spacings at 400.13 MHz. The J values are measured, not assumed; where the lines were only partially resolved I say so rather than quoting a fitted number.

## Peak table

| δ (ppm) | range (ppm) | mult | J (Hz) | integral | assignment |
|---|---|---|---|---|---|
| 8.65 | 8.69–8.60 | m (2 overlapping) | H2: d, ~2.3; H6: dd, 5.0, 1.4 | 2H | py H2 + H6 |
| 8.04 | 8.07–8.00 | ddd | 8.1, 2.0, 1.7 | 1H | py H4 |
| 7.60 | 7.65–7.56 | dd | 8.0, 5.0 | 1H | py H5 |
| 4.42 | 4.44–4.39 | dd | 10.0, 7.9 | 1H | H2′ (NCH) |
| 3.80 | 3.87–3.74 | m (ddd) | ≈11.5, 7, 6 (partly resolved) | 1H | H5′a (NCH₂) |
| 3.33 | 3.39–3.26 | ddd (q-like) | 11.5, 8.6, 8.4 | 1H | H5′b (NCH₂) |
| 2.75 | 2.77–2.72 | s | – | 3H | NCH₃ |
| 2.59 | 2.66–2.52 | m | total width ≈38 Hz (gem ≈12.8 + 2 vicinal) | 1H | H3′a |
| 2.33 | 2.45–2.23 | m | overlapped, not extractable | 3H | H3′b + H4′a,b |

Not compound: HDO 4.83 (Mnova classified as solvent; the 4.87–4.84 entry in the raw table is its shoulder, 0.09 H), DSS/TSP 0.00 (reference).

Checks: integrals sum to 14.0 H; the 3.33 fine structure (8.5 / 3.0 / 5.5 / 3.0 / 8.5 Hz spacings) is an exact ddd with J = 11.5, 8.5, 8.5, which fixes the geminal NCH₂ coupling at 11.5 Hz and makes the 3.80 partner the same ddd with smaller vicinal couplings. The 7.60 pattern (5.0 / 3.0 / 5.0) is the textbook pyridine H5 dd.

Two caveats. The acquisition is a single scan (NS = 1), so S/N in the aliphatic region is modest and the 2.59/2.33 line positions are not reliable enough to fit couplings. The 8.65 signal is two protons whose lines interleave; the 2.04 H integral is for the pair, and I did not try to split it.

```json
{"peaks": [
  {"shift": 8.649, "range": [8.60, 8.69], "mult": "m", "J": [5.0, 2.3], "integral": 2.0},
  {"shift": 8.038, "range": [8.00, 8.07], "mult": "ddd", "J": [8.1, 2.0, 1.7], "integral": 1.0},
  {"shift": 7.601, "range": [7.56, 7.65], "mult": "dd", "J": [8.0, 5.0], "integral": 1.0},
  {"shift": 4.420, "range": [4.39, 4.44], "mult": "dd", "J": [10.0, 7.9], "integral": 1.0},
  {"shift": 3.803, "range": [3.74, 3.87], "mult": "m", "J": [11.5, 7.0, 6.0], "integral": 1.0},
  {"shift": 3.326, "range": [3.26, 3.39], "mult": "ddd", "J": [11.5, 8.6, 8.4], "integral": 1.0},
  {"shift": 2.745, "range": [2.72, 2.77], "mult": "s", "J": [], "integral": 3.0},
  {"shift": 2.585, "range": [2.52, 2.66], "mult": "m", "J": [], "integral": 1.0},
  {"shift": 2.326, "range": [2.23, 2.45], "mult": "m", "J": [], "integral": 3.0}
]}
```