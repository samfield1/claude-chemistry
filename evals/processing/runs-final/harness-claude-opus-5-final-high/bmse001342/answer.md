## Processing

One pass in MestReNova on `./bmse001342/1H`:

- Advised Processing (apodization, zero-fill, FT) → automatic phase correction (ph0 1.4°, ph1 3.3°) → full-auto Whittaker baseline → referenced on the solvent, 2.509 → 2.500 ppm (DMSO‑d6 residual).
- 500 MHz, DMSO‑d6. No TMS line was flagged, and the residual peaks seen (2.50 quintet, 3.36 HDO) agree with the header solvent, so no corrective re-reference was needed.
- GSD peak picking + Mnova automatic multiplet analysis, then hand-tidied below.

**Spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-212734/spectrum.png`
**Processed document:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-212734/processed.mnova`

## Peak table

No structure was supplied, so integrals cannot be scaled to an H count. I normalized to the clean methyl doublet at 1.16 ppm = 3.00 H; everything else is relative to that.

| δ (ppm) | Range (ppm) | Mult. | J (Hz) | Integral |
|---|---|---|---|---|
| 7.90 | 7.99–7.81 | d | 7.6 | 2.14 |
| 7.65 | 7.72–7.59 | d | 7.6 | 0.99 |
| 5.54 | 5.61–5.51 | br s | – | 0.90 |
| 5.47 | 5.51–5.40 | d | 6.1 | 0.88 |
| 5.33 | 5.40–5.21 | m | – | 0.95 |
| 4.92 | 4.98–4.87 | m | – | 0.45 |
| 4.20 | 4.28–4.15 | q | 6.6 | 0.78 |
| 3.98 | 4.05–3.91 | s | – | 2.79 |
| 3.59 | 3.63–3.50 | m | – | 0.93 |
| 2.91 | 2.96–2.81 | m | – | 1.52 |
| 2.28 | 2.32–2.24 | s | – | 2.73 |
| 2.16 | 2.20–2.12 | m | – | 0.84 |
| 2.08 | 2.12–2.04 | dd | 14.5, 5.7 | 0.69 |
| 1.88 | 1.98–1.83 | td | 12.7, 3.7 | 0.75 |
| 1.68 | 1.74–1.64 | dd | 12.5, 4.4 | 0.82 |
| 1.16 | 1.23–1.06 | d | 6.5 | 3.00 |

Changes I made to the automated output:

- **Removed as solvent/water:** δ 3.36 (rel. int. 26.4, HDO) and δ 2.50 (DMSO‑d6). Mnova had listed both as compound peaks.
- **Merged shoulders into their parent multiplets:** 3.51→3.59, 2.95→2.91, 2.31→2.28, 1.08→1.16. These were GSD sub-peaks of the same multiplet, not separate signals.
- **Relabelled:** δ 3.59 and 2.91 were reported as "t, 4.0" and "d, 5.3". Both sit on the foot of the water line and the integrals are not clean 1H, so the extracted J is not trustworthy — I call them m. δ 5.54 is broad and δ 5.47 is a doublet at 6.1 Hz: both are consistent with exchangeable OH in DMSO (the 5.47 doublet is an OH coupled to a single CH), and their integrals will depend on sample water content.
- **Left out of the table:** a trace line at δ 6.14 (rel. int. 0.05), which is below the level at which I would call it a compound signal; it is most likely an impurity.

Caveats worth stating: the relative integrals sum to ≈21 H, and the aromatic region is 2H/1H with the same 7.6 Hz coupling, which is not a pattern a single symmetric ring gives. That, plus the partial integral at 4.92, suggests either more than one component or exchange-broadened OH/NH intensity. Give me the expected structure and I will rescale the integrals to the H count and check the assignment.

```json
{"peaks": [
  {"shift": 7.90, "range": [7.81, 7.99], "mult": "d", "J": [7.6], "integral": 2.14},
  {"shift": 7.65, "range": [7.59, 7.72], "mult": "d", "J": [7.6], "integral": 0.99},
  {"shift": 5.54, "range": [5.51, 5.61], "mult": "br s", "J": [], "integral": 0.90},
  {"shift": 5.47, "range": [5.40, 5.51], "mult": "d", "J": [6.1], "integral": 0.88},
  {"shift": 5.33, "range": [5.21, 5.40], "mult": "m", "J": [], "integral": 0.95},
  {"shift": 4.92, "range": [4.87, 4.98], "mult": "m", "J": [], "integral": 0.45},
  {"shift": 4.20, "range": [4.15, 4.28], "mult": "q", "J": [6.6], "integral": 0.78},
  {"shift": 3.98, "range": [3.91, 4.05], "mult": "s", "J": [], "integral": 2.79},
  {"shift": 3.59, "range": [3.50, 3.63], "mult": "m", "J": [], "integral": 0.93},
  {"shift": 2.91, "range": [2.81, 2.96], "mult": "m", "J": [], "integral": 1.52},
  {"shift": 2.28, "range": [2.24, 2.32], "mult": "s", "J": [], "integral": 2.73},
  {"shift": 2.16, "range": [2.12, 2.20], "mult": "m", "J": [], "integral": 0.84},
  {"shift": 2.08, "range": [2.04, 2.12], "mult": "dd", "J": [14.5, 5.7], "integral": 0.69},
  {"shift": 1.88, "range": [1.83, 1.98], "mult": "td", "J": [12.7, 3.7], "integral": 0.75},
  {"shift": 1.68, "range": [1.64, 1.74], "mult": "dd", "J": [12.5, 4.4], "integral": 0.82},
  {"shift": 1.16, "range": [1.06, 1.23], "mult": "d", "J": [6.5], "integral": 3.00}
]}
```