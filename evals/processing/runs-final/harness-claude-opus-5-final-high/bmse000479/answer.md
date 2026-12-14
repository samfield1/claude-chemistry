## Processing

One pass in MestReNova on `./bmse000479/1H`: Advised Processing (apodization, zero-fill, FT), automatic phase (ph0 0.8°, ph1 0.2°), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis. 500 MHz, D2O.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-192118/spectrum.png`
Mnova document (re-openable): `.../processed.mnova`

**Referencing.** The header solvent (D2O) is confirmed by the HDO line. There is a sharp singlet at 0.056 ppm with S/N 406 plus companion lines at 0.63, 1.75 and 2.91 — that is DSS, not grease. Since HDO drifts with temperature, I referenced to DSS = 0.000 (−0.056 ppm applied to the axis and all tables) rather than to HDO.

## What the sample is (inferred, not given)

Aromatic 5H envelope at 7.22–7.40, a one-proton dd at 4.43 (8.9, 4.9), a one-proton dd at 3.18 (13.9, 4.9), and a 3H singlet at 1.90 — N-acetylphenylalanine. Database medians for that structure in D2O (nmrshiftdb2, r = 3–5): CH3 1.94, α-CH 4.47, β-CH2 3.21, ring 7.22–7.29. NH and CO2H are not observed (exchanged in D2O), so 11 of the 13 H are visible.

**One consequence worth flagging:** the α-CH dd carries vicinal couplings of 8.9 and 4.9 Hz, but the β proton at 3.18 only accounts for the 4.9. Its diastereotopic partner — dd, J ≈ 13.9, 8.9 — must therefore sit under the DSS CH2SO3 triplet at 2.91, which Mnova classified wholly as DSS. That row below is an assignment by J reciprocity, not an independent integration.

## Peak table

Integrals scaled to the phenyl ring = 5H (measured relative areas in parentheses; CH3 normalisation gives the same picture within 5%).

| δ (ppm) | Range (ppm) | Mult | J (Hz) | Integral | Assignment |
|---|---|---|---|---|---|
| 7.31 | 7.40–7.22 | m | – | 5.0 (4.98) | C6H5 |
| 4.43 | 4.46–4.40 | dd | 8.9, 4.9 | 1.0 (0.84) | α-CH |
| 3.18 | 3.22–3.14 | dd | 13.9, 4.9 | 1.0 (1.29) | β-CH2, H_a |
| ~2.95 | 3.00–2.88 | dd | 13.9, 8.9 | 1.0 (obscured) | β-CH2, H_b — overlaps DSS |
| 1.90 | 1.93–1.87 | s | – | 3.0 (3.17) | COCH3 |

Not compound: 4.73 (s, residual HDO); 2.91 (t), 1.75 (m), 0.63 (m), 0.00 (s) = DSS internal standard.

Caveats: the α-CH integrates slightly low (0.84), consistent with partial bleed from water presaturation 0.36 ppm away; the 3.18 dd reads slightly high (1.29) because the GSD-fitted region clips the foot of its partner. I would not read more than ±15% into any single integral here. The 7.22–7.40 envelope is three overlapping ring environments (2H meta, 2H ortho, 1H para) and is correctly reported as one multiplet at this field.

```json
{"peaks": [{"shift": 7.31, "range": [7.22, 7.40], "mult": "m", "J": [], "integral": 5.0}, {"shift": 4.43, "range": [4.40, 4.46], "mult": "dd", "J": [8.9, 4.9], "integral": 1.0}, {"shift": 3.18, "range": [3.14, 3.22], "mult": "dd", "J": [13.9, 4.9], "integral": 1.0}, {"shift": 2.95, "range": [2.88, 3.00], "mult": "dd", "J": [13.9, 8.9], "integral": 1.0}, {"shift": 1.90, "range": [1.87, 1.93], "mult": "s", "J": [], "integral": 3.0}]}
```