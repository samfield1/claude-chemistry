**Processed** (one pass, no touch-up call needed): FT with Mnova "Advised Processing", automatic phase (ph0 −1.6°, ph1 0.1°), full-auto Whittaker baseline, solvent referencing. 500 MHz, D2O.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-171248/spectrum.png`
Processed document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-171248/processed.mnova`

On the solvent check: the header says D2O and the missing HDO line at 4.79 is expected here — this is a water-presaturated acquisition (typical BMRB/metabolomics setup), so the residual is nulled rather than absent. I left the referencing as-is; there is no TMS line to argue with it. Note the axis is therefore only as good as the internal reference used at acquisition (DSS/TSP), ±0.01 ppm.

Caveats before you use the numbers:
- No structure was supplied, so integrals are Mnova's relative normalisation, not scaled to an H count. Give me the SMILES and I'll rescale.
- Some of Mnova's multiplet fits are not physical and I have relabelled them: 21.1 Hz (1.54) and 13.9 Hz (1.94) are not resolvable vicinal couplings in a freely rotating chain, and the "dqd" at 3.55 and "dd" at 1.04 are overlapped envelopes. Those are `m`.
- 3.33 (s, 0.5) is methanol; 1.26 (s, 8.9) is almost certainly an aliphatic chain/grease contaminant, not one proton environment. Both are flagged rather than deleted because without the structure I can't be sure 1.26 isn't yours.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (rel.) |
|---|---|---|---|---|
| 7.28 | 7.32–7.24 | m | – | 1.67 |
| 7.08 | 7.11–7.03 | m | – | 1.77 |
| 3.55 | 3.60–3.50 | m | – | 1.75 |
| 3.33 | 3.36–3.30 | s | – | 0.52 (MeOH) |
| 2.69 | 2.75–2.63 | m | – | 2.76 |
| 2.23 | 2.27–2.18 | dd | 13.3, 8.5 | 0.91 |
| 2.11 | 2.15–2.08 | dd | 11.9, 7.3 | 0.92 |
| 2.04 | 2.08–2.00 | dd | 11.9, 7.4 | 0.98 |
| 1.94 | 1.99–1.88 | m | – | 0.97 |
| 1.54 | 1.60–1.46 | m | – | 1.83 |
| 1.26 | 1.29–1.19 | s | – | 8.87 (chain/grease) |
| 1.04 | 1.08–0.97 | m (overlapped d, ~6.3) | 6.3 | 5.64 |
| 0.77 | 0.81–0.72 | d | 6.5 | 2.86 |

The pattern (two ~2H aromatic multiplets at 7.28/7.08, a CHO/CHN at 3.55, diastereotopic dd's near 2.0–2.2, and several methyl doublets) is consistent with a single chiral compound plus contaminants, but I am not assigning a structure from this alone.

```json
{"peaks": [{"shift": 7.28, "range": [7.32, 7.24], "mult": "m", "J": [], "integral": 1.67}, {"shift": 7.08, "range": [7.11, 7.03], "mult": "m", "J": [], "integral": 1.77}, {"shift": 3.55, "range": [3.60, 3.50], "mult": "m", "J": [], "integral": 1.75}, {"shift": 3.33, "range": [3.36, 3.30], "mult": "s", "J": [], "integral": 0.52}, {"shift": 2.69, "range": [2.75, 2.63], "mult": "m", "J": [], "integral": 2.76}, {"shift": 2.23, "range": [2.27, 2.18], "mult": "dd", "J": [13.3, 8.5], "integral": 0.91}, {"shift": 2.11, "range": [2.15, 2.08], "mult": "dd", "J": [11.9, 7.3], "integral": 0.92}, {"shift": 2.04, "range": [2.08, 2.00], "mult": "dd", "J": [11.9, 7.4], "integral": 0.98}, {"shift": 1.94, "range": [1.99, 1.88], "mult": "m", "J": [], "integral": 0.97}, {"shift": 1.54, "range": [1.60, 1.46], "mult": "m", "J": [], "integral": 1.83}, {"shift": 1.26, "range": [1.29, 1.19], "mult": "s", "J": [], "integral": 8.87}, {"shift": 1.04, "range": [1.08, 0.97], "mult": "m", "J": [6.3], "integral": 5.64}, {"shift": 0.77, "range": [0.81, 0.72], "mult": "d", "J": [6.5], "integral": 2.86}]}
```