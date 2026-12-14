**Processed spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-162551/spectrum.png` (Mnova document alongside it).

Processing: Advised Processing (apodization/FT/zero-fill), automatic phase (ph0 −0.7, ph1 +0.3), full-auto Whittaker baseline. Solvent D2O confirmed by the HDO line at 4.78. Because HDO drifts with temperature, the axis was set on the sharp internal-standard singlet at 0.000 ppm (DSS/TSP, S/N 66), a +0.037 ppm shift from the HDO reference. 400 MHz.

**Compound.** The pattern is thiamine (vitamin B1): 1:2:2:2:3:3 = 13 non-exchangeable H. Integrals normalized to 13 H give 1.01, 1.98, 2.00, 2.00, 3.01, 2.99 — so I rounded to whole protons. NH₂, OH and the thiazolium C2–H (δ ≈ 9.6–10) are not seen: the first two exchange, and C2–H of a thiazolium undergoes rapid H/D exchange in D₂O. That identification is inferred from the spectrum plus nmrshiftdb2 analogs (δ 8.07, 5.45, 3.84, 2.58, 2.49 all match at r = 3–5), not from the BMRB entry metadata, which I did not read.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral | assignment |
|---|---|---|---|---|---|
| 8.08 | 8.10–8.05 | s | – | 1H | pyrimidine H6 |
| 5.47 | 5.49–5.45 | s | – | 2H | N–CH₂ bridge |
| 3.90 | 3.94–3.86 | t | 5.8 | 2H | CH₂OH |
| 3.20 | 3.24–3.17 | t | 5.8 | 2H | ring–CH₂ |
| 2.59 | 2.61–2.56 | s | – | 3H | pyrimidine 2-CH₃ |
| 2.50 | 2.52–2.48 | s | – | 3H | thiazolium 4-CH₃ |

Not in the compound list: 4.83 (HDO), 0.00 (DSS/TSP). The two 2.5-ppm singlets are genuinely separate CH₃ resonances, not one multiplet — Mnova split them correctly. The two triplets are mutually coupled (J reciprocal at 5.8 Hz), confirming the –CH₂CH₂OH chain. The 4-CH₃ can show small (<1 Hz) long-range coupling but is a singlet at this resolution.

```json
{"peaks": [{"shift": 8.08, "range": [8.10, 8.05], "mult": "s", "J": [], "integral": 1.0}, {"shift": 5.47, "range": [5.49, 5.45], "mult": "s", "J": [], "integral": 2.0}, {"shift": 3.90, "range": [3.94, 3.86], "mult": "t", "J": [5.8], "integral": 2.0}, {"shift": 3.20, "range": [3.24, 3.17], "mult": "t", "J": [5.8], "integral": 2.0}, {"shift": 2.59, "range": [2.61, 2.56], "mult": "s", "J": [], "integral": 3.0}, {"shift": 2.50, "range": [2.52, 2.48], "mult": "s", "J": [], "integral": 3.0}]}
```