## Processing

One pass in MestReNova was enough: Advised Processing (apodization → zero-fill → FT), automatic phase (ph0 −1.6°, ph1 +0.1°), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis. 500 MHz (SFO1 499.8423 MHz), D2O.

**Spectrum (PNG):** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-163323/spectrum.png`
**Processed document:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-163323/processed.mnova`

Two checks I resolved rather than guessed:

- The tool flagged "header says D2O but no residual line at 4.79." The acquisition parameters explain it: `PULPROG = zgpr` (1D with f1 presaturation), carrier O1 = 2349.75 Hz / 499.8423 MHz = **4.70 ppm**, i.e. the HDO line was presaturated away. The header is correct; no re-referencing call was needed. **Consequence: the 4.6–4.9 ppm window is blanked, and any resonance there is irretrievable from this FID.**
- No DSS/TSP singlet at 0 ppm is present, so the chemical-shift axis rests on the spectrometer offset calibration. The presat carrier sitting exactly on 4.70 ppm supports it to roughly ±0.02 ppm. Treat shifts as good to the second decimal, not better.
- NS = 4 only, so weak signals are near the noise and the small integrals carry real error.

## Peak table

Integrals are Mnova's relative normalisation, which happens to land close to 1.00 per proton (four signals come out 0.93–0.99). The sample is clearly **not a single compound** — a 1,4-disubstituted arene AA′BB′ pattern plus three separate methyl doublets plus a 9H-sized singlet cannot belong to one molecule at these ratios — so I have not forced the integrals onto one H count. Nearest-integer values are given as a guide only.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (rel) |
|---|---|---|---|---|
| 7.28 | 7.31–7.25 | m (downfield half of AA′BB′) | – | 1.70 (≈2) |
| 7.08 | 7.10–7.05 | m (upfield half of AA′BB′) | – | 1.78 (≈2) |
| 3.55 | 3.59–3.50 | m (≥2 overlapping; Mnova fit dqd 12.4, 6.1, 2.1) | ~12.4, ~6.1 | 1.80 (≈2) |
| 3.33 | 3.35–3.31 | s | – | 0.50 — methanol impurity, not compound |
| 2.69 | 2.74–2.65 | m | – | 2.81 (≈3) |
| 2.23 | 2.27–2.19 | dd | 13.3, 8.5 | 0.93 (1) |
| 2.11 | 2.15–2.08 | dd | 11.9, 7.3 | 0.94 (1) |
| 2.04 | 2.08–2.00 | dd | 11.9, 7.4 | 0.99 (1) |
| 1.94 | 1.99–1.89 | m (Mnova fit dq 13.9, 6.9) | ~13.9, ~6.9 | 0.99 (1) |
| 1.54 | 1.60–1.48 | m | – | 1.87 (≈2) |
| 1.26 | 1.28–1.24 | s (sharp, slightly broad base) | – | 8.66 (≈9) |
| 1.04 | 1.06–1.01 | 2 overlapping d (Mnova fit dd 6.3, 2.6) | 6.3 | 5.60 (≈6) |
| 0.77 | 0.80–0.74 | d | 6.5 | 2.87 (≈3) |

Touch-ups I made to the automated output, and why:

- **1.54** was auto-labelled "dt, J = 10.6, 21.1 Hz". 21.1 Hz is not a physical ¹H coupling for this kind of signal; it is a fit to an overlapped envelope. Reported as m.
- **3.55** ("dqd") integrates to ~2H and is almost certainly two coincident multiplets, not one spin. Reported as m with the two credible couplings retained.
- **1.04** ("dd, 6.3, 2.6") integrates to ~6H. A 2.6 Hz "coupling" of that size is the 2.6 Hz offset between two methyl doublets, each J ≈ 6.3 Hz. Reported as two overlapping doublets.
- **3.33 s** is methanol in D2O (lit. 3.34), moved out of the compound list.
- **2.11 / 2.04** share J = 11.9 Hz and may well be the two halves of one diastereotopic CH2; I left them as separate dd because the processing alone cannot prove the partnership.

Sum of relative integrals = 32.4 (31.9 excluding methanol).

```json
{"peaks": [{"shift": 7.28, "range": [7.31, 7.25], "mult": "m", "J": [], "integral": 1.70}, {"shift": 7.08, "range": [7.10, 7.05], "mult": "m", "J": [], "integral": 1.78}, {"shift": 3.55, "range": [3.59, 3.50], "mult": "m", "J": [12.4, 6.1], "integral": 1.80}, {"shift": 3.33, "range": [3.35, 3.31], "mult": "s", "J": [], "integral": 0.50}, {"shift": 2.69, "range": [2.74, 2.65], "mult": "m", "J": [], "integral": 2.81}, {"shift": 2.23, "range": [2.27, 2.19], "mult": "dd", "J": [13.3, 8.5], "integral": 0.93}, {"shift": 2.11, "range": [2.15, 2.08], "mult": "dd", "J": [11.9, 7.3], "integral": 0.94}, {"shift": 2.04, "range": [2.08, 2.00], "mult": "dd", "J": [11.9, 7.4], "integral": 0.99}, {"shift": 1.94, "range": [1.99, 1.89], "mult": "m", "J": [13.9, 6.9], "integral": 0.99}, {"shift": 1.54, "range": [1.60, 1.48], "mult": "m", "J": [], "integral": 1.87}, {"shift": 1.26, "range": [1.28, 1.24], "mult": "s", "J": [], "integral": 8.66}, {"shift": 1.04, "range": [1.06, 1.01], "mult": "d", "J": [6.3], "integral": 5.60}, {"shift": 0.77, "range": [0.80, 0.74], "mult": "d", "J": [6.5], "integral": 2.87}]}
```