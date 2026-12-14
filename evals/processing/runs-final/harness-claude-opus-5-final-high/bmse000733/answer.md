## Processing

One pass in MestReNova on `./bmse000733/1H`: Advised Processing (window + FT + zero-fill), automatic phase (ph0 −10.0, ph1 +8.7), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis. 500 MHz, D2O.

Spectrum (plot): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-201837/spectrum.png`
Processed document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-201837/processed.mnova`

**Referencing.** The header solvent (D2O) is confirmed by the residual HDO line. Rather than referencing to HDO (which drifts with temperature), the axis is set on the internal standard: a sharp singlet with S/N 1788 whose satellite CH2 multiplets at 2.91/1.75/0.63 ppm identify it as DSS, so that singlet was set to 0.000 ppm (+0.125 ppm applied to the axis and all tables). The 1.75–1.76 line and the residual at 0.00 are DSS, not compound, and are excluded below.

**Caveats you should read before using the table.** No structure was supplied and there is no title file in the dataset, so integrals are relative (Mnova normalisation), not scaled to an H count. The spectrum is a crowded aliphatic envelope (0.8–2.3 ppm) plus two oxymethine-type signals at 4.01 and 3.63; in that envelope most of the "d"/"t" labels GSD produced are deconvolution artefacts of overlapped multiplets, so I have relabelled them `m` and quoted the apparent splitting in parentheses. I also merged Mnova's slivers at 3.55 into 3.63 and at 1.88 into 1.96. The 1.71 multiplet overlaps the DSS CH2 line at 1.76, so its integral is inflated.

## Peak table

| δ (ppm) | Range (ppm) | Mult. | J (Hz) | Integral (rel.) |
|---|---|---|---|---|
| 4.01 | 4.06–3.94 | br s | – | 0.74 |
| 3.63 | 3.67–3.53 | m | – | 0.70 |
| 2.54 | 2.57–2.48 | m (app d, ~8.8) | – | 0.58 |
| 2.17 | 2.30–2.04 | m | – | 3.58 |
| 1.96 | 2.04–1.83 | m | – | 2.44 |
| 1.71 | 1.75–1.64 | m | – | 3.11 (overlaps DSS 1.76) |
| 1.59 | 1.64–1.54 | m (app d, ~11.0) | – | 1.74 |
| 1.47 | 1.54–1.39 | m | – | 3.50 |
| 1.35 | 1.39–1.26 | m (app t, ~10.2) | – | 1.57 |
| 1.15 | 1.21–1.12 | m | – | 0.24 |
| 1.08 | 1.12–1.03 | m | – | 1.34 |
| 1.01 | 1.03–0.95 | d | 5.4 | 2.22 |
| 0.90 | 0.95–0.87 | m | – | 0.87 |
| 0.86 | 0.87–0.84 | s | – | 1.66 |
| 0.80 | 0.84–0.78 | m (app d, ~8.4) | – | 1.75 |

Removed as non-compound: 1.76 (DSS CH2) and the residual line at 0.000 (DSS SiMe3, the reference).

Two signals are worth trusting as genuine multiplets: the 1.01 doublet (J = 5.4 Hz, methyl on a methine) and the 0.86 singlet (quaternary methyl). The 0.80 "doublet" at 8.4 Hz is too wide for a CH3–CH coupling and is more likely a second methyl singlet overlapping a ring proton; resolving that needs a COSY/HSQC or a higher-field spectrum, not reprocessing.

```json
{"peaks": [
  {"shift": 4.01, "range": [3.94, 4.06], "mult": "br s", "J": [], "integral": 0.74},
  {"shift": 3.63, "range": [3.53, 3.67], "mult": "m", "J": [], "integral": 0.70},
  {"shift": 2.54, "range": [2.48, 2.57], "mult": "m", "J": [], "integral": 0.58},
  {"shift": 2.17, "range": [2.04, 2.30], "mult": "m", "J": [], "integral": 3.58},
  {"shift": 1.96, "range": [1.83, 2.04], "mult": "m", "J": [], "integral": 2.44},
  {"shift": 1.71, "range": [1.64, 1.75], "mult": "m", "J": [], "integral": 3.11},
  {"shift": 1.59, "range": [1.54, 1.64], "mult": "m", "J": [], "integral": 1.74},
  {"shift": 1.47, "range": [1.39, 1.54], "mult": "m", "J": [], "integral": 3.50},
  {"shift": 1.35, "range": [1.26, 1.39], "mult": "m", "J": [], "integral": 1.57},
  {"shift": 1.15, "range": [1.12, 1.21], "mult": "m", "J": [], "integral": 0.24},
  {"shift": 1.08, "range": [1.03, 1.12], "mult": "m", "J": [], "integral": 1.34},
  {"shift": 1.01, "range": [0.95, 1.03], "mult": "d", "J": [5.4], "integral": 2.22},
  {"shift": 0.90, "range": [0.87, 0.95], "mult": "m", "J": [], "integral": 0.87},
  {"shift": 0.86, "range": [0.84, 0.87], "mult": "s", "J": [], "integral": 1.66},
  {"shift": 0.80, "range": [0.78, 0.84], "mult": "m", "J": [], "integral": 1.75}
]}
```