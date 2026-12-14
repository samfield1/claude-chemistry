**Spectrum** (processed in MestReNova: Advised Processing → autophase → Whittaker baseline → referenced to the DSS/TSP singlet at 0.00 ppm; D2O confirmed by the HDO line at 4.81):

![spectrum](/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-184654/spectrum.png)

Integrals scaled so the two aromatic multiplets sum to 5H; that puts the two upfield singlets at 3H each (11H total), i.e. a monosubstituted phenyl plus two methyls. The 0.000 line is the internal standard and the 4.81 line is HDO — both excluded. The tiny 1.16 feature (0.06H) is an impurity, not a compound signal.

| shift (ppm) | range | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 7.55 | 7.63–7.47 | m | – | 3.0 |
| 7.36 | 7.40–7.32 | m | – | 2.0 |
| 3.04 | 3.06–3.01 | s | – | 3.0 |
| 2.23 | 2.26–2.21 | s | – | 3.0 |

Note: Mnova put a 0.8 Hz "d" splitting on the two methyl lines; that is below any real coupling here and is GSD line-shape fitting, so I report them as singlets.

```json
{"peaks": [{"shift": 7.55, "range": [7.47, 7.63], "mult": "m", "J": [], "integral": 3.0}, {"shift": 7.36, "range": [7.32, 7.40], "mult": "m", "J": [], "integral": 2.0}, {"shift": 3.04, "range": [3.01, 3.06], "mult": "s", "J": [], "integral": 3.0}, {"shift": 2.23, "range": [2.21, 2.26], "mult": "s", "J": [], "integral": 3.0}]}
```