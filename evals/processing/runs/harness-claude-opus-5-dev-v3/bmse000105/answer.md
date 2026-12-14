## Processing

One pass in MestReNova on `./bmse000105/1H`: Advised Processing (FT, window, zero-fill), automatic phase (ph0 −0.7°, ph1 +0.3°), full-auto Whittaker baseline, then referencing.

Referencing note, because it matters here: the header solvent D2O is confirmed by the strong HDO line, but HDO drifts with temperature, so it is not a usable lock. There is a sharp singlet at −0.045 ppm (S/N 81) — DSS/TSP, which is what the BMRB-style D2O samples contain — so the axis was set from that line to 0.000 ppm (+0.045 ppm applied to all shifts and tables). HDO then falls at 4.83 ppm, which is consistent (4.79 ± 0.05 depending on temperature).

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-162551/spectrum.png`
Processed document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-162551/processed.mnova` (note: that file carries Mnova's solvent reference, i.e. 0.045 ppm off from the table below)

The spectrum is sparse: three compound signals only — one narrow multiplet at 8.66 and two aliphatic signals near 2.7 and 2.3. Nothing between 3 and 4.8 ppm, and nothing upfield of 2.2 except the DSS standard.

## Peak table

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (rel.) |
|---|---|---|---|---|
| 8.66 | 8.70–8.61 | m (narrow, unresolved) | n.d. | 2.0 |
| 2.75 | 2.78–2.73 | s | – | 2.9 |
| 2.33 | 2.46–2.23 | m | n.d. | 3.0 |
| 0.00 | – | s | – | – | DSS/TSP internal standard, not from the compound |
| 4.83 | – | s (br) | – | – | HDO, solvent |

Touch-ups and caveats on the automated output:

- **Integrals are relative.** No structure was supplied, so they cannot be scaled to an H count. Raw Mnova areas were 3.35 : 4.93 : 4.98 = 1.00 : 1.47 : 1.49; I normalised to the nearest self-consistent whole-H ratio, **2 : 3 : 3**. (1 : 1.5 : 1.5 is not a possible proton count, which is why 2:3:3 is the sensible reading.) Give me the SMILES and I will rescale against the real H count.
- **No J values are reportable.** The 8.66 signal spans only ~36 Hz and is not resolved into a first-order pattern. The 2.33 signal spans ~92 Hz at 400 MHz, which is far too wide for a simple triplet or quartet — it is either an AB pair of dd's (a diastereotopic CH2 next to a CH) or two overlapping signals. Mnova's "m" label is correct for both; I have not invented couplings for them. Resolving this needs a re-pick at higher digital resolution or a 2D, not more automated multiplet analysis.
- The 2.75 ppm line is a genuine singlet, well separated from the 2.46–2.23 envelope.
- I did **not** identify the compound, and I am not going to assign one from memory on three signals. The pattern (one downfield 1-proton-class signal near 8.66, no CH between 3 and 4.5 ppm) is unusual for a single metabolite and may indicate a formate-type impurity alongside the main component.

```json
{"peaks": [{"shift": 8.66, "range": [8.70, 8.61], "mult": "m", "J": [], "integral": 2.0}, {"shift": 2.75, "range": [2.78, 2.73], "mult": "s", "J": [], "integral": 2.9}, {"shift": 2.33, "range": [2.46, 2.23], "mult": "m", "J": [], "integral": 3.0}]}
```