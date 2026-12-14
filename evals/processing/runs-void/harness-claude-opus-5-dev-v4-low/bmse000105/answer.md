**Spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-164710/spectrum.png` (processed doc alongside it).

Processing: Advised Processing (FT + window + autophase ph0 −0.7, ph1 +0.3), full-auto Whittaker baseline, D2O confirmed from the strong HDO line at 4.83; referenced to the sharp DSS/TSP singlet at 0.000 ppm rather than HDO (HDO drifts with temperature).

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (rel.) |
|---|---|---|---|---|
| 8.65 | 8.69–8.60 | m (unresolved, narrow) | – | 2 |
| 2.75 | 2.77–2.72 | s | – | 3 |
| 2.33 | 2.45–2.23 | m | – | 3 |

Notes: integrals are Mnova-relative (raw 3.35 : 4.94 : 4.97), normalised here to the nearest small-integer ratio ≈ 2 : 3 : 3; without the structure I cannot scale to an absolute H count. The 4.82 line is HDO and the 0.00 singlet is the internal standard — both excluded from the compound list. The 8.65 and 2.33 envelopes are genuinely unresolved at 400 MHz, so no J values can be quoted; 2.75 is a clean singlet.

```json
{"peaks": [{"shift": 8.649, "range": [8.60, 8.69], "mult": "m", "J": [], "integral": 2.0}, {"shift": 2.745, "range": [2.72, 2.77], "mult": "s", "J": [], "integral": 3.0}, {"shift": 2.326, "range": [2.23, 2.45], "mult": "m", "J": [], "integral": 3.0}]}
```