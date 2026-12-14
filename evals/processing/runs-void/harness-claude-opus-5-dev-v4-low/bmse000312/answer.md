**Processing** (MestReNova): Advised Processing → FT, autophase (ph0 0.8), full-auto Whittaker baseline, referenced to the DSS singlet at 0.000 ppm (DSS confirmed by its CH2 lines at 2.91, 1.75, 0.63; HDO at 4.59 in D2O is temperature-dependent so it was not used as the reference).

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-164710/spectrum.png`

Peak table (integrals normalised to the olefinic signal = 1.00; no structure was supplied, so these are relative, not absolute H counts). DSS and HDO lines are excluded.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (rel.) |
|---|---|---|---|---|
| 5.50 | 5.53–5.46 | t (reported as d, 4.2) | 4.2 | 1.00 |
| 4.17 | 4.19–4.15 | d | — (unresolved, ~5) | 0.77 |
| 1.64 | 1.66–1.63 | s | — | 0.24 |
| 1.61 | 1.63–1.60 | s | — | 3.93 |
| 1.59 | 1.60–1.57 | s | — | 0.64 |
| 1.52 | 1.55–1.48 | m | — | 4.39 |
| 1.24 | 1.27–1.21 | d | 4.8 | 0.46 |

Notes, separating observed from inferred: the 5.50 and 4.17 pair with the cluster of 1.6 ppm singlets is the pattern of an allylic alcohol bearing vinyl methyls (geraniol/prenol-type); that assignment is inferred, not verified. The 1.66/1.61/1.59 lines are almost certainly one overlapped methyl envelope that Mnova split into three "s" — treat δ 1.57–1.66 as a single ~4.8 H region. The 4.2 and 4.8 Hz "doublets" are at the edge of resolution and may be unresolved allylic/vicinal couplings.

```json
{"peaks": [{"shift": 5.50, "range": [5.46, 5.53], "mult": "t", "J": [4.2], "integral": 1.0}, {"shift": 4.17, "range": [4.15, 4.19], "mult": "d", "J": [], "integral": 0.77}, {"shift": 1.64, "range": [1.63, 1.66], "mult": "s", "J": [], "integral": 0.24}, {"shift": 1.61, "range": [1.60, 1.63], "mult": "s", "J": [], "integral": 3.93}, {"shift": 1.59, "range": [1.57, 1.60], "mult": "s", "J": [], "integral": 0.64}, {"shift": 1.52, "range": [1.48, 1.55], "mult": "m", "J": [], "integral": 4.39}, {"shift": 1.24, "range": [1.21, 1.27], "mult": "d", "J": [4.8], "integral": 0.46}]}
```