Processed: FT with Advised Processing, autophase (ph0 −1.4, ph1 +0.9), full-auto Whittaker baseline, GSD peak picking + automatic multiplets. 500 MHz, CDCl3.

Referencing: TMS is present as a sharp internal standard (S/N ~58000). TMS and the residual CHCl3 line disagree by 0.035 ppm in this dataset; I kept the **TMS = 0.000** axis (first pass), which puts residual CHCl3 at 7.225. The alternative (CHCl3 = 7.26) pushes TMS to +0.035, which is not credible for an added standard. Spectrum plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-183837/spectrum.png`.

No structure was given, so integrals are relative, normalised so that the smallest clean one-proton multiplet (2.47) = 1.00.

| δ (ppm) | range | mult | J (Hz) | int (rel. H) |
|---|---|---|---|---|
| 7.36 | 7.42–7.30 | m | – | 3.8 |
| 7.24 | 7.28–7.19 | m | – | 0.9 (overlaps residual CHCl3 at 7.225) |
| 3.72 | 3.79–3.66 | m | – | 2.0 |
| 3.20 | 3.27–3.16 | m | – | 1.1 |
| 3.11 | 3.16–3.04 | br s | – | 1.2 |
| 2.79 | 2.85–2.73 | dq | 11.2, 7.8 | 1.0 |
| 2.63 | 2.72–2.54 | m | – | 3.1 |
| 2.47 | 2.52–2.43 | ddd | 13.3, 10.3, 5.1 | 1.0 |
| 2.16 | 2.23–2.08 | m (dddd) | 15.9, 11.1, 8.8, 4.2 | 2.0 |
| 2.00 | 2.06–1.93 | m | – | 3.0 |
| 1.78 | 1.82–1.72 | dq | 12.4, 3.0 | 1.0 |
| 1.63 | 1.70–1.54 | m | ~12, 6 | 3.0 |
| 1.34 | 1.39–1.30 | m | – | 1.0 |
| 1.08 | 1.27–0.90 | m | – | 5.2 |

Notes on the automated table I changed: the 7.288 and 0.13 entries are noise/satellite artefacts and the 0.00 singlet is TMS — all dropped. The 3.11 signal is labelled "s" by Mnova but is a broad unresolved envelope, not a clean singlet. The 1.63 "ddt" and 2.16 "dddd" J sets come from overlapping multiplets; treat them as m with the listed couplings approximate. Total non-aromatic integral ≈ 25 H, aromatic ≈ 5 H, consistent with a monosubstituted phenyl plus an aliphatic framework, but without a formula I will not assign.

```json
{"peaks": [
 {"shift": 7.36, "range": [7.30, 7.42], "mult": "m", "J": [], "integral": 3.8},
 {"shift": 7.24, "range": [7.19, 7.28], "mult": "m", "J": [], "integral": 0.9},
 {"shift": 3.72, "range": [3.66, 3.79], "mult": "m", "J": [], "integral": 2.0},
 {"shift": 3.20, "range": [3.16, 3.27], "mult": "m", "J": [], "integral": 1.1},
 {"shift": 3.11, "range": [3.04, 3.16], "mult": "br s", "J": [], "integral": 1.2},
 {"shift": 2.79, "range": [2.73, 2.85], "mult": "dq", "J": [11.2, 7.8], "integral": 1.0},
 {"shift": 2.63, "range": [2.54, 2.72], "mult": "m", "J": [], "integral": 3.1},
 {"shift": 2.47, "range": [2.43, 2.52], "mult": "ddd", "J": [13.3, 10.3, 5.1], "integral": 1.0},
 {"shift": 2.16, "range": [2.08, 2.23], "mult": "m", "J": [15.9, 11.1, 8.8, 4.2], "integral": 2.0},
 {"shift": 2.00, "range": [1.93, 2.06], "mult": "m", "J": [], "integral": 3.0},
 {"shift": 1.78, "range": [1.72, 1.82], "mult": "dq", "J": [12.4, 3.0], "integral": 1.0},
 {"shift": 1.63, "range": [1.54, 1.70], "mult": "m", "J": [12.1, 6.0], "integral": 3.0},
 {"shift": 1.34, "range": [1.30, 1.39], "mult": "m", "J": [], "integral": 1.0},
 {"shift": 1.08, "range": [0.90, 1.27], "mult": "m", "J": [], "integral": 5.2}
]}
```