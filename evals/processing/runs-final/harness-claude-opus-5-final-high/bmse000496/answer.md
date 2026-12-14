## Processing

One pass through MestReNova: Advised Processing (exponential apodisation, FT), automatic phase (ph0 −3.7, ph1 +0.2), full‑auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-192855/spectrum.png`
Mnova document (re-openable): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-192855/processed.mnova`

**One header correction.** `acqus` says D2O, but the spectrum is CDCl3: the 7.26 singlet carries ¹³C satellites at ±104.5 Hz (¹J = 209 Hz), which is CHCl3, not an HDO line. I reprocessed with `solvent='CDCl3'`. Both references agree to 0.005 ppm (CHCl3 7.260 and the TMS singlet at 0.000, S/N ≈ 990), so the axis is solid. 400 MHz.

## Peak table

Integrals are normalised to one aromatic CH = 1.00 (no structure given, so nothing is rounded to integers).

| δ (ppm) | range (ppm) | mult | J (Hz) | integral |
|---|---|---|---|---|
| 7.76 | 7.80–7.72 | dt | 7.6, 1.0 | 1.00 |
| 7.59 | 7.63–7.54 | td | 7.4, 1.2 | 1.03 |
| 7.48 | 7.52–7.44 | dt (≈ dd) | 7.7, 1.0 | 1.00 |
| 7.37 | 7.42–7.32 | td, apparent t | 7.4, 1.1 | 1.03 |
| 3.15 | 3.19–3.10 | t | 6.0 | 2.43 |
| 2.69 | 2.73–2.65 | m (apparent t, J ≈ 6) | – | 2.38 |

Not from the compound, excluded above and from the JSON: 7.26 (CHCl3), 1.67 (≈0.2 H, H2O/volatile impurity), 1.25 (≈0.04 H, grease/aliphatic), 0.00 (TMS).

## What I checked, and two things to be aware of

- Mnova labelled 7.37 and the two aliphatic envelopes "m". I re-labelled 7.37 as an apparent triplet (two ortho couplings ≈ 7.4 Hz plus unresolved meta ≈ 1 Hz) — the 1:1:1:1 set of dt/td/dt/td with 7.4–7.7 Hz ortho couplings is the standard *ortho*-disubstituted-benzene pattern. 3.15 resolves into a clean triplet, J = 6.0 Hz; 2.69 stays "m" because its fine structure is not reliably resolved at this acquisition time (AQ ≈ 0.5 s, so truncation wiggles are ~2 Hz apart and mimic lines). Its total width is consistent with the same ~6 Hz coupling partner.
- **The aliphatic integrals are not 2.0.** I integrated the regions independently (my own FT/baseline, separate from Mnova's GSD fit) and got the same answer: each CH2 envelope is 2.35–2.43 per aromatic H, i.e. the aromatic : aliphatic ratio is 4 : 4.8, not 4 : 4. If this is an *o*-disubstituted arene carrying one –CH2CH2– unit, roughly 0.4 H of co-resonating material sits under each of 3.15 and 2.69 (a non-aromatic analogue or residual starting material would do it). Worth a second look before you quote 2H/2H in an SI.
- I did not identify the compound; give me the structure and I'll scale the integrals to the H count and assign.

```json
{"peaks": [{"shift": 7.76, "range": [7.72, 7.80], "mult": "dt", "J": [7.6, 1.0], "integral": 1.00}, {"shift": 7.59, "range": [7.54, 7.63], "mult": "td", "J": [7.4, 1.2], "integral": 1.03}, {"shift": 7.48, "range": [7.44, 7.52], "mult": "dt", "J": [7.7, 1.0], "integral": 1.00}, {"shift": 7.37, "range": [7.32, 7.42], "mult": "td", "J": [7.4, 1.1], "integral": 1.03}, {"shift": 3.15, "range": [3.10, 3.19], "mult": "t", "J": [6.0], "integral": 2.43}, {"shift": 2.69, "range": [2.65, 2.73], "mult": "m", "J": [], "integral": 2.38}]}
```