**Processed** (MestReNova: Advised Processing → auto phase ph0 1.3 / ph1 3.2 → full-auto Whittaker baseline → solvent reference → GSD peak pick + automatic multiplets).

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-211718/spectrum.png`
Processed document (open to touch up by hand): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-211718/processed.mnova`

Checks I looked at:
- Solvent is CDCl₃, confirmed independently of the header by the ¹³C satellites (±104.5 Hz, ¹J ≈ 209 Hz) on the 7.26 singlet. Reference is sound.
- Sharp singlet at −0.005 ppm (S/N 46372) is TMS, and it agrees with the satellite-confirmed solvent line to within 0.005 ppm. No re-referencing needed; I left the axis as processed.
- 500 MHz, CDCl₃.

### Peak table

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (rel.) |
|---|---|---|---|---|
| 6.91 | 6.97–6.89 | d | 7.9 | 1.0 |
| 6.58 | 6.60–6.56 | s (br) | – | 1.0 |
| 6.47 | 6.53–6.46 | s (br) | – | 1.0 |
| 6.17 | 6.23–6.13 | m | – | 3.1 |
| 5.94 | 5.97–5.91 | m | – | 2.1 |
| 5.55 | 5.62–5.53 | d | 4.0 | 1.0 |
| 4.04 | 4.07–4.01 | d | 4.0 | 1.0 |
| 2.84 | 2.89–2.80 | ddd | 11.4, 7.4, 4.6 | 1.1 |
| 2.55 | 2.66–2.49 | m | – | 5.6 |
| 2.23 | 2.29–2.17 | ddd | 17.3, 8.2, 4.7 | 1.1 |
| 1.62 | 1.64–1.61 | br s | – | 0.5 |
| −0.01 | 0.00–−0.01 | s | – | (TMS) |

Notes on where I changed Mnova's output:
- 6.577 and 6.474 were given as "s" over 0.02–0.07 ppm windows; they are almost certainly narrow doublets with unresolved small J (≤2 Hz). I label them br s rather than invent a J.
- 5.554 was printed as "dd, 1.0, 4.0". The 1.0 Hz component is at the resolution limit; the 4.0 Hz is real and reciprocates with the 4.04 doublet, so the 5.55/4.04 pair are mutually coupled (J = 4.0 Hz). I report 5.55 as d.
- 1.62 (0.5H, broad) is at the position of water in CDCl₃ (1.56) and is close enough that I would treat it as HOD rather than compound; I have kept it in the table with the caveat because it sits 0.06 ppm high and I cannot rule out a buried methylene.
- TMS removed from the compound list.

Caveat on the integrals: you gave no structure, so the scale is arbitrary — I normalised the family of one-proton multiplets to 1.0. On that scale the total is ~18 H. The 6.17 (3.1 H), 5.94 (2.1 H) and 2.55 (5.6 H) regions are overlapped envelopes; the 2.49–2.66 window in particular is a stack of at least three multiplets and its 5.6 H is the least trustworthy number in the table. If you tell me the compound I will rescale the integrals to the H count and re-cut those regions.

```json
{"peaks": [{"shift": 6.91, "range": [6.89, 6.97], "mult": "d", "J": [7.9], "integral": 1.0}, {"shift": 6.58, "range": [6.56, 6.60], "mult": "s", "J": [], "integral": 1.0}, {"shift": 6.47, "range": [6.46, 6.53], "mult": "s", "J": [], "integral": 1.0}, {"shift": 6.17, "range": [6.13, 6.23], "mult": "m", "J": [], "integral": 3.1}, {"shift": 5.94, "range": [5.91, 5.97], "mult": "m", "J": [], "integral": 2.1}, {"shift": 5.55, "range": [5.53, 5.62], "mult": "d", "J": [4.0], "integral": 1.0}, {"shift": 4.04, "range": [4.01, 4.07], "mult": "d", "J": [4.0], "integral": 1.0}, {"shift": 2.84, "range": [2.80, 2.89], "mult": "ddd", "J": [11.4, 7.4, 4.6], "integral": 1.1}, {"shift": 2.55, "range": [2.49, 2.66], "mult": "m", "J": [], "integral": 5.6}, {"shift": 2.23, "range": [2.17, 2.29], "mult": "ddd", "J": [17.3, 8.2, 4.7], "integral": 1.1}, {"shift": 1.62, "range": [1.61, 1.64], "mult": "br s", "J": [], "integral": 0.5}]}
```