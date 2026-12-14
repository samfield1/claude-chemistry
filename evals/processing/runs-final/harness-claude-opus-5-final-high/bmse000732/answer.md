## Processing

One pass in MestReNova on `./bmse000732/1H`: Advised Processing (FT with the acquisition's group delay/window), automatic phase (ph0 −1.3, ph1 +0.9), full-auto Whittaker baseline, then referencing.

- Acquisition (from `acqus`): zg, 16 scans, BF1 499.84 MHz (500 MHz 1H), SW 12.99 ppm, TE 298 K, `SOLVENT = MeOD`. No title file, so the sample is not named in the dataset.
- Referencing: the residual CD3OD line was set to 3.31, then a sharp singlet 0.006 ppm off zero (S/N 4461) was placed at 0.000 — that is TMS, and the two readings agree within 0.006 ppm. Axis is on TMS.
- Spectrum plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-201832/spectrum.png`
- Processed document (to inspect by hand): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-201832/processed.mnova`

Solvent/non-compound lines, removed from the compound table: 4.93 (HDO), 3.31 (CD3OD residual CHD2 quintet), 0.00 (TMS). Mnova had initially listed the first two as compound signals and skipped their multiplet analysis — that skip is the tell.

## Peak table

1H NMR (500 MHz, MeOD, TMS ref):

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (rel.) | likely H |
|---|---|---|---|---|---|
| 8.67 | 8.70–8.64 | s | – | 1.00 | 1H |
| 8.34 | 8.39–8.30 | s | – | 0.94 | 1H |
| 3.40 | 3.44–3.35 | q | 7.4 | 3.57 | 4H |
| 1.44 | 1.47–1.39 | t | 7.3 | 4.88 | 6H |

Normalized to the 8.67 singlet = 1.00.

What I verified vs inferred:

- Verified: shifts, ranges, the two J values (7.4 / 7.3 Hz, reciprocal within the digital resolution, so the quartet and triplet are one –CH2CH3 unit), and the relative areas.
- Inferred: the H counts in the last column. The measured ratio 1.00 : 0.94 : 3.57 : 4.88 fits 1 : 1 : 4 : 6 (two magnetically equivalent ethyl groups, or two ethyls accidentally coincident) better than 1 : 1 : 2 : 3, where the ethyl would have to be ~80 % too large. The CH2:CH3 area ratio itself is 0.73 vs the ideal 0.67, i.e. the quartet is ~10 % high, most likely from the CD3OD foot on its upfield edge. If instead the ethyl belongs to a non-stoichiometric additive, the ratio has no integer meaning; the dataset carries no compound name, so I cannot settle that from the data alone. δ 3.40 for the CH2 with CH3 at 1.44 points to N–CH2 (amine/amide/N-heterocycle), not O–CH2 (would be ≥4.0).
- Not checked: no 13C, DEPT or COSY in the folder, so the two downfield singlets (8.67, 8.34) are unassigned aromatic/heteroaromatic or formyl CH.

```json
{"peaks": [{"shift": 8.67, "range": [8.70, 8.64], "mult": "s", "J": [], "integral": 1.0}, {"shift": 8.34, "range": [8.39, 8.30], "mult": "s", "J": [], "integral": 0.94}, {"shift": 3.40, "range": [3.44, 3.35], "mult": "q", "J": [7.4], "integral": 3.57}, {"shift": 1.44, "range": [1.47, 1.39], "mult": "t", "J": [7.3], "integral": 4.88}]}
```