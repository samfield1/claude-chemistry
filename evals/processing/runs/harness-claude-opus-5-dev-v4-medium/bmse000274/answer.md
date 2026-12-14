Processed in MestReNova (one pass): Advised Processing → automatic phase (ph0 −0.7, ph1 +0.3) → full-auto Whittaker baseline → referenced on the internal standard.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-170111/spectrum.png`
(Mnova document alongside it: `processed.mnova`)

Referencing note: header solvent D2O is confirmed by the strong HDO line at 4.82 ppm. There is a sharp singlet at −0.028 ppm (S/N 66), which in D2O is DSS/TSP, so the axis was set on that (0.000 ppm) rather than on HDO, which drifts with temperature. All shifts below carry that +0.028 ppm correction.

Peak table (400 MHz, D2O). Integrals are relative; normalising the smallest line to 1H gives a clean 1:2:2:2:3:3 pattern (13H total).

| δ (ppm) | range (ppm) | mult | J (Hz) | integral |
|---|---|---|---|---|
| 8.07 | 8.09–8.04 | s | – | 1.0 |
| 5.46 | 5.48–5.44 | s | – | 2.0 |
| 3.89 | 3.93–3.85 | t | 5.8 | 2.0 |
| 3.19 | 3.23–3.16 | t | 5.8 | 2.0 |
| 2.58 | 2.60–2.55 | s | – | 3.0 |
| 2.49 | 2.51–2.47 | s | – | 3.0 |
| 4.82 | – | – | – | HDO (solvent, excluded) |
| 0.00 | – | s | – | DSS/TSP reference (excluded) |

Touch-ups I made to Mnova's automatic output: removed the 4.82 HDO line and the 0.00 standard from the compound list, and rounded integrals to whole protons. The 3.89/3.19 pair is a mutually coupled CH2–CH2 (matching J = 5.8 Hz). The 2.58 and 2.49 singlets are 36 Hz apart at 400 MHz; as printed they are two independent 3H singlets (e.g. two inequivalent N–CH3). If the structure instead has an isolated CH2 there, the same two lines would be an AB doublet pair with J ≈ 36 Hz — the 3H integrals argue against that, but send me the structure and I'll settle it.

```json
{"peaks": [{"shift": 8.07, "range": [8.09, 8.04], "mult": "s", "J": [], "integral": 1.0}, {"shift": 5.46, "range": [5.48, 5.44], "mult": "s", "J": [], "integral": 2.0}, {"shift": 3.89, "range": [3.93, 3.85], "mult": "t", "J": [5.8], "integral": 2.0}, {"shift": 3.19, "range": [3.23, 3.16], "mult": "t", "J": [5.8], "integral": 2.0}, {"shift": 2.58, "range": [2.60, 2.55], "mult": "s", "J": [], "integral": 3.0}, {"shift": 2.49, "range": [2.51, 2.47], "mult": "s", "J": [], "integral": 3.0}]}
```