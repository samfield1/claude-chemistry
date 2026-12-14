## Processing

One pass through MestReNova (Advised Processing → auto phase → full‑auto Whittaker baseline → solvent reference), then GSD peak picking and automatic multiplet analysis. Plot is in the tool output above (also saved to `.../1H-mnova-201710/spectrum.png`, processed document `processed.mnova`).

- 500 MHz (SFO1 499.8423), zg, NS 16, header solvent MeOD — confirmed by the CHD₂ quintet at 3.310 (J ≈ 1.7 Hz).
- Phase: ph0 −1.3, ph1 0.8. Baseline: Whittaker auto.
- Referencing: TMS is present (sharp, S/N 3569) and sits at 0.003 ppm with the solvent-based reference, i.e. the two references agree to 0.003 ppm. No manual re-referencing applied.

I did re-measure the integrals and line positions independently (nmrglue, same FID) because Mnova's automatic analysis skipped two multiplets; the numbers below are the touched-up table.

## Peak table

Compound signals (only aromatic CH are present — nothing between 4.9 and 7.1, and nothing below 3.3 except trace impurities):

| δ (ppm) | range (ppm) | mult | J (Hz) | integral |
|---|---|---|---|---|
| 7.25 | 7.30–7.21 | t (extra ~1.9 Hz fine splitting) | 7.4 | 2.00 |
| 7.14 | 7.21–7.09 | m (envelope, 7.11–7.20) | ~7.6 (resolvable), 1.5 | 3.78 |

Integrals are relative, scaled to the downfield multiplet = 2.00; the aromatic total is 5.8, i.e. 2H + 4H (6 aromatic H). Absolute scaling to an H count needs the structure — give me the SMILES and I'll rescale.

Not compound (excluded from the table above):
- 4.91 (s, FWHM 1.9 Hz, rel. 5.2) and 4.68 (s, FWHM 3.2 Hz, rel. 5.4): exchangeable — HDO/OH in CD₃OD. Uncoupled, and their areas are not in any integer ratio to the aromatics.
- 3.31 (quint, J = 1.7 Hz): CD₂HOD. 0.00 (s): TMS.
- Traces (<2% of the main peak): 2.15 (acetone), 3.41, 3.90, 4.53, 1.29.

What I verified vs. inferred: the shifts, line positions, J values, widths and integral ratios are measured from this FID. The identity of the 4.68 line as exchangeable rather than a CH is an inference from its lack of coupling and its non-stoichiometric area — if your compound has a sharp 2H singlet expected near 4.7, say so and I'll re-examine that region.

```json
{"peaks": [{"shift": 7.25, "range": [7.21, 7.30], "mult": "t", "J": [7.4], "integral": 2.0}, {"shift": 7.14, "range": [7.09, 7.21], "mult": "m", "J": [], "integral": 3.78}]}
```