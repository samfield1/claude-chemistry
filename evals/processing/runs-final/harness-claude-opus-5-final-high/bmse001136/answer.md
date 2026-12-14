**Spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-210548/spectrum.png`
(Mnova document, if you want to touch it up by hand: `.../1H-mnova-210548/processed.mnova`)

Processing was done in MestReNova: Advised Processing (FT, window, zero-fill), automatic phase (ph0 −3.6, ph1 +2.4), full-auto Whittaker baseline, referenced on the DMSO-d6 residual at 2.500 ppm. A sharp singlet at −0.005 ppm with S/N 8253 is TMS, so the axis was shifted +0.005 ppm to put TMS at exactly 0.000. 500 MHz, DMSO-d6.

**Peak table** (integrals scaled to 12 H; see the note on what the molecule appears to be)

| δ (ppm) | range (ppm) | mult | J (Hz) | integral | assignment |
|---|---|---|---|---|---|
| 9.57 | 9.63–9.50 | s (br) | – | 1H | 4′-OH |
| 9.21 | 9.28–9.14 | s (br) | – | 2H | 3-OH, 5-OH |
| 7.39 | 7.47–7.32 | d | 8.4 | 2H | H-2′, H-6′ |
| 6.93 | 7.01–6.86 | d | 16.3 | 1H | CH= (toward the 4-OH ring) |
| 6.82 | 6.86–6.77 | d | 16.3 | 1H | =CH |
| 6.75 | 6.77–6.68 | d | 8.4 | 2H | H-3′, H-5′ |
| 6.38 | 6.45–6.31 | d | 2.1 | 2H | H-2, H-6 |
| 6.11 | 6.17–6.04 | d | 2.2 | 1H | H-4 |

Not compound: 3.38 (HDO), 2.50 (DMSO-d5), 0.00 (TMS). Mnova's multiplet analysis skipped all three, which is correct.

What I verified vs inferred: the shifts, multiplicities, J values and relative integrals come from the processed data. The structural read is mine — a 16.3 Hz AB pair is a *trans* disubstituted alkene, the 8.4 Hz pair of 2H doublets is a *para*-substituted ring, the 2 Hz 2H/1H pair is a 1,3,5-trisubstituted (resorcinol) ring, and three exchangeable singlets at 9.2–9.6 are phenols. That is *trans*-resveratrol, and 9 CH + 3 OH = 12 H is what the integral ratios demand (raw ratios 0.81:1.73:2.00:1.07:1.07:2.00:2.06:0.99). The OH integrals run slightly low (0.77, 1.63), normal for exchange-broadened phenols.

```json
{"peaks": [
  {"shift": 9.57, "range": [9.50, 9.63], "mult": "s", "J": [], "integral": 1.0},
  {"shift": 9.21, "range": [9.14, 9.28], "mult": "s", "J": [], "integral": 2.0},
  {"shift": 7.39, "range": [7.32, 7.47], "mult": "d", "J": [8.4], "integral": 2.0},
  {"shift": 6.93, "range": [6.86, 7.01], "mult": "d", "J": [16.3], "integral": 1.0},
  {"shift": 6.82, "range": [6.77, 6.86], "mult": "d", "J": [16.3], "integral": 1.0},
  {"shift": 6.75, "range": [6.68, 6.77], "mult": "d", "J": [8.4], "integral": 2.0},
  {"shift": 6.38, "range": [6.31, 6.45], "mult": "d", "J": [2.1], "integral": 2.0},
  {"shift": 6.11, "range": [6.04, 6.17], "mult": "d", "J": [2.2], "integral": 1.0}
]}
```