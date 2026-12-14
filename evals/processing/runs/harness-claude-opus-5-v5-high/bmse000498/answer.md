## Processing

One pass in MestReNova (Advised Processing → autophase → full-auto Whittaker baseline → solvent reference → GSD peak pick + automatic multiplets). 500 MHz.

Two things needed a decision:

- **The header solvent is wrong.** It says D2O, but the spectrum has a singlet at 7.26 carrying ¹³C satellites (±104.5 Hz, ¹J = 209 Hz) — that is residual CHCl₃. Reprocessed as CDCl₃.
- **Referencing.** With CHCl₃ set to 7.260, the sharp line near zero falls at −0.007 ppm, i.e. TMS. The two independent references agree to 0.007 ppm, so no further correction was applied. (An intermediate run in which I applied both corrections double-shifted the axis by −0.04 ppm; that run is discarded.)

Phase correction was small (ph0 +0.9, ph1 −0.1), so the FID was well set up. Plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-183924/spectrum.png`; processed document in the same folder.

## Peak table

Integrals normalised to the one-proton carbinol multiplet at 4.10. Residual CHCl₃ (7.26) and TMS (0.00) are excluded.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 4.10 | 4.13–4.06 | app q (narrow, W½ ≈ 7 Hz) | 2.9 | 1.0 |
| 1.83 | 1.87–1.78 | dq | 13.8, 3.4 | 1.2 |
| 1.69 | 1.78–1.59 | m | — | 3.4 |
| 1.52 | 1.59–1.45 | d·sept | 9.3, 6.6 | 0.9 |
| 1.26 | 1.31–1.20 | m | — | 2.1 |
| 1.08 | 1.13–1.03 | ddd | 14.1, 12.2, 2.5 | 1.2 |
| 0.88 | 1.01–0.79 | m (overlapped doublets, J ≈ 6.6) | — | 13.1 |

Changes I made to Mnova's automatic output, so you can judge them:

- Merged the 1.302 (0.12) sliver into the 1.20–1.31 region and the 0.996 (0.02) sliver into the 0.79–1.01 cluster; both were GSD shoulders, not separate multiplets.
- Reordered J values largest-first.
- The 4.10 signal is reported by Mnova as a quartet (2.9 Hz). Mechanistically it is an axial-OH/equatorial-H carbinol proton with three small couplings that happen to be near-equal — write it as a narrow apparent quartet or just "m", not a true quartet.
- The 0.79–1.01 envelope is three overlapping methyl doublets plus at least one ring proton. I did not split it into individual doublets because the automated fit does not resolve them; a resolution-enhanced or expanded plot would be needed.

Two caveats worth noting. The integral sum is ≈ 22 H against the carbinol = 1 H, and the 0.88 envelope carries ~2–3 H more than three methyls plus one ring proton would account for, so there is an OH and/or an aliphatic impurity under that cluster. Second, the pattern (one narrow carbinol multiplet at 4.10, isopropyl d·sept at 1.52, three methyl doublets near 0.9) is what an equatorial-H cyclohexanol menthol-type skeleton looks like — consistent with neomenthol rather than menthol, whose carbinol H is a td at 3.40 with J ≈ 10 Hz. That is an inference from the shifts and couplings, not a verified assignment; I did not confirm the compound identity of the BMRB entry.

```json
{"peaks": [{"shift": 4.10, "range": [4.13, 4.06], "mult": "q", "J": [2.9], "integral": 1.0}, {"shift": 1.83, "range": [1.87, 1.78], "mult": "dq", "J": [13.8, 3.4], "integral": 1.2}, {"shift": 1.69, "range": [1.78, 1.59], "mult": "m", "J": [], "integral": 3.4}, {"shift": 1.52, "range": [1.59, 1.45], "mult": "dsept", "J": [9.3, 6.6], "integral": 0.9}, {"shift": 1.26, "range": [1.31, 1.20], "mult": "m", "J": [], "integral": 2.1}, {"shift": 1.08, "range": [1.13, 1.03], "mult": "ddd", "J": [14.1, 12.2, 2.5], "integral": 1.2}, {"shift": 0.88, "range": [1.01, 0.79], "mult": "m", "J": [], "integral": 13.1}]}
```