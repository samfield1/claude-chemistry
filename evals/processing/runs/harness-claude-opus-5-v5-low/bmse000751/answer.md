**Spectrum** (500 MHz, CDCl₃): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-183818/spectrum.png`

Processing: Advised Processing (FT, window, zero-fill), autophase (ph0 −1.3, ph1 0.9), full-auto Whittaker baseline, referenced on residual CDCl₃ at 7.26 ppm — confirmed by its ¹³C satellites (±104.5 Hz), so I left the reference there despite the TMS/grease singlet sitting at −0.019 ppm (a 0.02 ppm discrepancy, within line-position error of a grease/TMS mixture).

| δ (ppm) | range | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 7.63 | 7.66–7.60 | d | 2.3 | 1 |
| 7.01 | 7.05–6.99 | d | 2.3 | 1 |
| 6.15 | 6.19–6.11 | s | – | 1 |
| 4.19 | 4.23–4.16 | s | – | 3 |
| 4.05 | 4.09–4.03 | s | – | 3 |
| 2.40 | 2.44–2.37 | s | – | 3 |

Notes: the two 2.3 Hz doublets are a mutually coupled pair (small, meta-type/heteroaromatic coupling). The singlet at −0.019 ppm (TMS/silicone grease) is excluded from the compound list. Integrals rounded to whole H on the assumption the three upfield singlets are methyls; raw relative values were 3.46/3.71/4.47 versus 1.02/1.10/1.00, so the 2.40 singlet is somewhat over-integrated by the automatic region and may overlap a neighbouring baseline feature.

```json
{"peaks": [{"shift": 7.63, "range": [7.60, 7.66], "mult": "d", "J": [2.3], "integral": 1.0}, {"shift": 7.01, "range": [6.99, 7.05], "mult": "d", "J": [2.3], "integral": 1.0}, {"shift": 6.15, "range": [6.11, 6.19], "mult": "s", "J": [], "integral": 1.0}, {"shift": 4.19, "range": [4.16, 4.23], "mult": "s", "J": [], "integral": 3.0}, {"shift": 4.05, "range": [4.03, 4.09], "mult": "s", "J": [], "integral": 3.0}, {"shift": 2.40, "range": [2.37, 2.44], "mult": "s", "J": [], "integral": 3.0}]}
```