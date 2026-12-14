**Processing** (one MestReNova pass): FT with Advised Processing, autophase (ph0 −5.2, ph1 +2.4), full-auto Whittaker baseline, then GSD peak picking + automatic multiplets. 500 MHz, D2O. Referencing: the header solvent (D2O) is confirmed by the strong HDO line, but HDO drifts with temperature, so the axis is set on the internal DSS singlet (0.000 ppm, confirmed by its CH2 lines at 2.91/1.75/0.63) — a +0.271 ppm shift of Mnova's HDO reference.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-183746/spectrum.png`

Not compound signals, removed from the table below: HDO 5.05 (the "5.061, 0.65 H" entry), and DSS at 2.91/2.86/2.75 region edges, 1.75 and 0.63.

| δ (ppm) | range | mult | J (Hz) | integral (rel.) |
|---|---|---|---|---|
| 7.40 | 7.50–7.30 | m (overlapped ArH) | – | 4.0 |
| 4.19 | 4.23–4.16 | dd | 10.3, 7.4 | 0.9 |
| 3.97 | 4.02–3.89 | m | – | 1.8 |
| 3.82 | 3.89–3.76 | m | – | 1.0 |
| 3.69 | 3.74–3.61 | m | – | 0.9 |
| 2.69 | 2.71–2.65 | m (not a true singlet) | – | 2.5 |
| 2.33 | 2.46–2.22 | m | – | 2.0 |
| 2.14 | 2.20–2.06 | m | – | 2.6 |
| 1.98 | 2.06–1.85 | m | – | 1.9 |
| 1.56 | 1.63–1.49 | ddd | 14.4, 9.0, 5.7 | 0.9 |

Notes: integrals are Mnova-normalised, not scaled to an H count — give me the structure and I'll rescale. The 2.69 region sits on the DSS CH2 at 2.91/2.86, so its integral is the least reliable; 2.14 and 2.33 overlap at their shared edge.

```json
{"peaks": [{"shift": 7.40, "range": [7.30, 7.50], "mult": "m", "J": [], "integral": 4.0}, {"shift": 4.19, "range": [4.16, 4.23], "mult": "dd", "J": [10.3, 7.4], "integral": 0.9}, {"shift": 3.97, "range": [3.89, 4.02], "mult": "m", "J": [], "integral": 1.8}, {"shift": 3.82, "range": [3.76, 3.89], "mult": "m", "J": [], "integral": 1.0}, {"shift": 3.69, "range": [3.61, 3.74], "mult": "m", "J": [], "integral": 0.9}, {"shift": 2.69, "range": [2.65, 2.71], "mult": "m", "J": [], "integral": 2.5}, {"shift": 2.33, "range": [2.22, 2.46], "mult": "m", "J": [], "integral": 2.0}, {"shift": 2.14, "range": [2.06, 2.20], "mult": "m", "J": [], "integral": 2.6}, {"shift": 1.98, "range": [1.85, 2.06], "mult": "m", "J": [], "integral": 1.9}, {"shift": 1.56, "range": [1.49, 1.63], "mult": "ddd", "J": [14.4, 9.0, 5.7], "integral": 0.9}]}
```