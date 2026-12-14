**Processing** (MestReNova): Advised Processing → auto phase (ph0 1.2, ph1 1.9) → full-auto Whittaker baseline → referenced on DMSO-d6 (2.507 → 2.500 ppm). 500 MHz, DMSO-d6.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-174838/spectrum.png`
Processed document: `.../processed.mnova`

Referencing note: there is a sharp singlet at −0.017 ppm. Against the DMSO-d6 solvent reference it is 17 ppb from TMS (0.00) and 43 ppb from silicone grease (−0.06). The solvent line is the better anchor, so I left the axis on DMSO and did not shift it; the residual 17 ppb is within normal.

**Peak table.** No structure was supplied, so integrals are relative; I normalised the 5.11 ppm one-proton-looking CH to 1.00. Mnova's automatic multiplet analysis bailed out on every signal (the auto integration windows it chose are only 0.02–0.08 ppm wide), so the multiplicities and J values below are read off the picked peak positions and the integrals for the broad signals (11.03, 1.70, 1.61) are underestimated. Treat them as approximate.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (rel.) |
|---|---|---|---|---|
| 11.03 | 11.05–11.01 | br s (NH, exchangeable) | – | ~0.4 |
| 7.97 | 7.98–7.94 | m (AA′ of para-pattern) | – | ~2.0 |
| 7.82 | 7.83–7.75 | m (BB′) | – | ~2.4 |
| 5.11 | 5.13–5.09 | m (CH) | – | 1.00 |
| 3.15 | 3.16–3.13 | m (CH2) | – | ~2.6 |
| 2.50 | 2.51–2.49 | quint (DMSO-d6 residual, not compound) | 1.9 | – |
| 1.70 | 1.72–1.69 | m (CH2) | – | ~3.4 |
| 1.61 | 1.63–1.60 | m (CH2) | – | ~3.7 |
| −0.02 | – | s (TMS/grease, not compound) | – | – |

What I verified: the processing and referencing, the peak list, and the solvent/TMS check. What I did not verify: multiplicities and J values — the automated multiplet analysis produced none, and I have no structure to constrain them. If you tell me the compound (or give me the SMILES) I will re-integrate with proper manual windows scaled to the H count and extract J from the resolved lines.

```json
{"peaks": [{"shift": 11.03, "range": [11.05, 11.01], "mult": "br s", "J": [], "integral": 0.4}, {"shift": 7.965, "range": [7.98, 7.94], "mult": "m", "J": [], "integral": 2.0}, {"shift": 7.817, "range": [7.83, 7.75], "mult": "m", "J": [], "integral": 2.4}, {"shift": 5.107, "range": [5.13, 5.09], "mult": "m", "J": [], "integral": 1.0}, {"shift": 3.151, "range": [3.16, 3.13], "mult": "m", "J": [], "integral": 2.6}, {"shift": 1.705, "range": [1.72, 1.69], "mult": "m", "J": [], "integral": 3.4}, {"shift": 1.614, "range": [1.63, 1.60], "mult": "m", "J": [], "integral": 3.7}]}
```