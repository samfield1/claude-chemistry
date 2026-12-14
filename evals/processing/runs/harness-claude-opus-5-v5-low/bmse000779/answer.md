Processed: FT with Advised Processing, autophase (ph0 −5.1, ph1 +2.3), full-auto Whittaker baseline, referenced on the CD3OD residual line (3.296 → 3.31 ppm). 500 MHz, MeOD.

![spectrum](/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-183955/spectrum.png)
(plot file: `.../1H-mnova-183955/spectrum.png`; processed document `processed.mnova`)

Peak table (integrals are relative — no structure was supplied, so I normalised to the 6.53 singlet = 1.00 and left the rest as measured ratios):

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (rel.) |
|---|---|---|---|---|
| 7.83 | 7.87–7.80 | q (fine, likely unresolved dd) | 1.9 | 0.68 |
| 6.53 | 6.55–6.51 | s | – | 1.00 |
| 3.94 | 3.98–3.91 | d | 1.7 | 3.29 |
| 3.74 | 3.78–3.68 | td | 6.1, 1.6 | 2.24 |
| 3.27 | 3.37–3.19 | m | – | 7.51 (overlaps CD3OD residual — not reliable) |
| 1.33 | 1.37–1.28 | t | 7.3 | 6.38 |

Notes, separating measured from inferred:
- Verified by the processing: shifts, ranges, multiplet J values, and raw integral areas are Mnova's automatic multiplet analysis on the phased, baseline-corrected spectrum.
- The 3.19–3.37 region sits on top of the residual CD3OD quintet (3.31) used for referencing, so its integral is an upper bound; deconvolute by hand if that proton count matters.
- The 7.83 "q, 1.9 Hz" is almost certainly a meta/para-coupled aromatic dd read as a quartet by the automatic classifier; the 3.94 "d, 1.7" is likewise a narrow line, plausibly an OCH3 or OCH2 singlet with a small distortion.
- No OH/NH is observable in MeOD (exchange), and no structure was given, so I have not assigned anything.

```json
{"peaks": [{"shift": 7.83, "range": [7.80, 7.87], "mult": "dd", "J": [1.9, 1.9], "integral": 0.68}, {"shift": 6.53, "range": [6.51, 6.55], "mult": "s", "J": [], "integral": 1.0}, {"shift": 3.94, "range": [3.91, 3.98], "mult": "d", "J": [1.7], "integral": 3.29}, {"shift": 3.74, "range": [3.68, 3.78], "mult": "td", "J": [6.1, 1.6], "integral": 2.24}, {"shift": 3.27, "range": [3.19, 3.37], "mult": "m", "J": [], "integral": 7.51}, {"shift": 1.33, "range": [1.28, 1.37], "mult": "t", "J": [7.3], "integral": 6.38}]}
```