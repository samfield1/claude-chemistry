## Processing

One pass of Advised Processing in MestReNova: FT with the acquisition's apodization, automatic phase (ph0 1.4°, ph1 3.1°), full-auto Whittaker baseline, then referencing.

Reference checks, both independent and both agreeing:
- Residual CHCl₃ singlet identified by its ¹³C satellites (±104.5 Hz, ¹J = 209 Hz) → set to 7.260 ppm (raw 7.306, a −0.046 ppm shift).
- TMS singlet sits at 0.000 ppm on that axis (S/N 18500).

So the axis is trustworthy; no corrective re-processing needed. 500 MHz, CDCl₃.

**Spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-211836/spectrum.png`
**Processed document:** `.../1H-mnova-211836/processed.mnova`

## Peak table

Integrals were relative; they sum self-consistently to 27 H (factor 1.045), which is what sets the whole-H column below. CHCl₃ (7.26) and TMS (0.00) are excluded from the compound list.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 7.17 | 7.21–7.14 | d | 8.1 | 1 |
| 7.00 | 7.05–6.97 | dd | 8.1, 2.0 | 1 |
| 6.89 | 6.91–6.87 | d | 2.0 | 1 |
| 2.88 | 3.00–2.76 | m | – | 3 |
| 2.31 | 2.35–2.28 | m | – | 1 |
| 2.25 | 2.28–2.21 | br d (dd) | 12.5, 2.1 | 1 |
| 1.79 | 1.92–1.63 | m | – | 5 |
| 1.53 | 1.63–1.44 | m | – | 2 |
| 1.28 | 1.33–1.27 | s | – | 3 |
| 1.24 | 1.27–1.18 | m | – | 9 |

Notes on where I changed Mnova's labels or would not trust them:

- **2.88 (3H)** is an overlap, not one multiplet: a 2H benzylic AB plus a 1H isopropyl-type septet (J ≈ 6.9) on top of it. Mnova's "m" is correct as written but it is two environments.
- **2.25** is printed by Mnova as dd (12.5, 2.1); the 2.1 Hz is a small W-type/equatorial coupling, so a chemist would write it "br d, J = 12.5".
- **1.24 (9H)** is also composite — a 6H doublet (J ≈ 6.9) sitting under a 3H methyl singlet. It is not resolvable into clean lines in this dataset, so I left it as one 9H region rather than invent two multiplets. If you want those split, a resolution-enhanced (Gaussian) reprocess of 1.30–1.15 would do it.
- **1.79 (5H)** and **1.53 (2H)** are ring-methylene envelopes; no J is extractable.
- No exchangeable proton (COOH/OH) is observed — consistent with the 27 H total rather than 28.

The aromatic pattern (d 8.1 / dd 8.1, 2.0 / d 2.0), the isopropyl septet + 6H doublet, two methyl singlets and five methylenes are the fingerprint of a 1,2,4-trisubstituted aryl-abietane, i.e. dehydroabietic acid. That is an inference from this spectrum, not something I verified against a reference spectrum or the BMRB entry metadata.

```json
{"peaks": [
  {"shift": 7.17, "range": [7.14, 7.21], "mult": "d",  "J": [8.1],      "integral": 1.0},
  {"shift": 7.00, "range": [6.97, 7.05], "mult": "dd", "J": [8.1, 2.0], "integral": 1.0},
  {"shift": 6.89, "range": [6.87, 6.91], "mult": "d",  "J": [2.0],      "integral": 1.0},
  {"shift": 2.88, "range": [2.76, 3.00], "mult": "m",  "J": [],         "integral": 3.0},
  {"shift": 2.31, "range": [2.28, 2.35], "mult": "m",  "J": [],         "integral": 1.0},
  {"shift": 2.25, "range": [2.21, 2.28], "mult": "dd", "J": [12.5, 2.1],"integral": 1.0},
  {"shift": 1.79, "range": [1.63, 1.92], "mult": "m",  "J": [],         "integral": 5.0},
  {"shift": 1.53, "range": [1.44, 1.63], "mult": "m",  "J": [],         "integral": 2.0},
  {"shift": 1.28, "range": [1.27, 1.33], "mult": "s",  "J": [],         "integral": 3.0},
  {"shift": 1.24, "range": [1.18, 1.27], "mult": "m",  "J": [],         "integral": 9.0}
]}
```