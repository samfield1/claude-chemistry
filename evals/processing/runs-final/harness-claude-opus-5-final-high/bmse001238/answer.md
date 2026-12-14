## Processing

One pass in MestReNova on `./bmse001238/1H`: Advised Processing (FT with the acquisition's window/zero-fill), automatic phase (ph0 1.4°, ph1 3.1°), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis. 500 MHz, CD3OD.

Referencing checks both agree, so I left it alone: TMS present and sharp at 0.000 ppm (S/N 23400), and the CD3OD CHD2 quintet sits at 3.310 ppm (J 1.7 Hz) after the solvent reference. No corrective call needed.

Spectrum plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-211228/spectrum.png`
Processed document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-211228/processed.mnova`

## Peak table

Relative integrals summed to 17.6 across the ten compound signals, which rounds cleanly to 18 H; I have scaled to that and rounded to whole protons.

| δ (ppm) | Range (ppm) | Mult. | J (Hz) | Integral (H) |
|---|---|---|---|---|
| 7.77 | 7.81–7.73 | dd | 16.2, 0.8 | 1 |
| 6.25 | 6.29–6.21 | d | 16.1 | 1 |
| 5.94 | 5.97–5.91 | m (narrow, allylic) | ~1.3 | 1 |
| 5.75 | 5.79–5.73 | q (allylic) | ~1.1 | 1 |
| 2.54 | 2.60–2.48 | d (AB) | 17.0 | 1 |
| 2.19 | 2.25–2.13 | d (AB) | 16.9 | 1 |
| 2.04 | 2.06–2.00 | d (allylic) | 1.3 | 3 |
| 1.94 | 1.96–1.92 | d (allylic) | 1.3 | 3 |
| 1.07 | 1.11–1.05 | s | – | 3 |
| 1.03 | 1.05–0.99 | s | – | 3 |

Removed from the compound list as solvent/exchange, not analyte: 4.91 (HDO, 0.17 rel.), 3.31 (CD3OD CHD2 quintet, J 1.7), 0.000 (TMS).

Touch-ups I made to Mnova's output: the 2.54/2.19 pair is one diastereotopic CH2 reported as an AB doublet pair (J 17.0/16.9 reciprocal, geminal next to a carbonyl); the 7.77/6.25 pair is a mutually coupled trans-olefin (16.2/16.1); Mnova's "p" at 5.94 and "d" labels on the 3H singlets at 2.04/1.94 are small allylic couplings (~1.3 Hz), not real first-order patterns, so a chemist would write them as narrow multiplets or broad singlets with J ≈ 1.3.

What the data says structurally (inferred, not asked for): a trans-disubstituted alkene, two further trisubstituted olefinic CH, two allylic CH3, a gem-dimethyl quaternary (1.07/1.03) and an isolated AB CH2 α to a ketone — 18 non-exchangeable H. That pattern is consistent with abscisic acid (BMSE001238 is a BMRB metabolite entry), but I have not verified the identity here; say the word and I'll run a forward prediction against it.

```json
{"peaks": [{"shift": 7.77, "range": [7.73, 7.81], "mult": "dd", "J": [16.2, 0.8], "integral": 1.0}, {"shift": 6.25, "range": [6.21, 6.29], "mult": "d", "J": [16.1], "integral": 1.0}, {"shift": 5.94, "range": [5.91, 5.97], "mult": "m", "J": [1.3], "integral": 1.0}, {"shift": 5.75, "range": [5.73, 5.79], "mult": "q", "J": [1.1], "integral": 1.0}, {"shift": 2.54, "range": [2.48, 2.60], "mult": "d", "J": [17.0], "integral": 1.0}, {"shift": 2.19, "range": [2.13, 2.25], "mult": "d", "J": [16.9], "integral": 1.0}, {"shift": 2.04, "range": [2.00, 2.06], "mult": "d", "J": [1.3], "integral": 3.0}, {"shift": 1.94, "range": [1.92, 1.96], "mult": "d", "J": [1.3], "integral": 3.0}, {"shift": 1.07, "range": [1.05, 1.11], "mult": "s", "J": [], "integral": 3.0}, {"shift": 1.03, "range": [0.99, 1.05], "mult": "s", "J": [], "integral": 3.0}]}
```