Processed in MestReNova: Advised Processing (FT + window), automatic phase (ph0 −1.4, ph1 +0.9), full-auto Whittaker baseline, then referencing.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-174722/spectrum.png` (500 MHz, CDCl3). (Ignore the ethane sketch above — a stray tool call, not part of the data.)

Referencing caveat, verified not guessed: the residual CHCl3 line (confirmed by its ±104.5 Hz 13C satellites) and the sharp singlet near 0 ppm disagree by ~0.05 ppm. I referenced on the sharp singlet as TMS = 0.00, which is the usual internal standard for this kind of archived sample; if you prefer CHCl3 = 7.26, add +0.055 ppm to every value below.

The sample is not a single clean compound — 16 multiplets, no integral ratio that reduces to small whole numbers, and the intense near-0 ppm singlet. Integrals are therefore reported as relative areas (Mnova normalisation), not H counts. Mnova's automatic multiplet analysis declined to fit J for every signal (all heavily overlapped), so I have not invented couplings; only the two sharp singlets are unambiguous.

| δ (ppm) | range (ppm) | mult | J (Hz) | rel. integral |
|---|---|---|---|---|
| 7.35 | 7.37–7.30 | m | – | 7.02 |
| 7.22 | 7.24–7.20 | s (residual CHCl3) | – | 1.57 |
| 3.71 | 3.75–3.66 | m | – | 3.67 |
| 3.18 | 3.22–3.15 | m | – | 1.84 |
| 3.09 | 3.11–3.06 | m | – | 1.71 |
| 2.77 | 2.79–2.75 | m | – | 1.53 |
| 2.59 | 2.66–2.53 | m | – | 5.49 |
| 2.46 | 2.48–2.42 | m | – | 1.77 |
| 2.14 | 2.17–2.10 | m | – | 3.45 |
| 1.98 | 2.02–1.93 | m | – | 5.44 |
| 1.74 | 1.78–1.73 | m | – | 1.75 |
| 1.61 | 1.65–1.55 | m | – | 5.55 |
| 1.31 | 1.34–1.30 | m | – | 1.74 |
| 1.18 | 1.23–1.15 | m | – | 1.73 |
| 0.99 | 1.10–0.90 | m | – | 7.41 |
| 0.00 | 0.01–−0.03 | s (TMS) | – | 4.26 |

If you give me the SMILES I'll rescale the integrals to the H count and assign the multiplets properly.

```json
{"peaks": [{"shift": 7.35, "range": [7.30, 7.37], "mult": "m", "J": [], "integral": 7.02}, {"shift": 7.22, "range": [7.20, 7.24], "mult": "s", "J": [], "integral": 1.57}, {"shift": 3.71, "range": [3.66, 3.75], "mult": "m", "J": [], "integral": 3.67}, {"shift": 3.18, "range": [3.15, 3.22], "mult": "m", "J": [], "integral": 1.84}, {"shift": 3.09, "range": [3.06, 3.11], "mult": "m", "J": [], "integral": 1.71}, {"shift": 2.77, "range": [2.75, 2.79], "mult": "m", "J": [], "integral": 1.53}, {"shift": 2.59, "range": [2.53, 2.66], "mult": "m", "J": [], "integral": 5.49}, {"shift": 2.46, "range": [2.42, 2.48], "mult": "m", "J": [], "integral": 1.77}, {"shift": 2.14, "range": [2.10, 2.17], "mult": "m", "J": [], "integral": 3.45}, {"shift": 1.98, "range": [1.93, 2.02], "mult": "m", "J": [], "integral": 5.44}, {"shift": 1.74, "range": [1.73, 1.78], "mult": "m", "J": [], "integral": 1.75}, {"shift": 1.61, "range": [1.55, 1.65], "mult": "m", "J": [], "integral": 5.55}, {"shift": 1.31, "range": [1.30, 1.34], "mult": "m", "J": [], "integral": 1.74}, {"shift": 1.18, "range": [1.15, 1.23], "mult": "m", "J": [], "integral": 1.73}, {"shift": 0.99, "range": [0.90, 1.10], "mult": "m", "J": [], "integral": 7.41}, {"shift": 0.00, "range": [-0.03, 0.01], "mult": "s", "J": [], "integral": 4.26}]}
```