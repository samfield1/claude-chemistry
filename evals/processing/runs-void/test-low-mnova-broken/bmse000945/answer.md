**Processing.** One pass in MestReNova: Advised Processing (FT, window, zero-fill), automatic phase (ph0 1.2, ph1 1.9), full-auto Whittaker baseline, solvent reference. 500 MHz, CDCl₃.

**Referencing decision:** the tool's satellite check wanted a −0.28 ppm shift, but when I applied it the same check then demanded +0.15 ppm — i.e. the satellite pair it is locking onto is not a unique CDCl₃ line (this spectrum is crowded with aromatic multiplets right at 7.2–7.6). Against that, the original axis puts a very sharp, very strong singlet (S/N ~10⁴) at −0.008 ppm, which is TMS at 0.00. TMS outranks an ambiguous satellite assignment, so I kept the first referencing (CHCl₃ at 7.26, TMS at 0.00).

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-174800/spectrum.png`

**Peak table** (integrals normalised to the 8.22 multiplet = 2H; no structure was supplied, so these are relative). Mnova's multiplet analysis returned "m" for every aromatic signal — the lines overlap heavily in 7.40–7.60, so no reliable J values can be extracted there; I have not invented any.

| δ (ppm) | range | mult | J (Hz) | integral (rel.) |
|---|---|---|---|---|
| 8.22 | 8.25–8.22 | m | – | 2.0 |
| 7.91 | 7.96–7.90 | m | – | 5.1 |
| 7.70 | 7.73–7.68 | m | – | 2.6 |
| 7.53 | 7.59–7.50 | m | – | 10.0 |
| 7.42 | 7.44–7.40 | m | – | 2.5 |
| 6.96 | 6.96–6.94 | m | – | 0.1 |
| 6.83 | 6.85–6.82 | m | – | 2.3 |

Not compound peaks, excluded above: 7.26 (residual CHCl₃), 1.87 (H₂O), −0.01 (TMS).

Caveats: all aromatic, no aliphatic compound signals — consistent with a polycyclic/aryl ester-type aromatic sample (bmse000945), possibly with a minor impurity (the 6.96 shoulder). The 7.50–7.59 envelope is almost certainly several overlapping multiplets; resolving it needs higher field or a COSY, not more processing.

```json
{"peaks": [{"shift": 8.223, "range": [8.22, 8.25], "mult": "m", "J": [], "integral": 2.0}, {"shift": 7.913, "range": [7.90, 7.96], "mult": "m", "J": [], "integral": 5.1}, {"shift": 7.697, "range": [7.68, 7.73], "mult": "m", "J": [], "integral": 2.6}, {"shift": 7.531, "range": [7.50, 7.59], "mult": "m", "J": [], "integral": 10.0}, {"shift": 7.417, "range": [7.40, 7.44], "mult": "m", "J": [], "integral": 2.5}, {"shift": 6.958, "range": [6.94, 6.96], "mult": "m", "J": [], "integral": 0.1}, {"shift": 6.827, "range": [6.82, 6.85], "mult": "m", "J": [], "integral": 2.3}]}
```