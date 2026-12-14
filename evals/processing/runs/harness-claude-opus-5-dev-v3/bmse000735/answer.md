## Processing

One pass in MestReNova (Advised Processing → auto phase → full-auto Whittaker baseline → reference), then GSD peak picking and automatic multiplet analysis.

- 500 MHz, solvent **CD3OD** (confirmed by the residual CHD2 line at 3.31 and the exchangeable CD3O**H**/HDO line at ~4.89)
- Phase: ph0 −1.3, ph1 0.9 (automatic); baseline: Whittaker, automatic
- Referencing: Mnova first set the solvent line to 3.310. A very intense sharp singlet sits at 0.022 ppm — too far from silicone grease in CD3OD (0.10) to be grease, so it is **TMS**. I re-referenced TMS to 0.000, which shifts the axis −0.022 ppm. The two references disagree by 0.022 ppm (11 Hz); the table below is the TMS-referenced one, so every shift is 0.02 lower than the solvent-referenced version.

Spectrum (plot): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-163554/spectrum.png`
Processed document: `.../1H-mnova-163554/processed.mnova` (carries Mnova's solvent reference, not the −0.022 re-reference)

## Peak table

No structure was supplied, so integrals are relative. I anchored them to the two 3H methyl singlets (0.96, 0.77); on that scale the compound protons sum to ≈ 29–31 H.

| δ (ppm) | Range (ppm) | Mult. | J (Hz) | Integral (H) |
|---|---|---|---|---|
| 5.89 | 5.91–5.86 | d (br) | 1.9 | 0.8 |
| 4.96 | 5.00–4.92 | m — unreliable, see note | — | ~1.1 |
| 4.03 | 4.06–4.00 | m (narrow, quintet-like) | ≈ 3 | 1.0 |
| 3.37 | 3.40–3.34 | dd | 11.9, 4.2 | 1.0 |
| 2.13 | 2.19–2.06 | m | — | 1.0 |
| 1.92 | 2.01–1.84 | m | — | 4.1 |
| 1.74 | 1.81–1.67 | m | — | 4.1 |
| 1.61 | 1.67–1.56 | m | — | 3.1 |
| 1.49 | 1.55–1.44 | m | — | 3.1 |
| 1.28 | 1.36–1.18 | m | — | 4.1 |
| 0.96 | 0.97–0.94 | s | — | 3.0 |
| 0.77 | 0.78–0.75 | s | — | 3.0 |

Not compound peaks: 4.89 (CD3O**H**/HDO, exchangeable), 3.31 (CHD2OD), 0.00 (TMS).

Changes I made to Mnova's automatic output:
- **4.96**: Mnova called this "dd, J = 1.8, 18.4". An 18.4 Hz splitting here has no sensible origin and the region sits on the shoulder of the methanol OH/HDO line at 4.89. Treat the multiplicity and the integral as unreliable; it is most likely one olefinic/anomeric-type H partly buried under the exchangeable signal. Re-run with a presaturation or in a different solvent if this proton matters.
- **4.03**: "p, J = 2.8" is an artefact of fitting a narrow multiplet; it is a CH with only small couplings (W½ ≈ 8 Hz), i.e. an equatorial CH–O. Reported as a narrow m.
- **1.61 and 1.49**: Mnova fitted "ddt" and "qt" to 3H envelopes. Those J values are meaningless at this overlap; both are m.
- **3.37**: the dd (11.9, 4.2) is a real pattern — one large anti and one gauche coupling. It may be the resolved part of a ddd with a third small coupling hidden in the linewidth.
- Integrals rescaled from Mnova's normalisation to the 3H methyl anchor and rounded.

The 0.8 H for the 5.89 doublet and the systematic ~3.1/4.1 values reflect the overlap of the 1.2–2.2 envelope; manual region-by-region integration on the open document would tighten these, but the pattern (2 × 3H singlets, 2 × CH–O, 1 olefinic, ~16–18 H of aliphatic envelope) is unambiguous.

```json
{"peaks": [{"shift": 5.89, "range": [5.91, 5.86], "mult": "d", "J": [1.9], "integral": 0.8}, {"shift": 4.96, "range": [5.00, 4.92], "mult": "m", "J": [], "integral": 1.1}, {"shift": 4.03, "range": [4.06, 4.00], "mult": "m", "J": [], "integral": 1.0}, {"shift": 3.37, "range": [3.40, 3.34], "mult": "dd", "J": [11.9, 4.2], "integral": 1.0}, {"shift": 2.13, "range": [2.19, 2.06], "mult": "m", "J": [], "integral": 1.0}, {"shift": 1.92, "range": [2.01, 1.84], "mult": "m", "J": [], "integral": 4.1}, {"shift": 1.74, "range": [1.81, 1.67], "mult": "m", "J": [], "integral": 4.1}, {"shift": 1.61, "range": [1.67, 1.56], "mult": "m", "J": [], "integral": 3.1}, {"shift": 1.49, "range": [1.55, 1.44], "mult": "m", "J": [], "integral": 3.1}, {"shift": 1.28, "range": [1.36, 1.18], "mult": "m", "J": [], "integral": 4.1}, {"shift": 0.96, "range": [0.97, 0.94], "mult": "s", "J": [], "integral": 3.0}, {"shift": 0.77, "range": [0.78, 0.75], "mult": "s", "J": [], "integral": 3.0}]}
```