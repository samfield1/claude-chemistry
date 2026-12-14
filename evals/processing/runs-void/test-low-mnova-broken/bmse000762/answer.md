**Spectrum** (500 MHz, D2O, DSS internal reference):

![processed](/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-174737/spectrum.png)

Processing done in MestReNova: Advised Processing (FT, window, zero-fill), automatic phase (ph0 1.0, ph1 2.4), full-auto Whittaker baseline, then referencing. The header solvent D2O is confirmed, and there is a sharp S/N 1865 singlet at 0.00 with partner multiplets at 2.91, 1.75 and 0.63 — that is DSS, so the axis is set on DSS rather than on the temperature-sensitive HDO line. The DSS lines are not compound signals and are excluded below.

**Peak table** (integrals relative, scaled to the 7.40 multiplet = 1.00; no structure was supplied, so I cannot scale to an H count)

| δ (ppm) | range (ppm) | mult | J (Hz) | integral |
|---|---|---|---|---|
| 7.76 | 7.78–7.75 | m | – | 1.2 |
| 7.69 | 7.71–7.67 | m | – | 2.5 |
| 7.40 | 7.40–7.38 | m | – | 1.0 |
| 3.67 | 3.68–3.66 | s (br) | – | 14.8 |
| 3.15 | 3.16–3.14 | m | – | 3.9 |
| 3.01 | 3.01–3.00 | m | – | 3.9 |

Notes, separating observation from inference. Verified: the six regions above, their boundaries and areas, come from Mnova's automatic GSD peak picking and multiplet analysis on the processed data. Inferred: Mnova declined to fit multiplet structure in every region, so no J values are extractable at this digital resolution/linewidth — the aromatic signals are each narrow (0.02–0.04 ppm wide) envelopes and the two 3.0–3.2 ppm signals look like the two halves of an AA'BB' (or a diastereotopic pair), but I will not print J values the fit does not support. The 3.67 ppm singlet carries far more area than anything else and is almost certainly a non-compound component (methanol/glycerol-type contaminant or buffer), not a 15-proton site. If you give me the structure I will rescale the integrals to the proton count and re-examine the 3.0–3.2 region for a resolvable J.

```json
{"peaks": [{"shift": 7.756, "range": [7.75, 7.78], "mult": "m", "J": [], "integral": 1.2}, {"shift": 7.693, "range": [7.67, 7.71], "mult": "m", "J": [], "integral": 2.5}, {"shift": 7.398, "range": [7.38, 7.40], "mult": "m", "J": [], "integral": 1.0}, {"shift": 3.667, "range": [3.66, 3.68], "mult": "s", "J": [], "integral": 14.8}, {"shift": 3.149, "range": [3.14, 3.16], "mult": "m", "J": [], "integral": 3.9}, {"shift": 3.006, "range": [3.00, 3.01], "mult": "m", "J": [], "integral": 3.9}]}
```