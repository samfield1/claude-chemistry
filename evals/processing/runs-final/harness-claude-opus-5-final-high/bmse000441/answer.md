## Processing

One pass in MestReNova on `./bmse000441/1H`: Advised Processing (exponential apodisation, zero-fill, FT), automatic phase (ph0 0.9°, ph1 0.1°), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis.

Spectrum (500 MHz, D₂O): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-191607/spectrum.png`
Processed document: `…/1H-mnova-191607/processed.mnova`

Two checks needed a decision, both resolved from the raw data rather than the header:

- **Referencing.** Mnova first referenced on the HDO line (4.628 → 4.790). HDO drifts with temperature, so I re-referenced on the sharp standard line instead (0.050 → 0.000, a −0.050 ppm shift). That line is **DSS**, not TMS: the companion multiplets at 0.60, 1.75 and 2.91 ppm (0.03–0.05 H each) are the DSS propylsulfonate CH₂ groups. This is the BMRB aqueous standard, so 0.00 is the right anchor.
- **Solvent.** The automated check claimed CDCl₃ (singlet at 7.25 with "satellites", J 209 Hz). That is a false positive: the pulse program is `zgpr` (water presaturation), TE 300 K, and a presaturation-notched HDO line sits at 4.74. The lines at 7.41/7.43 and 7.11 are the ¹³C satellites of the 7.26 doublet (¹J_CH ≈ 158 Hz), not CHCl₃. Solvent is D₂O, as the header says.

Mnova labelled both aromatic signals "m" with no J, so I measured the line spacings on the transformed data: 8.75 and 8.65 Hz for the strong line pairs, with weak inner lines (4.5 Hz) and outer lines — a near-first-order AA'BB', correctly written as two doublets.

## Peak table

1H NMR (500 MHz, D₂O, DSS = 0.00 ppm, water presaturation)

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 7.264 | 7.30–7.23 | d (AA'BB') | 8.7 | 2.00 |
| 6.905 | 6.94–6.87 | d (AA'BB') | 8.7 | 2.00 |
| 3.818 | 3.84–3.79 | s | – | 3.00 |

Not compound: 4.74 (residual HDO, presaturated, area 0.7 H and not quantitative); 0.00 (s), 0.60, 1.75, 2.91 (DSS internal standard).

Notes on the integrals: raw areas relative to the 3.818 singlet = 3.00 H are 2.32 and 2.09 for the two aromatic signals. The 7.26 region runs ~10–15% high because its ¹³C satellites and some broad underlying intensity fall inside the window; the two aromatic signals are a 2H/2H pair. Trace lines at 3.95, 7.78 and 7.87 are each ≤0.05 H (impurities), left out of the table.

Inferred, not verified: a 2H+2H AA'BB' with J = 8.7 Hz plus a 3H singlet at 3.82 is a para-disubstituted benzene bearing an aryl methyl ether; 7 H accounted for, with no other aliphatic resonance. I did not attempt to pin the compound identity, and nothing in the FID establishes it.

```json
{"peaks": [{"shift": 7.264, "range": [7.23, 7.30], "mult": "d", "J": [8.7], "integral": 2.0}, {"shift": 6.905, "range": [6.87, 6.94], "mult": "d", "J": [8.7], "integral": 2.0}, {"shift": 3.818, "range": [3.79, 3.84], "mult": "s", "J": [], "integral": 3.0}]}
```