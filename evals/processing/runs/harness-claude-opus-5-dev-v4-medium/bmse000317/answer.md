## Processing

One pass through MestReNova: Advised Processing (apodization, zero-fill, FT), automatic phase (ph0 0.7, ph1 0.2), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis.

Referencing: the header says D2O. There is a sharp, intense singlet at 0.063 ppm with S/N 417, and it carries companion CH2 multiplets at 2.91 and 0.63 ppm — that is internal **DSS**, not TMS and not grease. HDO drifts with temperature, so I referenced to the DSS singlet at 0.000 ppm (−0.063 ppm applied to the axis), which puts residual HDO at 4.73 ppm. All shifts below are on that axis.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-170315/spectrum.png`
Processed document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-170315/processed.mnova`

## Peak table

Integrals normalized to the 1.22 singlet = 3H. Structure was not supplied, so these are rounded to whole protons only where the pattern makes that unambiguous.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral |
|---|---|---|---|---|
| 6.47 | 6.50–6.44 | dd | 9.3, 1.0 | 1H |
| 5.93 | 5.96–5.89 | dd | 9.4, 3.6 | 1H |
| 5.16 | 5.18–5.13 | t (br) | 2.5 | 1H |
| 5.02 | 5.08–5.00 | d (br) | 2.2 | 1H |
| 4.16 | 4.19–4.14 | dd | 3.7, 1.0 | 1H |
| 3.09 | 3.12–3.07 | d | 10.6 | 1H |
| 2.57 | 2.60–2.54 | d | 10.6 | 1H |
| 2.28 | 2.33–2.23 | m | — | 2H |
| 2.08 | 2.12–2.04 | dd | 9.7, 7.3 | 1H |
| 1.98 | 2.04–1.89 | m | — | 2H |
| 1.78 | 1.87–1.67 | m | — | ~4H (overlaps the DSS 1.75 multiplet) |
| 1.22 | 1.25–1.20 | s | — | 3H |

Notes on the touch-ups I made to the automated output:
- 4.73 (s, 0.21) removed — residual HDO.
- The DSS lines at 2.91, 1.75 and 0.63 and the 0.00 singlet are the internal standard, not compound. The 1.78 multiplet is therefore an upper bound on the compound integral there; everything else is clean of standard.
- 1.14 (0.24, multiplet analysis skipped by Mnova) is a minor impurity/shoulder, not listed as a compound signal.
- 6.47/5.93 are a mutually coupled cis-olefin pair (9.3/9.4 Hz reciprocal); 3.09/2.57 are an AB geminal pair (10.6 Hz both) — an isolated, diastereotopic CH2.
- The "t, 2.5" at 5.16 and "d, 2.2" at 5.02 are small, poorly resolved allylic/long-range couplings; treat the J values as approximate.

```json
{"peaks": [{"shift": 6.47, "range": [6.50, 6.44], "mult": "dd", "J": [9.3, 1.0], "integral": 1.0}, {"shift": 5.93, "range": [5.96, 5.89], "mult": "dd", "J": [9.4, 3.6], "integral": 1.0}, {"shift": 5.16, "range": [5.18, 5.13], "mult": "t", "J": [2.5], "integral": 1.0}, {"shift": 5.02, "range": [5.08, 5.00], "mult": "d", "J": [2.2], "integral": 1.0}, {"shift": 4.16, "range": [4.19, 4.14], "mult": "dd", "J": [3.7, 1.0], "integral": 1.0}, {"shift": 3.09, "range": [3.12, 3.07], "mult": "d", "J": [10.6], "integral": 1.0}, {"shift": 2.57, "range": [2.60, 2.54], "mult": "d", "J": [10.6], "integral": 1.0}, {"shift": 2.28, "range": [2.33, 2.23], "mult": "m", "J": [], "integral": 2.0}, {"shift": 2.08, "range": [2.12, 2.04], "mult": "dd", "J": [9.7, 7.3], "integral": 1.0}, {"shift": 1.98, "range": [2.04, 1.89], "mult": "m", "J": [], "integral": 2.0}, {"shift": 1.78, "range": [1.87, 1.67], "mult": "m", "J": [], "integral": 4.0}, {"shift": 1.22, "range": [1.25, 1.20], "mult": "s", "J": [], "integral": 3.0}]}
```