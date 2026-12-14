## Processing

One pass in MestReNova (Advised Processing → autophase → Whittaker baseline → reference), then GSD peak picking and automatic multiplet analysis. 500 MHz (SFO1 499.8424), 32 scans, 32 K points, SW 16.03 ppm, 298 K.

Spectrum (final, referenced axis): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-212339/spectrum.png`
Mnova document: `.../1H-mnova-212339/processed.mnova`

Two judgement calls, both away from what the automation first said:

- **Solvent is not CDCl3.** The header says CDCl3, but PULPROG is `zgcppr` with O1 = 2349.25 Hz = 4.700 ppm — composite-pulse presaturation sitting on the water line, and no 4.79 ppm HDO line survives in the spectrum. This is an aqueous (D2O) sample, so I reprocessed as D2O.
- **Reference is the silyl standard, not the 7.51 line.** The first pass flagged 7.51 ppm as residual CHCl3 because it carries ¹³C satellites at ±104.5 Hz (¹J_CH ≈ 209 Hz) and wanted a −0.25 ppm shift. I rejected it: chloroform has no business in a water-presaturated sample, and that correction would put the very intense sharp singlet (S/N 5×10⁴) at −0.25 ppm. Axis is set on that singlet at 0.000 ppm (DSS/TSP/TMS-type internal standard, as is standard for BMRB-style aqueous reference samples). Imidazole H2 has ¹J_CH ≈ 209 Hz as well, and the 7.51/7.27 pair fits imidazole, the usual pH standard in such samples — that assignment is my inference, not verified.

## Peak table

Integrals are relative (Mnova normalisation) — no structure was given, so they are not scaled to an H count. Pass me the SMILES and I'll rescale.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (rel.) | note |
|---|---|---|---|---|---|
| 7.510 | 7.58–7.48 | d | 0.8 | 1.31 | ¹³C satellites ±104.5 Hz (¹J_CH ≈ 209); likely imidazole H2 |
| 7.271 | 7.29–7.25 | s (br) | – | 0.70 | likely imidazole H4/H5 |
| 4.010 | 4.10–3.94 | m | – | 9.25 | several overlapping lines; 0.7 ppm from the presat notch |
| 3.573 | 3.64–3.55 | s | – | 5.24 | region 45 Hz wide — unresolved multiplet rather than a true singlet |
| 2.506 | 2.59–2.47 | t | 7.0 | 3.75 | reciprocal with the 1.66 multiplet |
| 2.147 | 2.21–2.12 | s | – | 4.66 | CH₃-type singlet with a shoulder |
| 1.658 | 1.78–1.59 | m | ~7 | 10.31 | may include the standard's CH₂ if DSS |
| 0.000 | 0.01–−0.01 | s | – | 1.21 | internal standard (Si(CH₃)₃), reference line |

Caveats worth knowing before you use the numbers: anything within ~0.3 ppm of 4.70 is attenuated by presaturation (nothing in this list is, but the 4.10–3.94 envelope is the closest); the 0.8 Hz "doublet" at 7.51 is at the edge of what GSD can call from this linewidth; and 3.57 / 2.15 are labelled singlets by Mnova over integration windows too wide for a singlet, so check them in the document if the fine structure matters.

```json
{"peaks": [{"shift": 7.510, "range": [7.48, 7.58], "mult": "d", "J": [0.8], "integral": 1.31}, {"shift": 7.271, "range": [7.25, 7.29], "mult": "s", "J": [], "integral": 0.70}, {"shift": 4.010, "range": [3.94, 4.10], "mult": "m", "J": [], "integral": 9.25}, {"shift": 3.573, "range": [3.55, 3.64], "mult": "s", "J": [], "integral": 5.24}, {"shift": 2.506, "range": [2.47, 2.59], "mult": "t", "J": [7.0], "integral": 3.75}, {"shift": 2.147, "range": [2.12, 2.21], "mult": "s", "J": [], "integral": 4.66}, {"shift": 1.658, "range": [1.59, 1.78], "mult": "m", "J": [], "integral": 10.31}, {"shift": 0.000, "range": [-0.01, 0.01], "mult": "s", "J": [], "integral": 1.21}]}
```