## Processing

One pass in MestReNova: Advised Processing (apodization, zero-fill, FT), automatic phase (ph0 −5.0, ph1 +1.9), full-auto Whittaker baseline, then reference by solvent.

Both reference checks agree, so the axis is trustworthy: TMS sits at −0.002 ppm (S/N 1700) and the DMSO‑d6 residual CHD2 quintet is at 2.500 (J = 1.9 Hz), so no corrective re-referencing was needed. Solvent confirmed as DMSO‑d6 by the quintet fine structure, matching the header.

**Spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-204416/spectrum.png`
(processed document: `.../processed.mnova`)

## Peak table

500 MHz, DMSO‑d6. No structure was supplied, so integrals are relative; I normalized them so the sharp methyl singlet at 0.945 = 3.00 H, which makes the rest of the spectrum come out close to whole numbers (strong internal evidence that the normalization is right).

| δ (ppm) | range (ppm) | mult | J (Hz) | integral |
|---|---|---|---|---|
| 5.28 | 5.32–5.25 | dt (br) | 5.5, 2.0 | 1.0 |
| 3.84 | 3.89–3.79 | tt | 11.5, 4.6 | 1.0 |
| 3.32 | 3.35–3.29 | br s | – | ~11 (HDO + exchangeable OH) |
| 2.50 | 2.51–2.49 | quint | 1.9 | – (DMSO‑d6) |
| 2.37 | 2.41–2.32 | ddd | 13.3, 4.9, 2.2 | 1.0 |
| 2.14 | 2.19–2.08 | m | – | 1.0 |
| 1.87 | 2.01–1.72 | m | – | ~5 |
| 1.44 | 1.59–1.28 | m | – | ~9 |
| 1.12 | 1.28–0.95 | m | – | ~9 |
| 0.945 | 0.95–0.92 | s | – | 3.0 |
| 0.86 | 0.92–0.79 | m (overlapping d's) | ~6.5 | ~9 |
| 0.65 | 0.70–0.60 | s | – | 3.0 |

Touch-ups I made to the automated output, and what to be aware of:

- Mnova emitted a separate 0.10‑H "multiplet" at 0.920; that is GSD splitting the foot of the 0.945 singlet. I merged it into the singlet.
- The 2.500 quintet is the solvent and the 3.32 broad line is residual water (its integral, ~11 H relative, is far too large for the compound and it carries any exchangeable OH). Neither is a compound signal.
- 1.87, 1.44, 1.12 and 0.86 are overlapped envelopes; their integrals are ±0.5 H at best and the 0.86 "m" is two or three overlapping doublets (J ≈ 6.5 Hz), not a true multiplet.
- The 5.28 line is better described as a broad doublet (J ≈ 5.5 Hz) with fine allylic coupling; "dt" is Mnova's reading of the same shape.

Inferred, not verified: the pattern (two 3H singlets at 0.65/0.945, ~9H of overlapping methyl doublets at 0.86, one olefinic H at 5.28, one carbinol tt with two 11.5 Hz axial–axial couplings, allylic ddd at 2.37) is a Δ5‑3β‑hydroxy steroid, i.e. cholesterol-like. Literature cholesterol in DMSO‑d6 puts H3 near 3.3, overlapped with the water peak, whereas here the tt is clean at 3.84, so I would not call the identification settled without a 13C or a supplied structure.

```json
{"peaks": [{"shift": 5.28, "range": [5.25, 5.32], "mult": "dt", "J": [5.5, 2.0], "integral": 1.0}, {"shift": 3.84, "range": [3.79, 3.89], "mult": "tt", "J": [11.5, 4.6], "integral": 1.0}, {"shift": 2.37, "range": [2.32, 2.41], "mult": "ddd", "J": [13.3, 4.9, 2.2], "integral": 1.0}, {"shift": 2.14, "range": [2.08, 2.19], "mult": "m", "J": [], "integral": 1.0}, {"shift": 1.87, "range": [1.72, 2.01], "mult": "m", "J": [], "integral": 5.0}, {"shift": 1.44, "range": [1.28, 1.59], "mult": "m", "J": [], "integral": 9.0}, {"shift": 1.12, "range": [0.95, 1.28], "mult": "m", "J": [], "integral": 9.0}, {"shift": 0.945, "range": [0.92, 0.96], "mult": "s", "J": [], "integral": 3.0}, {"shift": 0.86, "range": [0.79, 0.92], "mult": "m", "J": [6.5], "integral": 9.0}, {"shift": 0.65, "range": [0.6, 0.7], "mult": "s", "J": [], "integral": 3.0}]}
```