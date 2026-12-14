**Spectrum** (400 MHz, D2O; referenced to the DSS/TSP singlet at 0.00 ppm):

![processed spectrum](/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-183155/spectrum.png)

Processing: Advised Processing (FT, apodization), automatic phase (ph0 −0.5°, ph1 +0.2°), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis. Solvent confirmed as D2O from the HDO line at 4.81 ppm; because HDO drifts with temperature the axis is set on the sharp internal-standard singlet at 0.000 ppm (DSS/TSP).

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (rel.) |
|---|---|---|---|---|
| 7.55 | 7.63–7.47 | m | – | 2.0 |
| 7.36 | 7.40–7.32 | m | – | 1.3 |
| 3.04 | 3.06–3.01 | s | – | 2.0 |
| 2.23 | 2.26–2.21 | s | – | 2.0 |

Notes, separating measurement from interpretation:
- The two upfield lines are singlets. Mnova printed "d, J = 0.8 Hz"; 0.8 Hz is below the resolvable linewidth here, so I call them singlets.
- 4.81 ppm is HDO and 0.00 ppm is the internal standard; both are excluded from the compound table. The trace at 1.16 ppm (0.02 rel. H) is an impurity (ethanol/grease region), also excluded.
- Integrals are relative (no structure given), normalized to the 3.04 singlet = 2H. The aromatic region's 2.0 : 1.3 ratio is the raw Mnova integral; with overlapping multiplets at the foot of the peaks this is most consistent with a 2H + 1H or 3H + 2H aromatic pattern. Give me the structure and I will rescale to the exact H count.

```json
{"peaks": [{"shift": 7.55, "range": [7.47, 7.63], "mult": "m", "J": [], "integral": 2.0}, {"shift": 7.36, "range": [7.32, 7.40], "mult": "m", "J": [], "integral": 1.3}, {"shift": 3.04, "range": [3.01, 3.06], "mult": "s", "J": [], "integral": 2.0}, {"shift": 2.23, "range": [2.21, 2.26], "mult": "s", "J": [], "integral": 2.0}]}
```