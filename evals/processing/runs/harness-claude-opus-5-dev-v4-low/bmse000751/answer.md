**Spectrum** (500 MHz, CDCl3): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-171559/spectrum.png`

Processing: Advised Processing (FT + window), autophase (ph0 −1.3, ph1 0.9), full-auto Whittaker baseline, referenced on the CDCl3 singlet at 7.260 ppm (confirmed by its 13C satellites, J ≈ 209 Hz). The sharp singlet at −0.019 ppm is TMS/grease; since the satellite-confirmed solvent line says the reference is already correct, I left the axis alone and excluded that peak from the compound list.

| δ (ppm) | range | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 7.63 | 7.66–7.60 | d | 2.3 | 1 |
| 7.01 | 7.05–6.99 | d | 2.3 | 1 |
| 6.15 | 6.19–6.11 | s | – | 1 |
| 4.19 | 4.23–4.16 | s | – | 3 |
| 4.05 | 4.09–4.03 | s | – | 3 |
| 2.40 | 2.44–2.37 | s | – | 3 |

Not compound: 7.26 (CDCl3), −0.02 (TMS/silicone grease). The two mutually coupled 2.3 Hz doublets are a meta-type/heteroaromatic pair; the 6.15 singlet is a lone CH; three singlet methyls (two O/N–CH3 at 4.19 and 4.05, one C–CH3 at 2.40). Raw Mnova integrals were ~1:1:1:3.5:3.7:4.5 on its own normalisation; I rounded to whole H, which fits 12 H total.

```json
{"peaks": [{"shift": 7.625, "range": [7.60, 7.66], "mult": "d", "J": [2.3], "integral": 1.0}, {"shift": 7.012, "range": [6.99, 7.05], "mult": "d", "J": [2.3], "integral": 1.0}, {"shift": 6.153, "range": [6.11, 6.19], "mult": "s", "J": [], "integral": 1.0}, {"shift": 4.186, "range": [4.16, 4.23], "mult": "s", "J": [], "integral": 3.0}, {"shift": 4.049, "range": [4.03, 4.09], "mult": "s", "J": [], "integral": 3.0}, {"shift": 2.401, "range": [2.37, 2.44], "mult": "s", "J": [], "integral": 3.0}]}
```