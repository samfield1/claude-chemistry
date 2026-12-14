## Processing

Done in MestReNova: Advised Processing (window + FT), automatic phase (ph0 +0.7°, ph1 0.0°), full-auto Whittaker baseline, then referencing.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-174703/spectrum.png`
Processed document: `.../1H-mnova-174703/processed.mnova`

Two things I had to correct, and you should know about both:

- **The acqus solvent is wrong.** The header says D2O. The spectrum has a singlet at 7.287 ppm carrying ¹³C satellites at ±104.5 Hz (¹J = 209 Hz) — that is residual CHCl₃, not HDO. Reprocessed as CDCl₃.
- **Referencing.** There is an intense sharp singlet (S/N ≈ 1.1 × 10³) near 0 ppm, i.e. added TMS. I set TMS to 0.000 exactly; that puts residual CHCl₃ at 7.287 (slightly high of the nominal 7.26, normal for a dilute sample). The two conventions disagree by 0.027 ppm. I chose TMS because it is the primary standard here and because it puts the three methyl singlets at 2.13 / 1.19 / 0.67, matching the reported values for this compound; the CHCl₃ = 7.26 convention would put them 0.027 ppm low across the board.

**What the compound is (inferred, not proven by this experiment alone):** the pattern — one vinylic H at 5.73, three methyl singlets at 2.13, 1.19, 0.67, an apparent triplet at 2.54, and ~20 H of CH/CH₂ envelope — is progesterone (pregn-4-ene-3,20-dione), C₂₁H₃₀O₂, MW 314.47, exact mass 314.2246, InChIKey RJKFOVLPORLFTN-SQDPYLFBSA-N. Structure shown above. Integrals below are scaled to 30 H on that basis; if you only want relative integrals, divide by 30.

## Peak table

500 MHz, CDCl₃, TMS = 0.00

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) | assignment |
|---|---|---|---|---|---|
| 5.73 | 5.76–5.71 | br s | – (fine allylic coupling, unresolved) | 1 | H-4 |
| 2.54 | 2.58–2.50 | t (app) | not extractable, overlapped | 1 | H-17α |
| 2.47–2.26 | 2.47–2.26 | m | – | 4 | H-2, H-6 |
| 2.13 | 2.16–2.09 | s | – | 3 | 21-CH₃ (COCH₃) |
| 2.22–2.02 | 2.22–2.02 (excl. the 2.13 s) | m | – | 3 | H-1, H-16 |
| 1.86 | 1.89–1.84 | m | – | 1 | ring CH₂ |
| 1.76–1.41 | 1.76–1.41 | m | – | 7 | ring CH/CH₂ |
| 1.27 | 1.31–1.23 | m | – | 1 | ring CH₂ |
| 1.19 | 1.21–1.16 | s | – | 3 | 19-CH₃ |
| 1.21–1.14 | 1.21–1.14 (excl. the 1.19 s) | m | – | 1 | ring CH |
| 1.11–0.96 | 1.11–0.96 | m | – | 2 | H-9, H-14 |
| 0.67 | 0.68–0.65 | s | – | 3 | 18-CH₃ |

Notes on what I changed from the automated output:

- **No J values are reported because none are measurable here.** Mnova's automatic multiplet analysis declined every signal: apart from the three methyl singlets and the narrow H-4 line, every CH/CH₂ proton sits in a crowded second-order envelope. I did not substitute literature couplings. If you need J for H-17 or H-4, run a resolution-enhanced (Gaussian) transform or a 1D selective experiment.
- Mnova's automatic region for H-4 was only 0.01 ppm wide and clipped the peak (read 0.67 H). I widened it to 5.76–5.71 and set it to 1 H; the other integrals are correspondingly reduced by ~1%.
- The 2.13 and 1.19 methyl singlets sit on top of ring-proton multiplets, so I split those windows into "singlet" and "remaining m" rows rather than reporting one lump. Integrals sum to 30 H.
- The TMS singlet (0.00) and residual CHCl₃ (7.287) are excluded from the compound list.

```json
{"peaks": [{"shift": 5.73, "range": [5.76, 5.71], "mult": "br s", "J": [], "integral": 1.0}, {"shift": 2.54, "range": [2.58, 2.50], "mult": "t", "J": [], "integral": 1.0}, {"shift": 2.37, "range": [2.47, 2.26], "mult": "m", "J": [], "integral": 4.0}, {"shift": 2.13, "range": [2.16, 2.09], "mult": "s", "J": [], "integral": 3.0}, {"shift": 2.10, "range": [2.22, 2.02], "mult": "m", "J": [], "integral": 3.0}, {"shift": 1.86, "range": [1.89, 1.84], "mult": "m", "J": [], "integral": 1.0}, {"shift": 1.57, "range": [1.76, 1.41], "mult": "m", "J": [], "integral": 7.0}, {"shift": 1.27, "range": [1.31, 1.23], "mult": "m", "J": [], "integral": 1.0}, {"shift": 1.19, "range": [1.21, 1.16], "mult": "s", "J": [], "integral": 3.0}, {"shift": 1.17, "range": [1.21, 1.14], "mult": "m", "J": [], "integral": 1.0}, {"shift": 1.03, "range": [1.11, 0.96], "mult": "m", "J": [], "integral": 2.0}, {"shift": 0.67, "range": [0.68, 0.65], "mult": "s", "J": [], "integral": 3.0}]}
```