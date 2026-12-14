## Processing

One pass in MestReNova on `./bmse000314/1H`: Advised Processing (window + FT + auto zero-fill), automatic phase (ph0 0.6, ph1 0.1), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis. 500 MHz, D2O.

Referencing: Mnova first set the solvent line (HDO) to 4.79, which left the sharp singlet at +0.061 ppm (S/N 460). In D2O the internal standard (TMS/DSS-type singlet) outranks HDO, which drifts with temperature, so I re-referenced that line to 0.000; the whole axis and table moved −0.061 ppm. The residual HDO then sits at 4.73, which is normal for this library.

Plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-190939/spectrum.png`
Processed document: `.../1H-mnova-190939/processed.mnova` (it carries Mnova's HDO reference, not the −0.061 correction).

## Peak table

Integrals normalised to the 3H doublet at 1.10 (Mnova raw values 3.12 → 3H, factor 0.96; the raw sum corresponds to 15 H).

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 3.89 | 3.94–3.85 | dq | 8.0, 6.5 | 1 (0.80) |
| 3.78 | 3.82–3.74 | dt | 8.0, 5.8 | 1 (0.88) |
| 2.17 | 2.20–2.13 | t | 7.4 | 2 (1.94) |
| 1.52 | 1.61–1.43 | m | – | 4 (4.07) |
| 1.33 | 1.43–1.22 | m | – | 4 (4.11) |
| 1.10 | 1.13–1.03 | d | 6.5 | 3 (3.00) |

Changes I made to the automated output: relabelled the 3.78 multiplet from Mnova's "td (5.8, 8.0)" to dt (J = 8.0, 5.8) — one 8 Hz doublet coupling plus a 5.8 Hz triplet to a CH2; dropped the HDO residual (4.73) and the standard singlet (0.000) from the compound list; rounded integrals to whole protons.

What the data says about the sample (inferred, not verified against a structure): the 8.0 Hz coupling is shared by the two oxymethine signals, so they are adjacent — CH3–CH(OH)–CH(OH)–CH2– accounts for the 1.10 d, the 3.89 dq and the 3.78 dt. The 2.17 t is an α-CH2 of a carboxylate (deprotonated, hence 2.17 rather than 2.35), and the 8 H in the 1.2–1.6 envelope are four interior CH2 groups. No OH/CO2H protons appear; they are exchanged in D2O. That is 15 CH protons total, consistent with a 7,8-dihydroxynonanoate-type chain, but I did not confirm the identity of bmse000314 and the 1.2–1.6 region is overlapped, so treat the backbone length as approximate.

```json
{"peaks": [{"shift": 3.89, "range": [3.94, 3.85], "mult": "dq", "J": [8.0, 6.5], "integral": 1.0}, {"shift": 3.78, "range": [3.82, 3.74], "mult": "dt", "J": [8.0, 5.8], "integral": 1.0}, {"shift": 2.17, "range": [2.20, 2.13], "mult": "t", "J": [7.4], "integral": 2.0}, {"shift": 1.52, "range": [1.61, 1.43], "mult": "m", "J": [], "integral": 4.0}, {"shift": 1.33, "range": [1.43, 1.22], "mult": "m", "J": [], "integral": 4.0}, {"shift": 1.10, "range": [1.13, 1.03], "mult": "d", "J": [6.5], "integral": 3.0}]}
```