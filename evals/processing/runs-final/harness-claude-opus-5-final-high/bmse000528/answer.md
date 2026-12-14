## Processing

One pass through MestReNova (Advised Processing → autophase ph0 −1.3 → full-auto Whittaker baseline → solvent reference → GSD peak pick + multiplet analysis), with one correction:

- **Header solvent was wrong.** acqus says D2O; the spectrum has a singlet at 7.260 carrying ¹³C satellites (¹J = 209 Hz, ±104.5 Hz) — that is residual CHCl₃. Reprocessed as CDCl₃.
- **Reference.** CDCl₃ set to 7.260 ppm. The sharp singlet then falls at −0.006 ppm, i.e. TMS (not grease, which would sit at 0.07). Solvent and TMS agree to 0.006 ppm, so no further shift applied. The first (D2O) pass had mis-called that singlet as DSS and pulled the axis 0.040 ppm too far; that is corrected here.
- Spectrum plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-194300/spectrum.png`; processed document in the same folder.

The pattern (1H olefinic at 5.35 with a ~5 Hz coupling, an AB pair of *trans* olefinic dd's at 5.15/5.01, a 1H tt at 3.52, an 18-H methyl envelope at 0.6–1.1 with a 3H singlet at 0.69) is a Δ⁵,Δ²²-sterol — stigmasterol, C₂₉H₄₈O. I used that only to scale the integrals to 48 H; the shifts and J's below are measured, not assumed.

Mnova skipped the J fit on the four resolved multiplets, so I measured their line positions off the spectrum and fitted them by hand:

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 5.35 | 5.37–5.32 | d (br) | 5.1 | 1 |
| 5.15 | 5.18–5.11 | dd | 15.1, 8.7 | 1 |
| 5.01 | 5.05–4.97 | dd | 15.2, 8.7 | 1 |
| 3.52 | 3.56–3.47 | tt | 11.2, 4.5 | 1 |
| 2.25 | 2.33–2.17 | m | – | 2 |
| 2.00 | 2.09–1.89 | m | – | 3 |
| 1.83 | 1.89–1.78 | m | – | 2 |
| 1.70 | 1.78–1.60 | m | – | 2 |
| 1.45 | 1.58–1.32 | m | – | 9 |
| 1.11 | 1.32–0.88 | m | – | 14 |
| 0.81 | 0.87–0.73 | m | – | 9 |
| 0.69 | 0.73–0.62 | s | – | 3 |

Notes on the touch-ups I made to the automated table:

- The 5.15 and 5.01 signals are genuine dd's, not "m": their 15.1/15.2 Hz coupling is reciprocal, confirming a *trans* disubstituted alkene; the 8.7 Hz is to the adjacent methine on each side. Mnova's quoted shifts (5.121, 5.016) were the tallest line; I give the multiplet centres.
- 3.52 spans 31.5 Hz total width, which matches 2×11.2 + 2×4.5 exactly — a 3-position axial CH with two axial and two equatorial neighbours.
- 5.35 resolves as a 5.1 Hz doublet with unresolved allylic fine structure; "d (br)" is the honest label.
- 1.11 and 0.81 are overlapped envelopes containing the quaternary methyl singlet (~1.01) and the methyl doublets (~0.85, 0.80, 0.79, J ≈ 6.5); the individual J's are not extractable at 500 MHz without expansion/decoupling, so I left them as m.
- TMS (−0.006) and CHCl₃ (7.260) are excluded from the compound list. The OH proton is not resolved — it is inside the 1.3–1.6 envelope, which is why 1.45 integrates to 9 rather than 8.
- Rounded integrals sum to 48 H, matching C₂₉H₄₈O.

```json
{"peaks": [
  {"shift": 5.35, "range": [5.37, 5.32], "mult": "d", "J": [5.1], "integral": 1.0},
  {"shift": 5.15, "range": [5.18, 5.11], "mult": "dd", "J": [15.1, 8.7], "integral": 1.0},
  {"shift": 5.01, "range": [5.05, 4.97], "mult": "dd", "J": [15.2, 8.7], "integral": 1.0},
  {"shift": 3.52, "range": [3.56, 3.47], "mult": "tt", "J": [11.2, 4.5], "integral": 1.0},
  {"shift": 2.25, "range": [2.33, 2.17], "mult": "m", "J": [], "integral": 2.0},
  {"shift": 2.00, "range": [2.09, 1.89], "mult": "m", "J": [], "integral": 3.0},
  {"shift": 1.83, "range": [1.89, 1.78], "mult": "m", "J": [], "integral": 2.0},
  {"shift": 1.70, "range": [1.78, 1.60], "mult": "m", "J": [], "integral": 2.0},
  {"shift": 1.45, "range": [1.58, 1.32], "mult": "m", "J": [], "integral": 9.0},
  {"shift": 1.11, "range": [1.32, 0.88], "mult": "m", "J": [], "integral": 14.0},
  {"shift": 0.81, "range": [0.87, 0.73], "mult": "m", "J": [], "integral": 9.0},
  {"shift": 0.69, "range": [0.73, 0.62], "mult": "s", "J": [], "integral": 3.0}
]}
```