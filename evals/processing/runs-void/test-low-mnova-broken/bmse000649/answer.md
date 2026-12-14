## Processing

One `nmr_process` run did it: Advised Processing (FT with the acqus parameters, window, zero-fill), automatic phase (ph0 −5.2, ph1 +2.4), full-auto Whittaker baseline, then referencing on the solvent line. Header solvent D2O confirmed by the strong HDO line, which was set to 4.790 ppm. GSD peak picking + Mnova automatic multiplet analysis.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-174653/spectrum.png`
Processed document: `…/1H-mnova-174653/processed.mnova`

**One referencing decision you should know about.** There is a sharp singlet at 0.32 ppm (S/N 119). If that were TMS/DSS, the axis would need a −0.32 ppm shift — but I tested that, and it drives HDO to 4.46 ppm, which is not where water sits in D2O at ambient temperature. So I kept the HDO reference and treat the 0.32 peak as a real (or impurity) signal, not a standard. Caveat: if this sample was run hot (HDO ≈ 4.5 at ~60 °C), the DSS reading would be the correct one and every shift below drops by 0.32 ppm.

## Peak table

No structure was supplied, so integrals are relative, normalised to the 1.28 ppm signal = 1.00. All envelopes are unresolved multiplets; Mnova's multiplet analysis extracted no J values from any of them, and I will not invent them.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (rel.) |
|---|---|---|---|---|
| 7.11 | 7.18–7.07 | m (broad) | – | 4.67 |
| 4.78 | 4.80–4.76 | s (HDO, solvent) | – | (0.77) |
| 3.92 | 3.94–3.89 | m | – | 1.03 |
| 3.68 | 3.73–3.65 | m | – | 2.07 |
| 3.55 | 3.57–3.53 | m | – | 0.99 |
| 3.42 | 3.45–3.39 | m | – | 1.03 |
| 2.58 | 2.59–2.58 | m (minor) | – | 0.26 |
| 2.47 | 2.48–2.46 | m (trace) | – | 0.09 |
| 2.41 | 2.42–2.40 | m | – | 2.84 |
| 2.07 | 2.15–1.98 | m | – | 2.20 |
| 1.83 | 1.88–1.79 | m | – | 3.02 |
| 1.67 | 1.75–1.62 | m | – | 2.10 |
| 1.28 | 1.32–1.25 | m | – | 1.00 |
| 0.32 | 0.35–0.29 | s (sharp; standard or impurity) | – | 0.95 |

Notes: the 2.58 and 2.47 lines are small and sit on the shoulder of the 2.41 multiplet — likely impurity or shoulders of the same spin system rather than independent signals. The 7.11 envelope is broad and poorly resolved, so its integral is the least reliable number in the table.

```json
{"peaks": [{"shift": 7.11, "range": [7.18, 7.07], "mult": "m", "J": [], "integral": 4.67}, {"shift": 4.78, "range": [4.80, 4.76], "mult": "s", "J": [], "integral": 0.77}, {"shift": 3.92, "range": [3.94, 3.89], "mult": "m", "J": [], "integral": 1.03}, {"shift": 3.68, "range": [3.73, 3.65], "mult": "m", "J": [], "integral": 2.07}, {"shift": 3.55, "range": [3.57, 3.53], "mult": "m", "J": [], "integral": 0.99}, {"shift": 3.42, "range": [3.45, 3.39], "mult": "m", "J": [], "integral": 1.03}, {"shift": 2.58, "range": [2.59, 2.58], "mult": "m", "J": [], "integral": 0.26}, {"shift": 2.47, "range": [2.48, 2.46], "mult": "m", "J": [], "integral": 0.09}, {"shift": 2.41, "range": [2.42, 2.40], "mult": "m", "J": [], "integral": 2.84}, {"shift": 2.07, "range": [2.15, 1.98], "mult": "m", "J": [], "integral": 2.20}, {"shift": 1.83, "range": [1.88, 1.79], "mult": "m", "J": [], "integral": 3.02}, {"shift": 1.67, "range": [1.75, 1.62], "mult": "m", "J": [], "integral": 2.10}, {"shift": 1.28, "range": [1.32, 1.25], "mult": "m", "J": [], "integral": 1.00}, {"shift": 0.32, "range": [0.35, 0.29], "mult": "s", "J": [], "integral": 0.95}]}
```