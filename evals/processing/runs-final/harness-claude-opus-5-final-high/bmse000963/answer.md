**Spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-210159/spectrum.png`
(processed document: `.../processed.mnova`)

Processing done in MestReNova: Advised Processing (apodisation, zero-fill, FT), automatic phase (ph0 1.4°, ph1 1.8°), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis. 500 MHz, CDCl₃.

**Referencing — checked, left alone.** The 7.26 line was confirmed as residual CHCl₃ by its ¹³C satellites (±104.5 Hz, ¹J = 209 Hz), so the solvent reference is solid. There is a very intense sharp singlet at −0.010 ppm (S/N 14900): read as TMS it would imply only a −0.01 ppm error, which is inside the linewidth, so no re-referencing was applied.

**Peak table** (no structure was supplied, so integrals are relative; the second column normalises the 4.66 signal to 1.00)

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (rel.) | norm. |
|---|---|---|---|---|---|
| 4.66 | 4.70–4.63 | qq (narrow, allylic/long-range) | 2.0, 1.4 | 0.70 | 1.00 |
| 3.05 | 3.08–3.03 | m | – | 0.65 | 0.93 |
| 2.99 | 3.03–2.97 | d | 5.4 | 0.84 | 1.20 |
| 2.07 | 2.18–1.98 | m | – | 3.70 | 5.3 |
| 1.85 | 1.94–1.78 | m | – | 2.68 | 3.8 |
| 1.68 | 1.76–1.60 | m | – | 8.36 | 11.9 |
| 1.53 | 1.58–1.48 | m | – | 0.91 | 1.3 |
| 1.37 | 1.44–1.28 | m | – | 7.80 | 11.1 |
| 1.20 | 1.27–1.11 | m | – | 1.05 | 1.5 |

Notes on what I changed or flag from the automated output:

- The 4.66 signal is a genuinely narrow multiplet (only 1.4–2.0 Hz couplings); Mnova's "qq" is the right shape — an olefinic/vinylidene-type proton with only long-range allylic coupling, not a resolved first-order quartet of quartets.
- 2.99 is cleanly first-order (d, 5.4 Hz); 3.05 overlaps its upfield edge, so the 3.05/2.99 integral split is soft. Treat 3.08–2.97 as one two-proton region if you need a reliable number.
- Everything from 2.18 to 1.11 is one overlapping aliphatic envelope. The region boundaries Mnova chose are arbitrary cuts through it, so the individual integrals there (5.3 / 3.8 / 11.9 / 1.3 / 11.1 / 1.5) are not independent measurements. The 1.76–1.60 and 1.44–1.28 blocks are large enough that they probably each hide a methyl singlet plus ring CH₂.
- δ 1.53 (0.91) sits where residual H₂O appears in CDCl₃ (1.56). I kept it in the compound list because it is resolved as a multiplet, but do not count it as compound H until you check it against a dry sample.
- TMS/grease at −0.010 and CHCl₃ at 7.260 are excluded from the table.
- No aromatic, no exchangeable-looking broad signals, and nothing below 1.11 ppm other than the reference singlet.

I did not identify the compound — give me the SMILES and I'll rescale the integrals to the H count and assign.

```json
{"peaks": [{"shift": 4.66, "range": [4.70, 4.63], "mult": "qq", "J": [2.0, 1.4], "integral": 1.0}, {"shift": 3.05, "range": [3.08, 3.03], "mult": "m", "J": [], "integral": 0.93}, {"shift": 2.99, "range": [3.03, 2.97], "mult": "d", "J": [5.4], "integral": 1.2}, {"shift": 2.07, "range": [2.18, 1.98], "mult": "m", "J": [], "integral": 5.3}, {"shift": 1.85, "range": [1.94, 1.78], "mult": "m", "J": [], "integral": 3.8}, {"shift": 1.68, "range": [1.76, 1.60], "mult": "m", "J": [], "integral": 11.9}, {"shift": 1.53, "range": [1.58, 1.48], "mult": "m", "J": [], "integral": 1.3}, {"shift": 1.37, "range": [1.44, 1.28], "mult": "m", "J": [], "integral": 11.1}, {"shift": 1.20, "range": [1.27, 1.11], "mult": "m", "J": [], "integral": 1.5}]}
```