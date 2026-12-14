**Spectrum** (processed in MestReNova: FT with Advised Processing, autophase ph0 −0.5/ph1 0.2, full-auto Whittaker baseline, referenced to the DSS/TSP singlet at 0.000 ppm — HDO at 4.81 confirms D2O):

![spectrum](/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-172837/spectrum.png)

Integrals scaled so each upfield singlet = 3H (gives a clean 5H aromatic pattern, 3H + 2H):

| δ (ppm) | range (ppm) | mult | J (Hz) | integral |
|---|---|---|---|---|
| 7.55 | 7.63–7.47 | m (3H envelope, meta+para) | – | 3.0 |
| 7.36 | 7.40–7.32 | m (ortho) | – | 2.0 |
| 3.04 | 3.06–3.01 | s | – | 3.0 |
| 2.23 | 2.26–2.21 | s | – | 3.0 |

Notes: the 0.8 Hz "d" Mnova put on the 3.04 and 2.23 lines is below the resolvable line width — these are singlets (two distinct methyls, likely N–CH3 and C–CH3). 4.81 is HDO, 0.00 is the DSS/TSP reference, and the 1.16 bleep (0.06H) is an impurity; all three are excluded. Aromatic region is a second-order monosubstituted-phenyl pattern, so no useful J.

```json
{"peaks": [{"shift": 7.55, "range": [7.47, 7.63], "mult": "m", "J": [], "integral": 3.0}, {"shift": 7.36, "range": [7.32, 7.40], "mult": "m", "J": [], "integral": 2.0}, {"shift": 3.04, "range": [3.01, 3.06], "mult": "s", "J": [], "integral": 3.0}, {"shift": 2.23, "range": [2.21, 2.26], "mult": "s", "J": [], "integral": 3.0}]}
```