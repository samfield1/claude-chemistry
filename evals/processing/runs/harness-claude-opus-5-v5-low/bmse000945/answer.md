**Processed spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-184045/spectrum.png` (Advised Processing/FT, autophase ph0 1.2 / ph1 1.9, full-auto Whittaker baseline, GSD peak pick + multiplet analysis).

**Referencing note (I checked both options).** The first pass put the axis on TMS at 0.000 ppm (sharp singlet, S/N ~10800) — a real internal standard. The satellite-based solvent check wanted a further −0.29 ppm shift; when I applied it, TMS landed at −0.16 and the same check then claimed a further +0.15 ppm error, i.e. the "satellite" line is not reliably residual CHCl3 in this spectrum. I kept the TMS-referenced axis. On that axis the residual CHCl3 sits under the 7.55 multiplet, which is why that region over-integrates.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (rel.) |
|---|---|---|---|---|
| 8.24 | 8.31–8.21 | dd | 7.9, 1.8 | 1.0 |
| 7.94 | 8.01–7.89 | m (2 overlapping d) | ~8 | 2.0 |
| 7.70 | 7.76–7.67 | ddd | 8.6, 7.1, 1.7 | 1.0 |
| 7.55 | 7.63–7.49 | m | – | 3.8 (contains residual CHCl3) |
| 7.42 | 7.47–7.39 | ddd | 8.1, 7.0, 1.1 | 1.0 |
| 6.84 | 6.87–6.82 | s (br) | – | 0.9 |

Not compound peaks: 7.27/6.97 (trace, <0.15), 1.88 (0.12, water/solvent), 0.00 (TMS). Multiplicities at 7.94 and 7.55 are overlapped envelopes — don't quote J from them. Integrals are relative (no structure supplied); normalized to the 7.70 ddd = 1.

```json
{"peaks": [{"shift": 8.24, "range": [8.21, 8.31], "mult": "dd", "J": [7.9, 1.8], "integral": 1.0}, {"shift": 7.94, "range": [7.89, 8.01], "mult": "m", "J": [], "integral": 2.0}, {"shift": 7.70, "range": [7.67, 7.76], "mult": "ddd", "J": [8.6, 7.1, 1.7], "integral": 1.0}, {"shift": 7.55, "range": [7.49, 7.63], "mult": "m", "J": [], "integral": 3.8}, {"shift": 7.42, "range": [7.39, 7.47], "mult": "ddd", "J": [8.1, 7.0, 1.1], "integral": 1.0}, {"shift": 6.84, "range": [6.82, 6.87], "mult": "s", "J": [], "integral": 0.9}]}
```