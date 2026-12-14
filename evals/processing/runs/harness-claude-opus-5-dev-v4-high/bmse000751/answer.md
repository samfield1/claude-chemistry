## Processing

One pass through MestReNova (Advised Processing → auto phase → full-auto Whittaker baseline → solvent reference → GSD peak picking + automatic multiplets):

- 500 MHz (BF1 499.84), `zg`, NS = 16, d1 = 2 s, AQ = 1.5 s, 298 K, CDCl3.
- Phase: ph0 −1.3, ph1 0.9.
- Referencing: the residual CHCl3 line was confirmed by its 13C satellites (±104.5 Hz, J = 209 Hz) and set to 7.260 ppm. There is also a very intense sharp singlet at −0.019 ppm (TMS/grease); it implies a −0.019 ppm offset, which the satellite-confirmed solvent line contradicts, so I kept the CDCl3 reference and left TMS reading −0.02. That 19 ppb discrepancy is below anything that matters here.

**Spectrum (plot):** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-171952/spectrum.png`
**Processed document:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-171952/processed.mnova`

## Peak table

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (raw) | H |
|---|---|---|---|---|---|
| 7.63 | 7.66–7.60 | d | 2.3 | 1.02 | 1 |
| 7.01 | 7.05–6.99 | d | 2.3 | 1.10 | 1 |
| 6.15 | 6.19–6.11 | s | – | 1.00 | 1 |
| 4.19 | 4.23–4.16 | s | – | 3.46 | 3 |
| 4.05 | 4.09–4.03 | s | – | 3.71 | 3 |
| 2.40 | 2.44–2.37 | s | – | 4.47 | 3 |
| −0.02 | 0.01–(−0.03) | s | – | 3.42 | – (TMS, not the compound) |

Notes on what I changed from the automated output:

- The 7.63/7.01 pair is a genuine meta-type coupled AB system: both doublets carry the same J = 2.3 Hz, so they are reciprocal and belong to the same spin pair.
- Mnova labelled the −0.019 peak "m" and skipped its multiplet analysis; it is a sharp singlet (TMS or silicone grease) and is excluded from the compound integrals.
- Raw integrals do not round cleanly (3.46, 3.71, 4.47 against 1.02). With `zg` and a 3.5 s recycle time (d1 2 s + AQ 1.5 s), aromatic CH (long T1) is partially saturated while freely rotating methyls are fully relaxed, so the methyl singlets over-read by 15–50 % relative to the aromatic/olefinic H. Reading them as 3H each gives a self-consistent 1:1:1:3:3:3 (12 H). This is an inference from the acquisition parameters, not a measurement — if you need quantitative integrals, re-run with d1 ≥ 25 s.
- I did not identify the compound; there is no title file in the dataset and I will not guess a structure from the pattern. The data are consistent with three methyl singlets (two at 4.05/4.19, one at 2.40), one isolated CH/NH at 6.15, and a meta-coupled heteroaromatic or 1,2,4,5-type aromatic CH pair.

```json
{"peaks": [{"shift": 7.63, "range": [7.60, 7.66], "mult": "d", "J": [2.3], "integral": 1.0}, {"shift": 7.01, "range": [6.99, 7.05], "mult": "d", "J": [2.3], "integral": 1.0}, {"shift": 6.15, "range": [6.11, 6.19], "mult": "s", "J": [], "integral": 1.0}, {"shift": 4.19, "range": [4.16, 4.23], "mult": "s", "J": [], "integral": 3.0}, {"shift": 4.05, "range": [4.03, 4.09], "mult": "s", "J": [], "integral": 3.0}, {"shift": 2.40, "range": [2.37, 2.44], "mult": "s", "J": [], "integral": 3.0}]}
```