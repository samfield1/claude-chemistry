## Processing

One pass in MestReNova on `./bmse001297/1H`: Advised Processing (window + FT), automatic phase (ph0 1.4°, ph1 3.1°), full-auto Whittaker baseline, then referencing. The sample contains TMS (sharp singlet, S/N 255), so the axis was set on TMS at 0.000 ppm; the residual DMSO-d6 line then falls at 2.509, i.e. the two references agree to 0.01 ppm. Solvent is confirmed as DMSO-d6 by the residual CHD2 line at 2.51 and the water at 3.38.

Spectrum (500 MHz, DMSO-d6): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-212004/spectrum.png`
Processed document: `.../processed.mnova`

## Peak table

Integrals are relative (no structure given), normalised so that the one-proton lines come out at 1.0.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral |
|---|---|---|---|---|
| 12.03 | 12.05–12.01 | s (br, exch.) | – | 1.0 |
| 11.95 | 12.01–11.93 | s (br, exch.) | – | 1.0 |
| 11.38 | 11.44–11.33 | s (br, exch.) | – | 1.1 |
| 7.40 | 7.47–7.37 | d | 1.6 | 1.0 |
| 7.09 | 7.16–7.07 | dd | 1.6, 0.9 | 1.1 |
| 7.05 | 7.07–7.02 | d | 2.4 | 1.0 |
| 6.55 | 6.62–6.52 | d | 2.4 | 1.1 |
| 2.38 | 2.44–2.31 | s | – | 3.9 |

Not compound signals, removed from the list above: δ 3.38 (br, H2O in DMSO-d6, int 8.3) and δ 2.51 (quintet, residual DMSO-d6, J ≈ 1.8 Hz); δ 0.00 is TMS.

What I checked versus what I read off:
- Verified: solvent identity and referencing (TMS and DMSO-d6 consistent), phase and baseline from the automated pipeline, the multiplet J values from Mnova's analysis.
- My corrections to the automated table: δ 7.40 and 7.09 are a mutually coupled pair (J = 1.6 Hz), so 7.09 is a genuine dd, not an "m"; δ 7.05/6.55 are a second coupled pair (J = 2.4 Hz); the two signals Mnova flagged as skipped are water and residual DMSO.
- Flagged: the δ 2.38 singlet integrates to 3.9 H on this normalisation. If it is a single methyl (3 H), there is an overlapping signal under it over the broad 2.44–2.31 window; the three exchangeable singlets at 11.4–12.0 and the two independent small-J aromatic pairs also suggest this sample is not a single clean species. I did not attempt a structure assignment, since you asked only for processing.

```json
{"peaks": [{"shift": 12.03, "range": [12.05, 12.01], "mult": "s", "J": [], "integral": 1.0}, {"shift": 11.95, "range": [12.01, 11.93], "mult": "s", "J": [], "integral": 1.0}, {"shift": 11.38, "range": [11.44, 11.33], "mult": "s", "J": [], "integral": 1.1}, {"shift": 7.40, "range": [7.47, 7.37], "mult": "d", "J": [1.6], "integral": 1.0}, {"shift": 7.09, "range": [7.16, 7.07], "mult": "dd", "J": [1.6, 0.9], "integral": 1.1}, {"shift": 7.05, "range": [7.07, 7.02], "mult": "d", "J": [2.4], "integral": 1.0}, {"shift": 6.55, "range": [6.62, 6.52], "mult": "d", "J": [2.4], "integral": 1.1}, {"shift": 2.38, "range": [2.44, 2.31], "mult": "s", "J": [], "integral": 3.9}]}
```