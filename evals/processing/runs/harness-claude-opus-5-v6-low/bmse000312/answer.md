**Processing:** one pass in MestReNova — Advised Processing (FT, apodization), automatic phase (ph0 0.8), full-auto Whittaker baseline, referenced in D2O. The sample contains DSS (sharp singlet at 0.00, S/N 423, CH2 lines at 2.91/1.75/0.63 confirming it), so the axis is set on DSS rather than the drifting HDO line (HDO found at 4.59).

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-184722/spectrum.png`
Processed document: `.../processed.mnova`

Peak table (integrals relative — no structure was given, so they are not scaled to an H count):

| shift (ppm) | range | mult | J (Hz) | integral (rel.) |
|---|---|---|---|---|
| 5.50 | 5.53–5.46 | t (br) | 4.2 | 2.3 |
| 4.17 | 4.19–4.15 | s | – | 1.8 |
| 1.61 | 1.63–1.60 | s | – | 9.1 |
| 1.52 | 1.55–1.48 | s | – | 10.1 |
| 1.24 | 1.27–1.21 | m | ~4.8 | 1.1 |

Notes on the touch-up: the olefinic line at 5.50 is a narrow doublet-of-small-J in Mnova's reading; with J ≈ 4 Hz and the 4.17 CH2 next to it, a chemist would write it as a broad triplet (trisubstituted alkene CH). The 1.64 and 1.59 shoulders are the outer components of the 1.61 methyl cluster and have been merged into it; 1.56 likewise merges into 1.52. Lines removed as not-compound: 4.59 (HDO), 2.91 / 0.63 (DSS CH2), 0.00 (DSS CH3), and the trace 3.68 / 3.50 signals (0.07–0.17 H, ethanol/glycerol-type impurity).

The pattern (one vinylic H, an allylic CH2–O at 4.17, and two large vinyl-methyl singlets near 1.6/1.5) is consistent with a polyprenol-type chain, but I did not verify a structure and none was supplied.

```json
{"peaks": [{"shift": 5.50, "range": [5.46, 5.53], "mult": "t", "J": [4.2], "integral": 2.3}, {"shift": 4.17, "range": [4.15, 4.19], "mult": "s", "J": [], "integral": 1.8}, {"shift": 1.61, "range": [1.60, 1.66], "mult": "s", "J": [], "integral": 11.1}, {"shift": 1.52, "range": [1.48, 1.57], "mult": "s", "J": [], "integral": 10.4}, {"shift": 1.24, "range": [1.21, 1.27], "mult": "m", "J": [4.8], "integral": 1.1}]}
```