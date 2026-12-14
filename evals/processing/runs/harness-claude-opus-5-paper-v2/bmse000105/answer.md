## Processing

Two independent passes, which agree:

- **MestReNova** (plot shown above): Advised Processing → autophase (ph0 −0.7, ph1 +0.3) → full-auto Whittaker baseline. Bruker header says 400 MHz, D2O, `zg`, NS = 1.
- **My own pass** (because Mnova's *automatic multiplet* routine only returned 3 multiplets for what is a 10-signal spectrum): group-delay removal, zero-fill to 64k, FT, ACME autophase, baseline correction, peak pick + region integration. Annotated plot saved to `nicotine_1H.png` (vertical zoom + aromatic/aliphatic insets).

Mnova's "fits DMSO-d6 better" flag is a false positive: 2.56 and 3.29 are compound signals, not residual DMSO and water. The header solvent (D2O) is correct.

**Referencing.** There is a sharp internal singlet (fwhm < 1 Hz, S/N ≈ 80) at the right-hand edge; I set it to 0.00 ppm (DSS/TSP, the BMRB standard). HDO then falls at 4.83. If you prefer to reference HDO to 4.79 instead, subtract 0.045 ppm from every shift below.

**What the sample is.** The `acqus` file carries the path `/u/data/cui/nmr/nicotine/1` — this is nicotine (C₁₀H₁₄N₂, 14 H). The integrals sum to 14.0 H and the pattern is a clean 3-substituted pyridine plus an N-methylpyrrolidine. Shifts (NCH₃ 2.74, H2′ 4.42) are those of the **mono-protonated (pyrrolidinium) form**, not the free base (which has NCH₃ ≈ 2.2, H2′ ≈ 3.1). Inferred, from the data; the header only names the compound.

## Peak table

| # | δ (ppm) | Region (ppm) | Mult. | J (Hz) | Int. (H) | Assignment |
|---|---------|--------------|-------|--------|----------|------------|
| 1 | 8.66 | 8.705–8.652 | br d | 2.3 | 1 | py H2 |
| 2 | 8.64 | 8.652–8.595 | dd | 5.0, 1.6 | 1 | py H6 |
| 3 | 8.05 | 8.090–8.010 | dt | 8.1, 2.0 | 1 | py H4 |
| 4 | 7.60 | 7.640–7.550 | dd | 8.1, 5.0 | 1 | py H5 |
| 5 | 4.42 | 4.470–4.370 | dd | 10.1, 7.9 | 1 | H2′ (NCH, ring) |
| 6 | 3.80 | 3.855–3.750 | ddd | 11.6, 7.1, 5.7 | 1 | H5′a |
| 7 | 3.31 | 3.365–3.250 | ddd | 11.6, 8.4, 8.4 | 1 | H5′b |
| 8 | 2.74 | 2.780–2.710 | s | – | 3 | NCH₃ |
| 9 | 2.59 | 2.670–2.515 | m | – | 1 | H3′a |
| 10 | 2.34 | 2.470–2.180 | m | – | 3 | H3′b + H4′₂ |

Plus HDO at 4.83 (off-scale) and the reference singlet at 0.00; both excluded.

Notes on the numbers:
- Raw integrals, NCH₃ = 3.00: 1.31 / 0.74 / 1.05 / 1.07 / 1.00 / 0.99 / 1.02 / 3.00 / 0.98 / 2.81; total 13.96. All empty regions integrate to <0.05 H, so nothing is missed.
- Peaks 1 and 2 overlap, and the H2 line is genuinely broad (fwhm 4.3 Hz vs 0.7–1.3 Hz for every other line — exchange broadening at partial protonation). The 1:1 split of the combined 2.05 H is therefore a judgement call, not a measurement.
- J reciprocity checks out: J(5,6) = 5.0 in both #2 and #4; J(4,5) = 8.1 in #3 and #4; J(2,4) ≈ 2.1 in #1 and #3; J(4,6) = 1.6 in #2 and #3. The geminal 11.6 Hz is shared by #6 and #7, as it must be.
- Peak 7 can equally be written td, J = 8.4, 11.6.

```json
{"peaks": [
  {"shift": 8.66, "range": [8.652, 8.705], "mult": "d", "J": [2.3], "integral": 1.0},
  {"shift": 8.64, "range": [8.595, 8.652], "mult": "dd", "J": [5.0, 1.6], "integral": 1.0},
  {"shift": 8.05, "range": [8.010, 8.090], "mult": "dt", "J": [8.1, 2.0], "integral": 1.0},
  {"shift": 7.60, "range": [7.550, 7.640], "mult": "dd", "J": [8.1, 5.0], "integral": 1.0},
  {"shift": 4.42, "range": [4.370, 4.470], "mult": "dd", "J": [10.1, 7.9], "integral": 1.0},
  {"shift": 3.80, "range": [3.750, 3.855], "mult": "ddd", "J": [11.6, 7.1, 5.7], "integral": 1.0},
  {"shift": 3.31, "range": [3.250, 3.365], "mult": "ddd", "J": [11.6, 8.4, 8.4], "integral": 1.0},
  {"shift": 2.74, "range": [2.710, 2.780], "mult": "s", "J": [], "integral": 3.0},
  {"shift": 2.59, "range": [2.515, 2.670], "mult": "m", "J": [], "integral": 1.0},
  {"shift": 2.34, "range": [2.180, 2.470], "mult": "m", "J": [], "integral": 3.0}
]}
```