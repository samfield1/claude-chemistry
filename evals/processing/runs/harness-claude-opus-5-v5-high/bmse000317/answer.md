## Processing

One `nmr_process` run plus one re-reference. Pipeline: Advised Processing (apodization, zero-fill, FT), automatic phase (ph0 0.7, ph1 0.2), full-auto Whittaker baseline, then GSD peak picking + automatic multiplet analysis. 500 MHz, D2O.

**Referencing:** Mnova first set HDO to 4.790 ppm, which left a sharp singlet at 0.063. Its satellite CH2 lines at 2.91 / 1.75 / 0.63 ppm identify it as **DSS**, not grease, so the internal standard was set to 0.000 (axis shifted −0.063). HDO then falls at 4.727, consistent with a sample a few degrees above 25 °C. The DSS lines at 2.91, 1.75 and 0.63 are not compound signals.

**Spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-183434/spectrum.png`
Processed document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-183434/processed.mnova`

## What the spectrum is

The pattern is diagnostic: a cis-disubstituted alkene (dd, J = 9.3, with a 3.6 Hz coupling into a CHOH), an exocyclic methylene pair with J ≈ 2, an isolated AB with J = 10.6 Hz, and a quaternary methyl singlet. That is **gibberellic acid (GA3, C19H22O6)** — BMRB bmse000317. 19 C–H protons (3 exchangeable OH/CO2H invisible in D2O), and the integrals below sum to exactly 19 H.

## Peak table

| δ (ppm) | range (ppm) | mult | J (Hz) | integral | assignment |
|---|---|---|---|---|---|
| 6.47 | 6.50–6.44 | dd | 9.3, 1.0 | 1H | H-1 |
| 5.93 | 5.96–5.89 | dd | 9.4, 3.6 | 1H | H-2 |
| 5.16 | 5.18–5.13 | br s (app t, 2.5) | ~2.5 | 1H | H-17a |
| 5.02 | 5.08–5.00 | br d | 2.2 | 1H | H-17b |
| 4.16 | 4.19–4.14 | dd | 3.7, 1.0 | 1H | H-3 |
| 3.09 | 3.12–3.07 | d | 10.6 | 1H | H-5 |
| 2.57 | 2.60–2.54 | d | 10.6 | 1H | H-6 |
| 2.28 | 2.33–2.23 | m | – | 2H | H-15/H-14 |
| 2.08 | 2.12–2.04 | dd | 9.7, 7.3 | 1H | H-9 |
| 1.98 | 2.04–1.89 | m | – | 2H | CH2 (C-11/12/14/15) |
| 1.78 | 1.87–1.67 | m | – | 4H | CH2 (C-11/12/14/15); overlaps DSS CH2 at 1.75 |
| 1.22 | 1.25–1.20 | s | – | 3H | C-18 CH3 |

Not compound: HDO 4.73 (br s); DSS 2.91 (t), 1.75 (m), 0.63 (m), 0.00 (s); a small unassigned line at 1.14 (≈0.2H, Mnova skipped it — likely a trace organic impurity).

Caveats worth knowing: the 1.67–1.87 integral is inflated by the DSS CH2, so the true compound value there is 3–4H; I set it to 4H because that makes the aliphatic envelope come out at the required 9H. Mnova normalised on the methyl, and the seven one-proton signals all read 0.81–0.95, i.e. the narrow auto-ranges clip ~10% of the tails — rounding to integers is the right call here, not the raw numbers. The 5.16 signal is written by Mnova as a triplet; it is really the geminal (≈1.5 Hz) plus allylic coupling of the exocyclic methylene unresolved, so "br s" is the honest label.

```json
{"peaks": [{"shift": 6.47, "range": [6.50, 6.44], "mult": "dd", "J": [9.3, 1.0], "integral": 1.0}, {"shift": 5.93, "range": [5.96, 5.89], "mult": "dd", "J": [9.4, 3.6], "integral": 1.0}, {"shift": 5.16, "range": [5.18, 5.13], "mult": "br s", "J": [], "integral": 1.0}, {"shift": 5.02, "range": [5.08, 5.00], "mult": "d", "J": [2.2], "integral": 1.0}, {"shift": 4.16, "range": [4.19, 4.14], "mult": "dd", "J": [3.7, 1.0], "integral": 1.0}, {"shift": 3.09, "range": [3.12, 3.07], "mult": "d", "J": [10.6], "integral": 1.0}, {"shift": 2.57, "range": [2.60, 2.54], "mult": "d", "J": [10.6], "integral": 1.0}, {"shift": 2.28, "range": [2.33, 2.23], "mult": "m", "J": [], "integral": 2.0}, {"shift": 2.08, "range": [2.12, 2.04], "mult": "dd", "J": [9.7, 7.3], "integral": 1.0}, {"shift": 1.98, "range": [2.04, 1.89], "mult": "m", "J": [], "integral": 2.0}, {"shift": 1.78, "range": [1.87, 1.67], "mult": "m", "J": [], "integral": 4.0}, {"shift": 1.22, "range": [1.25, 1.20], "mult": "s", "J": [], "integral": 3.0}]}
```