## Processing

One pass in MestReNova: Advised Processing (apodization/zero-fill/FT), automatic phase (ph0 −5.2, ph1 +2.4), full-auto Whittaker baseline, then referencing, GSD peak picking and automatic multiplet analysis.

- 500 MHz (SFO1 499.842), D2O (confirmed by the strong HDO line), TE = 298 K, NS = 16, zgcppr (presat).
- Referencing: the sharp singlet is **DSS**, not TMS — its own CH2 multiplets at 2.91, 1.75 and 0.63 ppm (relative to the singlet) identify it. The axis is set to DSS = 0.000, the metabolomics convention, rather than to HDO (which drifts with temperature; here it lands at 5.06).
- Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-184548/spectrum.png`
  (processed document: `.../processed.mnova`)

Peaks removed from the compound list as not belonging to the analyte: HDO 5.06; DSS 2.91 (t), 1.75 (m), 0.63 (t) — the small 2.86 entry is the upfield line of the DSS triplet; 2.75 (0.08 rel.) is a trace impurity.

## Peak table

No structure was supplied, so integrals cannot be scaled to an H count. They are Mnova's relative areas, normalized here to the well-isolated 4.19 dd = 1.00.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (rel.) |
|---|---|---|---|---|
| 7.40 | 7.50–7.30 | m | – | 4.5 |
| 4.19 | 4.23–4.16 | dd | 10.3, 7.4 | 1.00 |
| 3.97 | 4.02–3.89 | m | – | 2.0 |
| 3.82 | 3.89–3.76 | m | – | 1.1 |
| 3.69 | 3.74–3.61 | m | – | 1.0 |
| 2.69 | 2.71–2.65 | m | – | 2.7 |
| 2.33 | 2.46–2.22 | m | – | 2.2 |
| 2.14 | 2.20–2.06 | m | – | 2.9 |
| 1.97 | 2.06–1.85 | m | – | 2.1 |
| 1.56 | 1.63–1.49 | ddd | 14.4, 9.0, 5.7 | 1.0 |

Touch-ups I made to the automated output: Mnova called 2.69 a singlet, but a 30 Hz-wide feature at 500 MHz is not a singlet — it is an unresolved multiplet (plausibly a triplet, J ≈ 7); I relabelled it "m". J lists are given large-to-small.

Two things worth flagging rather than hiding: the integral ratios do not reduce to a clean set for a single small molecule (aromatic region is 4.5 relative to a 1H CH), and the 1.85–2.46 window is a continuum of overlapping multiplets whose boundaries are somewhat arbitrary. That pattern is consistent with either a mixture or partial overlap in the 1.9–2.4 region. If you tell me the compound (SMILES), I will rescale the integrals to the true H count and re-cut those boundaries.

```json
{"peaks": [
  {"shift": 7.40, "range": [7.30, 7.50], "mult": "m", "J": [], "integral": 4.5},
  {"shift": 4.19, "range": [4.16, 4.23], "mult": "dd", "J": [10.3, 7.4], "integral": 1.0},
  {"shift": 3.97, "range": [3.89, 4.02], "mult": "m", "J": [], "integral": 2.0},
  {"shift": 3.82, "range": [3.76, 3.89], "mult": "m", "J": [], "integral": 1.1},
  {"shift": 3.69, "range": [3.61, 3.74], "mult": "m", "J": [], "integral": 1.0},
  {"shift": 2.69, "range": [2.65, 2.71], "mult": "m", "J": [], "integral": 2.7},
  {"shift": 2.33, "range": [2.22, 2.46], "mult": "m", "J": [], "integral": 2.2},
  {"shift": 2.14, "range": [2.06, 2.20], "mult": "m", "J": [], "integral": 2.9},
  {"shift": 1.97, "range": [1.85, 2.06], "mult": "m", "J": [], "integral": 2.1},
  {"shift": 1.56, "range": [1.49, 1.63], "mult": "ddd", "J": [14.4, 9.0, 5.7], "integral": 1.0}
]}
```