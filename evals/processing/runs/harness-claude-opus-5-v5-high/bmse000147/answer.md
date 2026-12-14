## Processing

One pass in MestReNova (Advised Processing → auto phase → full‑auto Whittaker baseline → solvent reference → GSD peak pick + automatic multiplets). 400 MHz, D2O.

Checks I looked at:
- **Solvent:** D2O confirmed by the HDO line at 4.81 ppm (header agrees).
- **Reference:** a sharp singlet of S/N 74 sits at 0.00 ppm — DSS/TSP internal standard. Since HDO drifts with temperature, the axis is pinned to that singlet (+0.019 ppm shift applied), not to HDO. No further correction needed.
- Phase correction was small (ph0 −0.5, ph1 0.2); baseline flat after the auto‑Whittaker.

Plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-183155/spectrum.png`
Processed document: `.../processed.mnova` (note: it carries Mnova's HDO reference, not the DSS re-reference above).

## Peak table

Mnova's relative integrals come out 2.73 : 1.81 : 2.70 : 2.70. That is 3 : 2 : 3 : 3 within 1%, so I scaled the two upfield singlets to 3H each (11 H total of non‑exchangeable signal). Integrals are therefore internally consistent but not tied to an absolute H count — I did not assume a structure.

| δ (ppm) | Range (ppm) | Mult. | J (Hz) | Integral (H) |
|---|---|---|---|---|
| 7.55 | 7.63–7.47 | m | – | 3.0 |
| 7.36 | 7.40–7.32 | m | – | 2.0 |
| 3.04 | 3.06–3.01 | s | – | 3.0 |
| 2.23 | 2.26–2.21 | s | – | 3.0 |

Touch‑ups I made to the automated output:
- The 3.04 and 2.23 signals were labelled "d, J = 0.8 Hz". 0.8 Hz at 400 MHz on a 3H line of this width is GSD splitting a singlet; both are **singlets** (methyl‑type).
- The two aromatic regions are genuinely overlapped (5H of what looks like a monosubstituted ring, 3H + 2H), so "m" is the honest label; no J is extractable without resolution enhancement.
- Removed from the compound list: **4.81 ppm** (HDO), **0.00 ppm** (DSS/TSP standard), and **1.16 ppm** (0.06H, below 2% — impurity, Mnova's multiplet analysis skipped it too).

If you tell me the compound, I can re‑run with the SMILES so the integrals are scaled to the true H count rather than normalised.

```json
{"peaks": [{"shift": 7.55, "range": [7.47, 7.63], "mult": "m", "J": [], "integral": 3.0}, {"shift": 7.36, "range": [7.32, 7.40], "mult": "m", "J": [], "integral": 2.0}, {"shift": 3.04, "range": [3.01, 3.06], "mult": "s", "J": [], "integral": 3.0}, {"shift": 2.23, "range": [2.21, 2.26], "mult": "s", "J": [], "integral": 3.0}]}
```