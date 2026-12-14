## Processing

One pass in MestReNova (Advised Processing → FT, automatic phase (ph0 1.5, ph1 3.0), full-auto Whittaker baseline, GSD peak picking + automatic multiplets), then I checked the result against an independent transform of the same FID.

**Spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-211042/spectrum.png`
Processed document (openable in Mnova): `…/1H-mnova-211042/processed.mnova`

Acquisition from `acqus`: 499.84 MHz, `zgcppr` (presaturation at O1 = 4.750 ppm), NS 16, TD 32768, 298 K, header solvent DMSO.

**Two checks I had to settle before reading the table**

- *Referencing.* Mnova referenced on the solvent (2.509 → 2.500) and then on a line at −0.008 (TMS, S/N 94). The two agree to 0.008 ppm, so the axis is sound. Final axis is TMS = 0.000; it sits 0.008 ppm above the DMSO-referenced axis.
- *Solvent.* Mnova's automatic check claimed CDCl₃ (a line at 7.225 with 209 Hz "satellites"). I rejected that. My own transform shows a clean 1:2:3:2:1 quintet at 2.500 ppm with 1.8 Hz spacing — residual CD₃S(O)CD₂H — and the integral over 7.15–7.31 ppm is zero (no line there above 0.1% of the tallest peak). The header is right: **DMSO-d6**, and 3.37 ppm is water (sharp, FWHM 1.7 Hz), exactly where water sits in DMSO-d6. The 7.225 "CDCl₃ + satellites" is a GSD fit to noise, at most a trace of CHCl₃.

No structure was supplied, so integrals are relative (normalised as Mnova did, with the one-proton aromatic/NH lines ≈ 1).

## Peak table

| δ (ppm) | range (ppm) | mult | J (Hz) | integral | comment |
|---|---|---|---|---|---|
| 8.19 | 8.25–8.14 | br s | – | 0.91 | sharp line (FWHM ~2 Hz) on a broad rolling hump that runs to 8.4 |
| 8.08 | 8.14–8.03 | s | – | 1.10 | sharpest downfield line (FWHM 5.9 Hz) |
| 7.76 | 7.82–7.69 | br s | – | 1.04 | broad (exchangeable) |
| 5.53 | 5.62–5.47 | t (br) | ~6 | 1.51 | 15 Hz wide; triplet not resolved — see note |
| 4.11 | 4.18–4.05 | m | – | 0.55 | several unresolved lines, 4.06–4.13 |
| 3.79 | 3.86–3.71 | d | 4.9 | 3.19 | two equal lines, Δ = 4.90 Hz; broad underlying component |
| 3.37 | 3.45–3.28 | br s | – | 2.31 | **H₂O** |
| 2.50 | 2.55–2.46 | quint | 1.8 | 0.68 | **DMSO-d6** residual |
| 1.67 | 1.75–1.61 | s | – | 4.37 | tallest peak in the spectrum, sharp (FWHM 3.2 Hz) |
| 1.55 | 1.61–1.45 | br m | – | 0.29 | broad, low feature |

Touch-ups I made to Mnova's automatic output: 4.11 relabelled s → m; 1.67 relabelled "d, J 1.3" → s (my line list has a single line at 1.658, the 1.3 Hz "splitting" is a GSD artefact); the 3.35 and 2.51 entries Mnova's multiplet analysis skipped are merged into the water and DMSO lines; 3.79 J corrected from 5.8 to the measured 4.9 Hz.

Not quantified, left out of the table: TMS at 0.00; acetic acid 1.91 (s); ethanol 1.06 (t, J 7.1) with its CH₂ at 3.44 under the water; methanol 3.16 (s); all ≲0.1 H equivalent.

Note on the 5.53 line: Mnova fits a triplet with J = 6.6 Hz, but in my transform it is a 15 Hz-wide hump with no resolved components. If it is the exchange partner of the 3.79 doublet (a CH₂ next to OH or NH), reciprocity requires J ≈ 4.9 Hz for both. Treat 5.53 as a broadened triplet, J 5–6.6 Hz, rather than a measured coupling.

```json
{"peaks": [
  {"shift": 8.19, "range": [8.25, 8.14], "mult": "br s", "J": [], "integral": 0.91},
  {"shift": 8.08, "range": [8.14, 8.03], "mult": "s", "J": [], "integral": 1.10},
  {"shift": 7.76, "range": [7.82, 7.69], "mult": "br s", "J": [], "integral": 1.04},
  {"shift": 5.53, "range": [5.62, 5.47], "mult": "t", "J": [6.0], "integral": 1.51},
  {"shift": 4.11, "range": [4.18, 4.05], "mult": "m", "J": [], "integral": 0.55},
  {"shift": 3.79, "range": [3.86, 3.71], "mult": "d", "J": [4.9], "integral": 3.19},
  {"shift": 3.37, "range": [3.45, 3.28], "mult": "br s", "J": [], "integral": 2.31},
  {"shift": 2.50, "range": [2.55, 2.46], "mult": "quint", "J": [1.8], "integral": 0.68},
  {"shift": 1.67, "range": [1.75, 1.61], "mult": "s", "J": [], "integral": 4.37},
  {"shift": 1.55, "range": [1.61, 1.45], "mult": "br m", "J": [], "integral": 0.29}
]}
```