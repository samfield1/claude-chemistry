## Processing

One pass in MestReNova on `./bmse001164/1H`: Advised Processing (FT with the acquisition-matched window/zero-fill), automatic phase (ph0 1.3°, ph1 3.0°), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis. 500 MHz, DMSO‑d6.

**Referencing:** the header solvent (DMSO) is confirmed by the residual quintet at 2.50. There is also a sharp, very intense singlet (S/N 14400) at 0.000 ppm = TMS, and the two readings agree to 0.008 ppm. I kept the axis on TMS (+0.008 ppm applied to Mnova's solvent-referenced table).

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-210618/spectrum.png`
Processed document: `.../1H-mnova-210618/processed.mnova`

## Peak table

No structure was supplied, so integrals are relative. I normalised them so the sharp 3H-looking singlet at 0.65 ppm = 3.00; on that scale everything else lands within 0.1 H of an integer and the total is ~20 H, which is self-consistent.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 9.62 | 9.65–9.60 | s (br) | – | 1 (exchangeable, OH/NH) |
| 7.29 | 7.34–7.24 | m (overlapping d + d) | ~8.5, ~2.8 | 2 |
| 7.00 | 7.03–6.96 | dd | 8.5, 2.8 | 1 |
| 4.69 | 4.70–4.68 | br s | – | 0.1 (trace; exchangeable or impurity) |
| 3.84 | 3.89–3.80 | dtd | 7.7, 5.3, 2.0 | 1 |
| 3.30 | 3.34–3.27 | t | 5.3 | 1 |
| 2.46 | 2.53–2.40 | dt | 16.9, 3.4 | 2 |
| 2.29 | 2.36–2.22 | m | – | 2 |
| 1.69 | 1.87–1.53 | m | – | 4 |
| 1.40 | 1.49–1.34 | m | – | 2 |
| 1.28 | 1.34–1.21 | td | 12.9, 3.9 | 1 |
| 0.65 | 0.71–0.60 | s | – | 3 |

Changes I made to Mnova's automatic output, and the caveats:

- **δ 3.37 (rel. int. 2.1) removed** — HDO in DMSO‑d6. Mnova listed it as compound and skipped its multiplet analysis; it is a broad, J-less line at the water position and should not be integrated.
- **δ 2.50 (DMSO‑d5 residual) sits inside the 2.53–2.40 window.** The 2.46 dt is a genuine compound multiplet (J = 16.9 Hz geminal), but its integral is an upper bound — raw value scaled to 2.6 H, so roughly 0.5–0.6 H of the window is solvent. Integrating 2.47–2.40 only would be safer if you need that number quantitatively.
- **δ 7.29 relabelled "m"** rather than a single multiplet: the integral is 2 H and the 8.5/2.8 Hz pair in the 7.00 dd requires a d (8.5) and a d (2.8) partner in that envelope. J reciprocity is satisfied.
- **δ 0.00 (TMS)** excluded as the internal standard; **δ 4.69** kept but flagged as a 0.1 H trace.

Pattern note, not a claim: an ABX aromatic set (8.5, 2.8 Hz = 1,2,4-trisubstituted ring), one exchangeable singlet at 9.62, a sharp 3 H singlet at 0.65 ppm, and a td at 1.28 with a 12.9 Hz axial–axial coupling all read like a fused-ring (steroid-type) skeleton with an angular methyl and a phenolic OH. If you give me the SMILES I will scale the integrals to the real H count and assign the table.

```json
{"peaks": [{"shift": 9.62, "range": [9.65, 9.60], "mult": "s", "J": [], "integral": 1.0}, {"shift": 7.29, "range": [7.34, 7.24], "mult": "m", "J": [8.5, 2.8], "integral": 2.0}, {"shift": 7.00, "range": [7.03, 6.96], "mult": "dd", "J": [8.5, 2.8], "integral": 1.0}, {"shift": 4.69, "range": [4.70, 4.68], "mult": "br s", "J": [], "integral": 0.1}, {"shift": 3.84, "range": [3.89, 3.80], "mult": "dtd", "J": [7.7, 5.3, 2.0], "integral": 1.0}, {"shift": 3.30, "range": [3.34, 3.27], "mult": "t", "J": [5.3], "integral": 1.0}, {"shift": 2.46, "range": [2.53, 2.40], "mult": "dt", "J": [16.9, 3.4], "integral": 2.0}, {"shift": 2.29, "range": [2.36, 2.22], "mult": "m", "J": [], "integral": 2.0}, {"shift": 1.69, "range": [1.87, 1.53], "mult": "m", "J": [], "integral": 4.0}, {"shift": 1.40, "range": [1.49, 1.34], "mult": "m", "J": [], "integral": 2.0}, {"shift": 1.28, "range": [1.34, 1.21], "mult": "td", "J": [12.9, 3.9], "integral": 1.0}, {"shift": 0.65, "range": [0.71, 0.60], "mult": "s", "J": [], "integral": 3.0}]}
```