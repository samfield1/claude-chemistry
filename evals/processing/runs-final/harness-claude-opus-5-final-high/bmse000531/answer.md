## Processing

One pass through MestReNova (Advised Processing → autophase → Whittaker auto baseline → reference), then GSD peak picking and automatic multiplet analysis.

- 500 MHz (SFO1 499.842 MHz), TD 32768, NS 4, TE 300 K.
- Autophase: ph0 −1.5, ph1 0.1. Baseline: full-auto Whittaker. No manual touch-up needed.
- **Solvent:** the header says D2O and the tool flagged the missing 4.79 residual. The acquisition parameters resolve this: `PULPROG = zgpr`, i.e. single-frequency presaturation — the HDO line was saturated away. D2O is correct, the header is not lying.
- **Reference:** sharp singlet (S/N 3.3 × 10⁴) at +0.076 ppm = the trimethylsilyl standard (TMS/TSP/DSS-type). I re-referenced that line to 0.000 and re-applied it to the axis and the integrals. All shifts below are on that axis.

Spectrum (plot): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-194515/spectrum.png`
Processed document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-194515/processed.mnova`

## Peak table

Integrals normalized so one isolated aromatic doublet = 1.00 H (the six aromatic multiplets are mutually consistent at 0.81–0.87 raw units, which fixes the per-proton scale).

| δ (ppm) | Range (ppm) | Mult. | J (Hz) | Integral (H) |
|---|---|---|---|---|
| 7.99 | 8.02–7.95 | d | 8.2 | 1.00 |
| 7.84 | 7.87–7.81 | dd | 7.8, 1.6 | 1.00 |
| 7.70 | 7.73–7.65 | d | 8.2 | 1.00 |
| 7.49 | 7.55–7.44 | m (2 overlapping ddd) | ≈8.1, 6.8, 1.4 | 2.00 |
| 7.37 | 7.42–7.33 | t (apparent) | ≈7.5 | 1.00 |
| 7.31 | 7.33–7.27 | d | 6.9 | 1.00 |
| 2.69 | 2.72–2.63 | s | – | 3.9 |
| 0.00 | 0.03–(−0.07) | s | – | (reference standard, not the analyte) |

Notes on the touch-ups I made to Mnova's automatic output:
- The 7.49 multiplet was reported as a "dddd, J = 1.4, 6.8, 8.1, 18.4". The 18.4 Hz is an artefact of fitting two overlapping 1H multiplets as one spin system; there is no 18 Hz coupling in an aromatic ring. Treated as 2H, two overlapping ddd.
- 7.37 was left as "m" by the automatic classifier. Its neighbours give 8.2 and 6.9 Hz, so it is an apparent triplet, J ≈ 7.5 Hz; that J is inferred from the neighbouring multiplets, not directly fitted.
- The 0.00 singlet is the internal silyl standard and is excluded from the proton count.

Two things worth flagging rather than smoothing over:
- The methyl singlet integrates to 3.9 relative to 1.00 per aromatic H, not 3.0. The aromatic integrals are internally consistent to ±5%, so the scale is sound and the excess is real: either a coincident minor impurity under 2.69 ppm, or residual intensity from the presaturation-affected baseline region. If it matters, re-run with a longer d1 and integrate manually.
- **Inferred, not verified:** six aromatic environments totalling 7H (no aromatic singlet) plus one ArCH₃ at 2.69 ppm is the pattern of a 1-substituted naphthalene, and the shifts match 1-methylnaphthalene (C₁₁H₁₀, 10 H total). I have no structure input and no literature citation for this dataset, so treat that as a reading of the pattern, not an assignment.

```json
{"peaks": [{"shift": 7.99, "range": [8.02, 7.95], "mult": "d", "J": [8.2], "integral": 1.0}, {"shift": 7.84, "range": [7.87, 7.81], "mult": "dd", "J": [7.8, 1.6], "integral": 1.0}, {"shift": 7.70, "range": [7.73, 7.65], "mult": "d", "J": [8.2], "integral": 1.0}, {"shift": 7.49, "range": [7.55, 7.44], "mult": "m", "J": [], "integral": 2.0}, {"shift": 7.37, "range": [7.42, 7.33], "mult": "t", "J": [7.5], "integral": 1.0}, {"shift": 7.31, "range": [7.33, 7.27], "mult": "d", "J": [6.9], "integral": 1.0}, {"shift": 2.69, "range": [2.72, 2.63], "mult": "s", "J": [], "integral": 3.9}]}
```