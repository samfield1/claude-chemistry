## Processing

One pass in MestReNova on `./bmse001193/1H`: Advised Processing (FT + window + zero-fill), automatic phase (ph0 −4.8°, ph1 +2.9°), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis. 500 MHz, CD3OD.

Referencing: the header solvent (MeOD) is confirmed by the residual CHD2 line at 3.31 and HDO at 4.92. The sample also contains TMS (sharp singlet, S/N 3.3 × 10⁴); after the solvent reference it fell at 0.005 ppm, so the axis was shifted −0.005 ppm to put TMS exactly at 0.000. The two readings agree to 5 ppb, so the scale is solid.

Spectrum (plot): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-210757/spectrum.png`
Processed document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-210757/processed.mnova`

## Peak table

No structure was given, so integrals are relative. I normalised them to the two mutually coupled 1H doublets at 8.11/7.99 (their J values are reciprocal, 9.1 / 9.0 Hz).

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (rel. H) |
|---|---|---|---|---|
| 9.77 | 9.83–9.75 | s (br) | – | 1.0 |
| 8.69 | 8.75–8.66 | s | – | 1.0 |
| 8.11 | 8.15–8.06 | d | 9.1 | 1.0 |
| 7.99 | 8.06–7.96 | d | 9.0 | 1.0 |
| 7.65 | 7.70–7.62 | s | – | 1.0 |
| 6.96 | 7.01–6.94 | s | – | 0.8 |
| 6.10 | 6.17–6.08 | s | – | 2.0 |
| 4.20 | 4.24–4.17 | s | – | 2.5 |
| 4.10 | 4.15–4.06 | s | – | 3.0 |
| 3.25 | 3.29–3.22 | m | – | 2.1 |

Not from the compound, removed from the list above: 4.92 (HDO), 3.31 (CD3OD residual CHD2 quintet, which Mnova had classified as compound), 0.00 (TMS).

Things worth your eye before you quote this:

- 9.77 and 7.65/6.96 are reported as singlets but each spans 0.05–0.08 ppm (25–40 Hz at 500 MHz). They are either broadened (exchange, or an NH/CHO) or carry unresolved small couplings; I would not quote a J for them.
- 4.20 (2.5 H) and 4.10 (3.0 H) have overlapping integration regions and their individual values are not trustworthy to better than ±0.5 H; the pair sums to 5.5 H.
- 3.25 sits on the foot of the CD3OD residual, so its 2.1 H is an upper bound.
- No internal 1H count check was possible without a structure. If you tell me the compound I will rescale the integrals to the exact H count and recheck the doubtful regions.

```json
{"peaks": [
  {"shift": 9.77, "range": [9.83, 9.75], "mult": "s", "J": [], "integral": 1.0},
  {"shift": 8.69, "range": [8.75, 8.66], "mult": "s", "J": [], "integral": 1.0},
  {"shift": 8.11, "range": [8.15, 8.06], "mult": "d", "J": [9.1], "integral": 1.0},
  {"shift": 7.99, "range": [8.06, 7.96], "mult": "d", "J": [9.0], "integral": 1.0},
  {"shift": 7.65, "range": [7.70, 7.62], "mult": "s", "J": [], "integral": 1.0},
  {"shift": 6.96, "range": [7.01, 6.94], "mult": "s", "J": [], "integral": 0.8},
  {"shift": 6.10, "range": [6.17, 6.08], "mult": "s", "J": [], "integral": 2.0},
  {"shift": 4.20, "range": [4.24, 4.17], "mult": "s", "J": [], "integral": 2.5},
  {"shift": 4.10, "range": [4.15, 4.06], "mult": "s", "J": [], "integral": 3.0},
  {"shift": 3.25, "range": [3.29, 3.22], "mult": "m", "J": [], "integral": 2.1}
]}
```