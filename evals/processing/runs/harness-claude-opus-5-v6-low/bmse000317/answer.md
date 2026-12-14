Processed in MestReNova: Advised Processing (FT + window), automatic phase (ph0 0.7, ph1 0.2), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis. 500 MHz, D2O. Plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-184747/spectrum.png`

Referencing: the header solvent (D2O) is confirmed, but HDO drifts with temperature, so I re-referenced to the internal standard — the sharp singlet at 0.063 ppm is DSS (its CH2 lines at 2.91 and 0.63 confirm it, so it is not TMS/grease). The axis was shifted −0.063 ppm; HDO then sits at 4.73.

| δ (ppm) | range | mult | J (Hz) | integral (rel.) |
|---|---|---|---|---|
| 6.47 | 6.50–6.44 | dd | 9.3, 1.0 | 0.92 |
| 5.93 | 5.96–5.89 | dd | 9.4, 3.6 | 0.91 |
| 5.16 | 5.18–5.13 | t | 2.5 | 0.95 |
| 5.02 | 5.08–5.00 | d | 2.2 | 0.85 |
| 4.16 | 4.19–4.14 | dd | 3.7, 1.0 | 0.81 |
| 3.09 | 3.12–3.07 | d | 10.6 | 0.82 |
| 2.57 | 2.60–2.54 | d | 10.6 | 0.91 |
| 2.28 | 2.33–2.23 | t | 2.7 | 2.16 |
| 2.08 | 2.12–2.04 | dd | 9.7, 7.3 | 1.09 |
| 1.98 | 2.04–1.89 | m | | 2.30 |
| 1.78 | 1.87–1.67 | m | | 4.64 |
| 1.22 | 1.25–1.20 | s | | 3.00 |

Not compound: 4.73 (s, HDO), 0.00 (s, DSS Si(CH3)3) plus DSS CH2 lines at 2.91 and 0.63; the 0.063-wide line at 1.14 (0.24) is a shoulder/noise artefact Mnova skipped. Caution on the 1.78 multiplet — DSS's middle CH2 falls at ~1.75, so part of its 4.6 H is standard, not analyte. The 3.09/2.57 pair with matched J = 10.6 Hz is one diastereotopic CH2 (geminal). Integrals are Mnova-normalised; no structure was given, so I did not scale them to an H count.

```json
{"peaks": [{"shift": 6.47, "range": [6.50, 6.44], "mult": "dd", "J": [9.3, 1.0], "integral": 0.92}, {"shift": 5.93, "range": [5.96, 5.89], "mult": "dd", "J": [9.4, 3.6], "integral": 0.91}, {"shift": 5.16, "range": [5.18, 5.13], "mult": "t", "J": [2.5], "integral": 0.95}, {"shift": 5.02, "range": [5.08, 5.00], "mult": "d", "J": [2.2], "integral": 0.85}, {"shift": 4.16, "range": [4.19, 4.14], "mult": "dd", "J": [3.7, 1.0], "integral": 0.81}, {"shift": 3.09, "range": [3.12, 3.07], "mult": "d", "J": [10.6], "integral": 0.82}, {"shift": 2.57, "range": [2.60, 2.54], "mult": "d", "J": [10.6], "integral": 0.91}, {"shift": 2.28, "range": [2.33, 2.23], "mult": "t", "J": [2.7], "integral": 2.16}, {"shift": 2.08, "range": [2.12, 2.04], "mult": "dd", "J": [9.7, 7.3], "integral": 1.09}, {"shift": 1.98, "range": [2.04, 1.89], "mult": "m", "J": [], "integral": 2.30}, {"shift": 1.78, "range": [1.87, 1.67], "mult": "m", "J": [], "integral": 4.64}, {"shift": 1.22, "range": [1.25, 1.20], "mult": "s", "J": [], "integral": 3.00}]}
```