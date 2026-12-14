Ignore that last blank frame — `show_structure` only draws molecules; the spectrum plot itself is the PNG written by Mnova:

**Spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-212221/spectrum.png`
(processed document: `.../processed.mnova`)

## Processing

1H, 500 MHz, DMSO-d6. Mnova Advised Processing (apodisation + zero-fill + FT), automatic phase (ph0 1.3, ph1 3.1), full-auto Whittaker baseline, then referencing. The header solvent (DMSO) is confirmed by the residual quintet at 2.50 and the HDO line at 3.36. A sharp singlet (S/N 335) sits at 0.000 after referencing on the DMSO line, i.e. TMS is present and the two references agree to 0.005 ppm — axis shifted by +0.005 ppm so TMS is exactly 0. No further correction needed.

## Peak table

Integrals are relative (no structure given), normalised so that the smallest one-proton multiplets = 1.00H. On that scale the 3.63 singlet is 3H and everything else 1H, total 11H.

| δ (ppm) | range (ppm) | mult | J (Hz) | int (H) |
|---|---|---|---|---|
| 7.50 | 7.58–7.45 | m (br) | – | 1.0 |
| 5.70 | 5.77–5.66 | t | 2.0 | 1.0 |
| 4.14 | 4.23–4.09 | ddd (m) | 15.1, 3.6, 1.7 | 1.0 |
| 4.01 | 4.09–3.95 | ddd (m) | 12.7, 5.4, 2.6 | 1.2 |
| 3.63 | 3.70–3.59 | s | – | 3.0 |
| 3.00 | 3.06–2.91 | dq | 8.5, 1.3 | 1.1 |
| 2.67 | 2.77–2.55 | m | – | 1.1 |
| 2.39 | 2.46–2.34 | m | – | 1.0 |
| 1.98 | 2.07–1.91 | m | – | 1.0 |

Not compound: 3.36 (HDO, 5.17 rel.), 2.50 (DMSO-d6 residual), 0.00 (TMS).

Touch-ups I made to the automated output, and caveats:
- Mnova's 3.363 "m" (int 5.17) and 2.505 "m" are water and solvent; removed from the compound list.
- 4.14 and 4.01 are each one proton with a large geminal-type coupling (15.1 and 12.7 Hz), but those two values are not reciprocal, so they are not partners of the same CH2 — they are two different diastereotopic protons whose partners lie under the other multiplet or elsewhere. Mnova's "dtd"/"ddt" labels over-read partly overlapped lines; I have written them as ddd and would not quote the small (1.7–2.6 Hz) couplings without a resolution-enhanced expansion or a COSY.
- 7.50 is broad and featureless at this resolution (likely an exchangeable NH or an unresolved olefinic/aromatic H); its 1.73 relative integral is consistent with 1H but exchangeable protons integrate unreliably.
- 3.00 was labelled "qd" by Mnova; the 1.3 Hz "q" component is at the noise limit, so treat it as a doublet at 8.5 Hz with fine structure.

If you tell me the structure (or the BMSE001314 compound identity), I will rescale the integrals to the true H count and assign the multiplets.

```json
{"peaks": [{"shift": 7.50, "range": [7.45, 7.58], "mult": "m", "J": [], "integral": 1.0}, {"shift": 5.70, "range": [5.66, 5.77], "mult": "t", "J": [2.0], "integral": 1.0}, {"shift": 4.14, "range": [4.09, 4.23], "mult": "ddd", "J": [15.1, 3.6, 1.7], "integral": 1.0}, {"shift": 4.01, "range": [3.95, 4.09], "mult": "ddd", "J": [12.7, 5.4, 2.6], "integral": 1.2}, {"shift": 3.63, "range": [3.59, 3.70], "mult": "s", "J": [], "integral": 3.0}, {"shift": 3.00, "range": [2.91, 3.06], "mult": "dq", "J": [8.5, 1.3], "integral": 1.1}, {"shift": 2.67, "range": [2.55, 2.77], "mult": "m", "J": [], "integral": 1.1}, {"shift": 2.39, "range": [2.34, 2.46], "mult": "m", "J": [], "integral": 1.0}, {"shift": 1.98, "range": [1.91, 2.07], "mult": "m", "J": [], "integral": 1.0}]}
```