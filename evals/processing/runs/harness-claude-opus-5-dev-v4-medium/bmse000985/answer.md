Processed in MestReNova: FT with Advised Processing, automatic phase (ph0 1.1, ph1 1.8), full-auto Whittaker baseline, referenced on the DMSO-d6 CHD2 quintet (2.507 → 2.500). The quintet (J = 1.9 Hz) confirms DMSO-d6, and the sharp singlet at −0.006 ppm is TMS within 0.006 ppm, so no further referencing was applied.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-172535/spectrum.png`
(document: `.../processed.mnova`)

Peak table (integrals scaled to whole H; 12 H total for the compound):

| δ (ppm) | range (ppm) | mult | J (Hz) | int |
|---|---|---|---|---|
| 9.47 | 9.52–9.41 | s (OH, exchangeable) | – | 1H |
| 7.53 | 7.56–7.49 | m (≈d, 7.5) | – | 2H |
| 7.40 | 7.46–7.33 | m | – | 3H |
| 7.12 | 7.14–7.09 | d | 3.0 | 1H |
| 7.04 | 7.07–7.00 | dd | 8.8, 3.1 | 1H |
| 6.96 | 6.98–6.93 | d | 8.8 | 1H |
| 5.55 | 5.58–5.51 | dd | 13.1, 2.9 | 1H |
| 3.18 | 3.22–3.12 | dd | 16.9, 13.1 | 1H |
| 2.77 | 2.81–2.71 | dd | 16.9, 2.9 | 1H |

Not compound peaks: 3.38 (br, H2O in DMSO-d6), 2.50 (DMSO-d6 CHD2), −0.01 (TMS).

Notes, inferred rather than verified: the 5.55 (dd, 13.1, 2.9) / 3.18 (dd, 16.9, 13.1) / 2.77 (dd, 16.9, 2.9) set is the classic flavanone H-2/H-3ax/H-3eq pattern (J gem 16.9, J ax-ax 13.1, J ax-eq 2.9); the 2H + 3H envelope is a monosubstituted phenyl, and the d(3.0)/dd(8.8,3.1)/d(8.8) set is a 1,2,4-trisubstituted ring with one phenolic OH at 9.47 — consistent with a hydroxyflavanone. The J reciprocity all closes, so the multiplet assignments are self-consistent.

```json
{"peaks": [
  {"shift": 9.47, "range": [9.41, 9.52], "mult": "s", "J": [], "integral": 1.0},
  {"shift": 7.53, "range": [7.49, 7.56], "mult": "m", "J": [], "integral": 2.0},
  {"shift": 7.40, "range": [7.33, 7.46], "mult": "m", "J": [], "integral": 3.0},
  {"shift": 7.12, "range": [7.09, 7.14], "mult": "d", "J": [3.0], "integral": 1.0},
  {"shift": 7.04, "range": [7.00, 7.07], "mult": "dd", "J": [8.8, 3.1], "integral": 1.0},
  {"shift": 6.96, "range": [6.93, 6.98], "mult": "d", "J": [8.8], "integral": 1.0},
  {"shift": 5.55, "range": [5.51, 5.58], "mult": "dd", "J": [13.1, 2.9], "integral": 1.0},
  {"shift": 3.18, "range": [3.12, 3.22], "mult": "dd", "J": [16.9, 13.1], "integral": 1.0},
  {"shift": 2.77, "range": [2.71, 2.81], "mult": "dd", "J": [16.9, 2.9], "integral": 1.0}
]}
```