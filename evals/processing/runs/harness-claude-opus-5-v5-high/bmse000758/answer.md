## Processing

One pass in MestReNova: Advised Processing (window + FT + zero-fill), automatic phase (ph0 −1.3°, ph1 +0.9°), full-auto Whittaker baseline, then referenced on the solvent.

**Checks I looked at:**
- The 7.26 line carries 13C satellites at ±104.5 Hz (¹J = 209 Hz) → it really is residual CHCl₃, so the solvent reference is sound. Header solvent CDCl₃ confirmed.
- There is a very intense sharp singlet at −0.011 ppm. Taken as TMS it implies the axis is off by only −0.011 ppm, which is inside the linewidth and contradicts nothing; taken as silicone grease it would imply −0.08 ppm, which the satellite-confirmed CHCl₃ line rules out. **No re-referencing applied** — the solvent reference is the better anchor.

Spectrum (500 MHz, CDCl₃):
`/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-184819/spectrum.png`
Processed document (open to touch up by hand):
`/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-184819/processed.mnova`

## Peak table

Integrals are **relative** — no structure was supplied, so I normalised to the five one-proton resonances (mean of the GSD areas = 1.86 units/H). On that scale the 4.26 singlet is 3.99, i.e. 4H. Total ≈ 9H for the compound.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral |
|---|---|---|---|---|
| 8.14 | 8.19–8.11 | d | 9.7 | 1H |
| 7.58 | 7.62–7.56 | d | 2.4 | 1H |
| 7.11 | 7.14–7.08 | br s (fine coupling ≈1) | – | 1H |
| 7.01 | 7.05–6.99 | dd | 2.4, 0.9 | 1H |
| 6.26 | 6.29–6.22 | d | 9.7 | 1H |
| 4.26 | 4.31–4.24 | s | – | 4H |
| −0.01 | 0.01–−0.02 | s | – | – (TMS, not compound) |

Changes I made to Mnova's automatic output:
- Averaged the reciprocal pair 9.8/9.7 Hz to a single **J = 9.7 Hz** for the 8.14/6.26 doublets; they are mutually coupled (Δδ 1.9 ppm, cis-type 3-spin-free AB).
- 7.58 (d, 2.4) and 7.01 (dd, 2.4, 0.9) are a reciprocal pair; the 0.9 Hz partner of 7.01 is the 7.11 line, so 7.11 is not a true singlet — it is a narrow d/m (≈0.9 Hz) that GSD could not resolve. Its area is the least reliable of the five (1.53 vs 2.05 raw), consistent with a slightly broadened line; if it is an exchangeable NH, a D₂O shake would settle it.
- Dropped the −0.011 ppm line from the compound list (TMS/grease) and removed the "m" label Mnova left on it.

Two caveats worth stating plainly: the integrals are good to roughly ±15% because they come from GSD deconvolution of partly overlapped lines, and the 4H assignment at 4.26 depends on that normalisation — 3H (an OCH₃/NCH₃) cannot be excluded on area alone, though 4H fits better. Give me the SMILES and I will rescale the integrals to the exact proton count and check the multiplicities against the structure.

```json
{"peaks": [{"shift": 8.14, "range": [8.11, 8.19], "mult": "d", "J": [9.7], "integral": 1.0}, {"shift": 7.58, "range": [7.56, 7.62], "mult": "d", "J": [2.4], "integral": 1.0}, {"shift": 7.11, "range": [7.08, 7.14], "mult": "br s", "J": [], "integral": 1.0}, {"shift": 7.01, "range": [6.99, 7.05], "mult": "dd", "J": [2.4, 0.9], "integral": 1.0}, {"shift": 6.26, "range": [6.22, 6.29], "mult": "d", "J": [9.7], "integral": 1.0}, {"shift": 4.26, "range": [4.24, 4.31], "mult": "s", "J": [], "integral": 4.0}]}
```