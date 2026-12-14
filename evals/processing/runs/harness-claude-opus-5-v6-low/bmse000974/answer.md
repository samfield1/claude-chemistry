**Spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-185357/spectrum.png` (processed doc alongside it).

Processing: Advised Processing (FT + window + zero-fill), automatic phase (ph0 1.3, ph1 1.8), full-auto Whittaker baseline, referenced on residual CDCl3 at 7.260 ppm — confirmed by its 13C satellites (J ≈ 209 Hz), so the axis is right. The sharp singlet at −0.018 ppm is TMS/grease; it implies a −0.018 ppm offset, which is within referencing noise of the satellite-confirmed solvent line, so I did not re-reference.

Peak table (integrals relative; no structure given, so not scaled to an H count). The 2.29 line sits on the shoulder of the 2.25 singlet and is part of that envelope rather than a separate multiplet.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (rel.) |
|---|---|---|---|---|
| 4.01 | 4.06–3.98 | t | 5.8 | 0.9 |
| 3.07 | 3.13–3.02 | m (dq-like, 5.4, 3.0) | 5.4, 3.0 | 1.8 |
| 2.25 | 2.30–2.23 | s | – | 3.1 |
| 2.01 | 2.14–1.91 | m | – | 6.2 |
| 1.65 | 1.72–1.60 | m | – | 2.9 |

Solvent/reference lines excluded: CDCl3 7.26, TMS/grease −0.02.

```json
{"peaks": [{"shift": 4.01, "range": [3.98, 4.06], "mult": "t", "J": [5.8], "integral": 0.9}, {"shift": 3.07, "range": [3.02, 3.13], "mult": "m", "J": [5.4, 3.0], "integral": 1.8}, {"shift": 2.25, "range": [2.23, 2.30], "mult": "s", "J": [], "integral": 3.1}, {"shift": 2.01, "range": [1.91, 2.14], "mult": "m", "J": [], "integral": 6.2}, {"shift": 1.65, "range": [1.60, 1.72], "mult": "m", "J": [], "integral": 2.9}]}
```