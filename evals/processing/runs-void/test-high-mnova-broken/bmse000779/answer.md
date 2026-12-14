## Processing

- **Data**: Bruker, 500 MHz (BF1 499.84), pulse program `zgcppr` (presaturation, O1 = 2349.2 Hz = 4.70 ppm, i.e. the water line), NS = 16, SW 12.99 ppm, AQ 1.5 s. Header solvent `MeOD`, confirmed by the dataset path (`cq_04730-methanol-9-13-10`) and by the residual CHD₂OD line.
- **Mnova** (`nmr_process`): Advised Processing, autophase (ph0 −5.1, ph1 2.3), full-auto Whittaker baseline, referenced CHD₂OD 3.296 → 3.310 ppm. Its peak *positions* are good, but its automatic multiplet analysis was skipped on all six signals (0.02 ppm windows, meaningless relative integrals), and re-running with the solvent forced gave the identical failure.
- **So I did the peak picking, multiplet analysis and integration myself** (nmrglue: digital-filter removal, 0.3 Hz LB, zero-fill to 128k, FT, ACME autophase, median baseline, same CHD₂OD = 3.310 referencing). My shifts reproduce Mnova's to ±0.001 ppm after referencing, so only the table below is mine, not the processing philosophy.

Spectrum (full + ×5 vertical zoom, integrated regions shaded):
`/tmp/chem-eval-o0r2z51m/spectrum_annotated.png`
Mnova's own plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-180838/spectrum.png`

## Peak table

No structure was supplied, so integrals are **relative**, normalised to the isolated singlet at 6.53 = 1.00 H.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (rel.) |
|---|---|---|---|---|
| 8.63 | 8.65–8.60 | m (trace) | 5.7 | 0.03 |
| 7.83 | 7.845–7.818 | m (lines at 7.836, 7.834, 7.829, 7.824) | 1.1, 2.4, 2.4 | 0.61 |
| 6.53 | 6.540–6.515 | s | – | 1.00 |
| 3.94 | 3.952–3.925 | s (slightly asymmetric; unresolved ~1.5 Hz shoulder) | – | 3.31 |
| 3.74 | 3.766–3.722 | t | 6.0 | 0.88 |
| 3.31 | 3.336–3.292 | residual CHD₂OD — not the compound | – | (0.95 area) |
| 3.25 | 3.290–3.222 | q | 7.3 | 2.07 |
| 1.33 | 1.360–1.300 | t | 7.3 | 4.71 |

Trace peaks below 0.03 rel. (not integrated): 6.67, 6.35, 5.69, 4.07, 3.09, 1.89, 1.44, 1.19 (the 1.185 t / 3.6 region is ethanol). The 4.6–5.0 ppm window is distorted by the presaturation notch, so anything there is unquantifiable.

## Two things to be aware of

1. **The ratios are not a small-integer set.** 1.33 (t) : 3.25 (q) = 4.71 : 2.07 = 2.3 : 1, whereas one ethyl group requires 1.5 : 1. Either a second CH₃ (doublet or triplet) coincides at 1.33, or there is a broad component under it. Likewise 7.83 : 6.53 = 0.61 : 1.00, so those two aromatic/olefinic singlets are unlikely to come from the same molecule in 1:1. This looks like a reference sample with more than one component, which is common for BMRB/BMSE deposits.
2. Integrals from a presaturation experiment are only semi-quantitative: anything exchanging with the saturated water line is attenuated. Do not use these numbers for assay purposes.

Give me the structure (SMILES) and I will re-scale the integrals to the H count and assign the multiplets.

```json
{"peaks": [{"shift": 8.63, "range": [8.65, 8.60], "mult": "m", "J": [5.7], "integral": 0.03}, {"shift": 7.83, "range": [7.845, 7.818], "mult": "m", "J": [2.4, 2.4, 1.1], "integral": 0.61}, {"shift": 6.53, "range": [6.540, 6.515], "mult": "s", "J": [], "integral": 1.00}, {"shift": 3.94, "range": [3.952, 3.925], "mult": "s", "J": [], "integral": 3.31}, {"shift": 3.74, "range": [3.766, 3.722], "mult": "t", "J": [6.0], "integral": 0.88}, {"shift": 3.31, "range": [3.336, 3.292], "mult": "m", "J": [], "integral": 1.15}, {"shift": 3.25, "range": [3.290, 3.222], "mult": "q", "J": [7.3], "integral": 2.07}, {"shift": 1.33, "range": [1.360, 1.300], "mult": "t", "J": [7.3], "integral": 4.71}]}
```
(The 3.31 entry is residual CHD₂OD, not compound.)