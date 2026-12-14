Processed (one pass, no corrections needed): FT with Mnova Advised Processing, automatic phase (ph0 −5.1°, ph1 +2.3°), full-auto Whittaker baseline, referenced on the methanol-d4 residual line (3.296 → 3.310 ppm). 500 MHz, MeOD.

Spectrum plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-185318/spectrum.png`
Processed document: `.../1H-mnova-185318/processed.mnova`

(Ignore the ethane drawing above — a mis-fired tool call, not part of the analysis.)

Peak table (integrals are relative; no structure was given, so they are not scaled to an H count. The 3.37–3.19 multiplet overlaps the CD3OD residual quintet at 3.31, so its 6.38 is inflated and not a reliable compound integral.)

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (rel.) |
|---|---|---|---|---|
| 7.83 | 7.87–7.80 | m (q-like, fine coupling) | ~1.9 | 0.6 |
| 6.53 | 6.55–6.51 | s | – | 0.9 |
| 3.94 | 3.98–3.91 | d (fine) | 1.7 | 2.8 |
| 3.74 | 3.78–3.68 | t | 6.1 (plus 1.6 fine) | 1.9 |
| 3.27 | 3.37–3.19 | m (+ solvent CD3OD 3.31) | – | 6.4 |
| 1.33 | 1.37–1.28 | t | 7.3 | 5.4 |

Notes: the 7.83 "q" with J ≈ 1.9 Hz is small-coupling fine structure, likely an olefinic/heteroaromatic H; the 1.33 t (7.3 Hz) pairs with a CH2 quartet hidden under the 3.19–3.37 envelope. Solvent residual (3.31) and HDO (~4.8, suppressed/not picked) are not compound peaks.

```json
{"peaks": [
  {"shift": 7.831, "range": [7.80, 7.87], "mult": "m", "J": [1.9], "integral": 0.58},
  {"shift": 6.526, "range": [6.51, 6.55], "mult": "s", "J": [], "integral": 0.85},
  {"shift": 3.936, "range": [3.91, 3.98], "mult": "d", "J": [1.7], "integral": 2.80},
  {"shift": 3.741, "range": [3.68, 3.78], "mult": "t", "J": [6.1], "integral": 1.90},
  {"shift": 3.273, "range": [3.19, 3.37], "mult": "m", "J": [], "integral": 6.38},
  {"shift": 1.329, "range": [1.28, 1.37], "mult": "t", "J": [7.3], "integral": 5.42}
]}
```