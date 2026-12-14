**Spectrum** (500 MHz, CD3OD/EtOD; TMS-referenced): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-183756/spectrum.png`

Processing: Advised Processing (FT + window), autophase (ph0 −1.2, ph1 +0.6), full-auto Whittaker baseline, referenced on the TMS singlet (S/N 8751) at 0.00 ppm. One axis shift of −0.028 ppm was applied.

Peak table (integrals scaled so the 8.08 doublet = 1H):

| δ (ppm) | range | mult | J (Hz) | int |
|---|---|---|---|---|
| 8.08 | 8.11–8.06 | d | 8.2 | 1.0 |
| 7.80 | 7.87–7.72 | m (2 overlapped d/dd) | – | 2.1 |
| 7.47 | 7.57–7.37 | m | – | 4.0 |
| 5.07 | 5.11–5.04 | s (br) | – | 2.1 |
| 4.59 | 4.63–4.56 | s | – | 1.3 |
| 3.56 | 3.59–3.53 | s | – | 1.1 |

Not compound peaks: the huge 5.33 (12.4 rel.) is residual HDO/OH, and the 1.11 "p, 1.8 Hz" is the residual CH3 of the ethanol-d/methanol solvent region — both excluded above. The 4.59 and 3.56 singlets may also contain exchangeable/solvent contributions; treat their integrals as soft. Aromatic pattern (1H d 8.08 + 2H + 4H, 7 aromatic H total) is consistent with a monosubstituted naphthalene or biaryl; I did not identify the structure.

```json
{"peaks": [
 {"shift": 8.08, "range": [8.06, 8.11], "mult": "d", "J": [8.2], "integral": 1.0},
 {"shift": 7.80, "range": [7.72, 7.87], "mult": "m", "J": [], "integral": 2.1},
 {"shift": 7.47, "range": [7.37, 7.57], "mult": "m", "J": [], "integral": 4.0},
 {"shift": 5.07, "range": [5.04, 5.11], "mult": "s", "J": [], "integral": 2.1},
 {"shift": 4.59, "range": [4.56, 4.63], "mult": "s", "J": [], "integral": 1.3},
 {"shift": 3.56, "range": [3.53, 3.59], "mult": "s", "J": [], "integral": 1.1}
]}
```