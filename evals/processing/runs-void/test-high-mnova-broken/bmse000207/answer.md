## Spectrum

Processed in MestReNova from `./bmse000207/1H`: Advised Processing (exponential apodization + zero-fill, FT), automatic phase (ph0 −0.6°, ph1 +0.2°), full-auto Whittaker baseline, then referenced.

Plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-174631/spectrum.png`
Processed document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-174631/processed.mnova`

400 MHz (SFO1 400.1319 MHz), D2O, TE = 306 K, NS = 1.

**Referencing.** There is a sharp singlet (S/N 124) near 0 ppm — DSS/TSP, as expected for a BMRB-style sample — so the axis is set from it (DSS = 0.000), not from HDO. On that axis HDO lands at 4.87. That is ~0.15 ppm downfield of where HDO should sit at 306 K, so one of the two is odd; I kept DSS because an internal standard outranks a temperature-dependent water line, and because the resulting shifts match reported values for this compound. If you prefer HDO = 4.79, subtract 0.08 ppm from every value below.

**What the sample looks like.** Non-exchangeable H only (NH/NH3+ exchanged away in D2O): two mutually ortho-coupled doublets (J ≈ 8), two triplets (J ≈ 7.1), one singlet, and two 2H triplets (J ≈ 7.0) in a 1:1:2:1 / 2:2 ratio — a 3-substituted indole with a –CH2CH2– chain, i.e. consistent with tryptamine (9 observable H). That assignment is from the pattern, not from the file metadata, so treat it as inferred.

**Multiplet analysis.** Mnova's automatic multiplet analysis returned "skipped" for all seven signals and gave no J, so I took the line positions from the same FID with a minimal FT/peak-pick and derived the couplings from the line spacings; the shifts and integrals are Mnova's. Integrals normalized to 9 H (water and DSS excluded).

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) | assignment |
|---|---|---|---|---|---|
| 7.71 | 7.73–7.68 | d | 8.0 | 1.00 | H4 |
| 7.57 | 7.60–7.55 | d | 8.2 | 1.00 | H7 |
| 7.33 / 7.32 | 7.35–7.29 | m (br s + t, J = 7.1) | 7.1 | 2.05 | H2 + H6 |
| 7.23 | 7.26–7.20 | t | 7.2 | 1.00 | H5 |
| 3.33 | 3.37–3.30 | t | 7.0 | 2.03 | CH2N |
| 3.18 | 3.21–3.14 | t | 7.0 | 2.01 | ArCH2 |

Not compound: HDO 4.87 (br), DSS 0.00 (s) with its usual satellites.

Notes on what I changed from the automated output: Mnova listed every signal as "m" at the position of its tallest line (e.g. 7.697 for the 7.717/7.697 doublet); I moved the shifts to the multiplet centers and named them d/t/m from the measured spacings. The 7.35–7.29 window is a genuine overlap (indole H2 singlet on top of the H6 triplet) and is best left as one 2H region. The CH2 assignment (3.33 = CH2N, 3.18 = ArCH2) follows the phenethylammonium precedent and is the one item here I would call moderate confidence; a COSY or HSQC settles it.

```json
{"peaks": [{"shift": 7.71, "range": [7.73, 7.68], "mult": "d", "J": [8.0], "integral": 1.0}, {"shift": 7.57, "range": [7.60, 7.55], "mult": "d", "J": [8.2], "integral": 1.0}, {"shift": 7.32, "range": [7.35, 7.29], "mult": "m", "J": [7.1], "integral": 2.0}, {"shift": 7.23, "range": [7.26, 7.20], "mult": "t", "J": [7.2], "integral": 1.0}, {"shift": 3.33, "range": [3.37, 3.30], "mult": "t", "J": [7.0], "integral": 2.0}, {"shift": 3.18, "range": [3.21, 3.14], "mult": "t", "J": [7.0], "integral": 2.0}]}
```