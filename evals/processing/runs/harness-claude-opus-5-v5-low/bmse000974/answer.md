Processed: FT with Advised Processing, autophase (ph0 1.3, ph1 1.8), full-auto Whittaker baseline, referenced on CDCl3 at 7.260 ppm (confirmed by its 13C satellites, J 209 Hz). 500 MHz, CDCl3.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-184106/spectrum.png` (processed doc `processed.mnova` in the same folder).

Notes on the automated table, corrected:
- The sharp singlet at −0.018 ppm is TMS/grease; the satellite-confirmed solvent reference says the axis is already correct, so I left it and excluded it from the compound list.
- The 2.294 "m" Mnova flagged is the upfield edge of the 2.247 singlet; I merged it into that region (2.30–2.23).
- 3.065 "dq" is really an overlapped multiplet (apparent t/m, ~5–6 Hz); no reliable second J.
- Integrals normalised with the 2.25 ppm singlet = 3H (no structure given, so this is a choice; relative values are what the data supports).

| δ (ppm) | range | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 4.01 | 4.06–3.98 | t | 5.8 | 1 |
| 3.07 | 3.13–3.02 | m (app t) | ~5.5 | 2 |
| 2.25 | 2.30–2.23 | s | – | 3 |
| 2.01 | 2.14–1.91 | m | – | 6 |
| 1.65 | 1.72–1.60 | m | – | 3 |

Sum ≈ 15 H. Not verified: compound identity (none supplied), so the absolute integral scaling is arbitrary.

```json
{"peaks": [{"shift": 4.01, "range": [3.98, 4.06], "mult": "t", "J": [5.8], "integral": 1.0}, {"shift": 3.07, "range": [3.02, 3.13], "mult": "m", "J": [], "integral": 2.0}, {"shift": 2.25, "range": [2.23, 2.30], "mult": "s", "J": [], "integral": 3.0}, {"shift": 2.01, "range": [1.91, 2.14], "mult": "m", "J": [], "integral": 6.0}, {"shift": 1.65, "range": [1.60, 1.72], "mult": "m", "J": [], "integral": 3.0}]}
```