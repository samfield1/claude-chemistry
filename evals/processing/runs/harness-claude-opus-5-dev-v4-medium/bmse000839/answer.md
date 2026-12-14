**Spectrum** (500 MHz, CDCl₃; FT with Advised Processing, autophase ph0 −5.0 / ph1 +2.2, full-auto Whittaker baseline, referenced on the residual CDCl₃ singlet at 7.260 ppm — confirmed by its ¹³C satellites, ±104.5 Hz):

plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-172310/spectrum.png`
document: `.../processed.mnova`

Reference note: a very intense sharp singlet sits at −0.011 ppm (TMS or grease). The satellite-confirmed solvent line says the axis is already correct, so I left the reference on CDCl₃ and did not shift to the 0.00 line; the 11 ppb discrepancy is below anything that matters here.

**Peak table** (integrals scaled to the 1H multiplets; no structure was supplied, so they are relative, not absolute)

| δ (ppm) | range (ppm) | mult | J (Hz) | integral |
|---|---|---|---|---|
| 2.70 | 2.75–2.66 | dt | 15.4, 4.4 | 1H |
| 2.48 | 2.53–2.44 | ddd | 14.7, 3.8, 2.2 | 1H |
| 2.24 | 2.30–2.18 | dddd | 19.0, 13.6, 3.6, 1.8 | 1H |
| 1.97 | 2.05–1.90 | m (overlapped) | – | ~4–5H |
| 1.86 | 1.90–1.81 | m | – | 1H |
| 1.77 | 1.79–1.75 | d (allylic, br) | 1.4 | 3H |
| 1.32 | 1.39–1.26 | dddd (qd-like) | 13.0, 12.0, 10.5, 4.7 | 1H |
| 0.99 | 1.03–0.95 | d | 6.2 | 3H |

Touch-ups I made to the automated output: the 1.667 entry (0.17 rel.) is a shoulder on the 1.77 methyl, not a separate multiplet — I folded it out of the compound list; the TMS/grease singlet at −0.01 and the CDCl₃ peak at 7.26 are excluded. The 1.90–2.05 envelope is a genuine overlap of several ring protons and should not be read as a single multiplet.

What the data say about the compound (inferred, not verified): two methyl doublets-type signals (3H d, J = 6.2, methyl on a CH; 3H d, J ≈ 1.4, methyl on a trisubstituted/allylic carbon), a geminal pair at 2.70/2.48 with J ≈ 15 Hz next to a carbonyl, and ~16H total with no olefinic CH — consistent with a methyl-substituted cyclohexanone terpenoid, but I did not confirm a structure and no olefinic region signal was found to pin the alkene.

```json
{"peaks": [
  {"shift": 2.70, "range": [2.66, 2.75], "mult": "dt", "J": [15.4, 4.4], "integral": 1.0},
  {"shift": 2.48, "range": [2.44, 2.53], "mult": "ddd", "J": [14.7, 3.8, 2.2], "integral": 1.0},
  {"shift": 2.24, "range": [2.18, 2.30], "mult": "dddd", "J": [19.0, 13.6, 3.6, 1.8], "integral": 1.0},
  {"shift": 1.97, "range": [1.90, 2.05], "mult": "m", "J": [], "integral": 4.5},
  {"shift": 1.86, "range": [1.81, 1.90], "mult": "m", "J": [], "integral": 1.0},
  {"shift": 1.77, "range": [1.75, 1.79], "mult": "d", "J": [1.4], "integral": 3.0},
  {"shift": 1.32, "range": [1.26, 1.39], "mult": "dddd", "J": [13.0, 12.0, 10.5, 4.7], "integral": 1.0},
  {"shift": 0.99, "range": [0.95, 1.03], "mult": "d", "J": [6.2], "integral": 3.0}
]}
```