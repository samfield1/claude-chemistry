**Spectrum** (processed in MestReNova: FT with Advised Processing, autophase ph0 −1.5/ph1 0.2, Whittaker auto baseline): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-185110/spectrum.png`

Note on solvent: the header says D2O but there is no HDO line at 4.79 and an exchangeable singlet appears at 10.63 ppm, so the sample is in an aprotic solvent (DMSO-d6 pattern), not D2O. The chemical-shift axis is referenced to 0 ppm and the aromatic pattern is self-consistent, so shifts are usable as printed.

The pattern is a 5-substituted indole: NH 10.63, H-2 7.08 (d, 2.4), H-7 7.22 (d, 8.7), H-4 6.99 (d, 2.5), H-6 6.71 (dd, 8.7, 2.5), OCH3 3.76, two mutually coupled CH2 at 2.81/2.72. The 1.35 singlet (≈1H) is a sharp extraneous line (water/impurity), listed separately.

| δ (ppm) | range | mult | J (Hz) | integral |
|---|---|---|---|---|
| 10.63 | 10.69–10.58 | s (br, NH) | – | 1 |
| 7.22 | 7.25–7.19 | d | 8.7 | 1 |
| 7.08 | 7.11–7.06 | d | 2.4 | 1 |
| 6.99 | 7.02–6.96 | d | 2.5 | 1 |
| 6.71 | 6.74–6.68 | dd | 8.7, 2.5 | 1 |
| 3.76 | 3.80–3.71 | s | – | 3 |
| 2.81 | 2.84–2.76 | t | ~7.3 | 2 |
| 2.72 | 2.75–2.67 | t | ~7.3 | 2 |
| 1.35 | 1.42–1.29 | s | – | 1 (impurity/H2O) |

```json
{"peaks": [{"shift": 10.63, "range": [10.58, 10.69], "mult": "s", "J": [], "integral": 1.0}, {"shift": 7.22, "range": [7.19, 7.25], "mult": "d", "J": [8.7], "integral": 1.0}, {"shift": 7.08, "range": [7.06, 7.11], "mult": "d", "J": [2.4], "integral": 1.0}, {"shift": 6.99, "range": [6.96, 7.02], "mult": "d", "J": [2.5], "integral": 1.0}, {"shift": 6.71, "range": [6.68, 6.74], "mult": "dd", "J": [8.7, 2.5], "integral": 1.0}, {"shift": 3.76, "range": [3.71, 3.80], "mult": "s", "J": [], "integral": 3.0}, {"shift": 2.81, "range": [2.76, 2.84], "mult": "t", "J": [7.3], "integral": 2.0}, {"shift": 2.72, "range": [2.67, 2.75], "mult": "t", "J": [7.3], "integral": 2.0}, {"shift": 1.35, "range": [1.29, 1.42], "mult": "s", "J": [], "integral": 1.0}]}
```