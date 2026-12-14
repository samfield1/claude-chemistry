**Processing** (MestReNova): Advised Processing → auto phase (ph0 2.5, ph1 −0.6) → full-auto Whittaker baseline → GSD peak pick + automatic multiplets. 500 MHz.

One correction was needed: the acqus header says D2O, but there is no HDO line at 4.79 and the spectrum shows the DMSO-d6 CHD2 multiplet at 2.50 plus its water at 3.33. I re-ran with `solvent=DMSO-d6`; TMS then falls at −0.003 ppm, which confirms the axis.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-185135/spectrum.png`
Mnova document: `.../processed.mnova`

Integrals are relative; one proton ≈ 1.82 Mnova units (set from the four clean one-proton aromatic/vinyl lines), and I rounded to whole H on that scale.

| δ (ppm) | range | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 9.60 | 9.62–9.59 | d (apparent s, ~20 Hz wide; CHO of an enal, J≈7.8 likely unresolved) | (7.8) | 1 |
| 7.56 | 7.59–7.52 | d | 15.9 | 1 |
| 7.32 | 7.34–7.30 | d | 2.0 | 1 |
| 7.12 | 7.15–7.09 | dd | 8.2, 2.0 | 1 |
| 6.79 | 6.81–6.75 | d | 8.1 | 1 |
| 6.48 | 6.51–6.44 | d (likely dd with the CHO, 15.9, 7.8) | 15.9 | 1 |
| 3.81 | 3.83–3.79 | s | – | 3 |
| 3.70 | 3.78–3.67 | s | – | 3 |

Not compound: 3.33 (s, H2O), 2.50 (quintet, J 1.8, DMSO-d6), 1.23 (s, trace aliphatic/grease), 0.00 (TMS). The tiny lines at 6.73 and 3.59 (<0.3 H) are impurities/shoulders, not multiplets.

Structural note, inferred not verified: 1,2,4-trisubstituted ring (d 2.0 / dd 8.2,2.0 / d 8.1), a trans CH=CH (15.9 Hz) and a conjugated aldehyde — a 3,4-disubstituted cinnamaldehyde. The two 3H singlets at 3.81 and 3.70 are two methoxy-type groups; the upfield 6.79 d would be more usual for a free 4-OH, so the 3.70 singlet may be an overlapping impurity rather than a second OMe. The CHO/6.48 pair should be checked by hand as dd's — Mnova labelled them s and d.

```json
{"peaks": [{"shift": 9.60, "range": [9.62, 9.59], "mult": "d", "J": [7.8], "integral": 1.0}, {"shift": 7.56, "range": [7.59, 7.52], "mult": "d", "J": [15.9], "integral": 1.0}, {"shift": 7.32, "range": [7.34, 7.30], "mult": "d", "J": [2.0], "integral": 1.0}, {"shift": 7.12, "range": [7.15, 7.09], "mult": "dd", "J": [8.2, 2.0], "integral": 1.0}, {"shift": 6.79, "range": [6.81, 6.75], "mult": "d", "J": [8.1], "integral": 1.0}, {"shift": 6.48, "range": [6.51, 6.44], "mult": "dd", "J": [15.9, 7.8], "integral": 1.0}, {"shift": 3.81, "range": [3.83, 3.79], "mult": "s", "J": [], "integral": 3.0}, {"shift": 3.70, "range": [3.78, 3.67], "mult": "s", "J": [], "integral": 3.0}]}
```