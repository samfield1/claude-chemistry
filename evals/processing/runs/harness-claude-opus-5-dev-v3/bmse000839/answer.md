## Spectrum

![1H, 500 MHz, CDCl₃](/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-163740/spectrum.png)

Processing (MestReNova): Advised Processing (FT with window/zero-fill), automatic phase (ph0 −5.0, ph1 +2.2), full-auto Whittaker baseline, referenced on residual CHCl₃ (7.287 → 7.260 ppm).

Reference check: the CDCl₃ singlet is confirmed by its ¹³C satellites (±104.5 Hz, ¹J = 209 Hz), and the sharp singlet at 0.012 ppm (TMS) agrees to within 0.01 ppm. No re-referencing applied.

Only signals between 0.95 and 2.74 ppm, no olefinic or exchangeable H. With a CH₃ doublet (6.2 Hz), two allylic CH₃ (~1.77 and ~1.99, J ≈ 1.4 Hz, tetrasubstituted alkene) and two mutually coupled α-keto protons at 2.70/2.48, this is pulegone (5-methyl-2-(propan-2-ylidene)cyclohexanone, C₁₀H₁₆O, 16 H); integrals are scaled to 16 H and sum to 16.0. The identification is inferred from the spectrum, not independently verified.

## Peak table

| δ (ppm) | range (ppm) | mult | J (Hz) | integral | assignment |
|---|---|---|---|---|---|
| 2.70 | 2.74–2.66 | dd (app. dt) | 15.4, 4.4 | 1H | C6-H_a (α to C=O) |
| 2.48 | 2.52–2.44 | ddd | 14.7, 3.8, 2.2 | 1H | C6-H_b |
| 2.24 | 2.30–2.18 | m (app. ddd ~13.6, 4.5, 2) | — | 1H | C3-H_a (allylic) |
| 1.97 | 2.05–1.90 | m, overlapping | — | 5H | =C(CH₃) (3H, d ~1.5) + C5-H + C3-H_b |
| 1.86 | 1.90–1.81 | m | — | 1H | C4-H_a |
| 1.77 | 1.79–1.75 | d (allylic) | 1.4 | 3H | =C(CH₃) |
| 1.32 | 1.39–1.26 | dddd | 13.0, 12.0, 10.5, 4.7 | 1H | C4-H_b |
| 0.99 | 1.03–0.95 | d | 6.2 | 3H | C5-CH₃ |

Touch-ups I made to Mnova's automatic output: the 19.0 Hz entry in the 2.24 multiplet is a fitting artefact from overlap with the 1.97 envelope (a geminal allylic CH₂ coupling should be ~13–14 Hz), so that signal is reported as a multiplet; the 2.70 signal is a dd whose two small couplings are near-equal, hence "app. dt"; the 1.97 region is an overlap of three environments and is not a single multiplet. The 0.012 ppm TMS singlet is excluded from the compound list.

```json
{"peaks": [
  {"shift": 2.70, "range": [2.66, 2.74], "mult": "dd", "J": [15.4, 4.4], "integral": 1.0},
  {"shift": 2.48, "range": [2.44, 2.52], "mult": "ddd", "J": [14.7, 3.8, 2.2], "integral": 1.0},
  {"shift": 2.24, "range": [2.18, 2.30], "mult": "m", "J": [], "integral": 1.0},
  {"shift": 1.97, "range": [1.90, 2.05], "mult": "m", "J": [], "integral": 5.0},
  {"shift": 1.86, "range": [1.81, 1.90], "mult": "m", "J": [], "integral": 1.0},
  {"shift": 1.77, "range": [1.75, 1.79], "mult": "d", "J": [1.4], "integral": 3.0},
  {"shift": 1.32, "range": [1.26, 1.39], "mult": "dddd", "J": [13.0, 12.0, 10.5, 4.7], "integral": 1.0},
  {"shift": 0.99, "range": [0.95, 1.03], "mult": "d", "J": [6.2], "integral": 3.0}
]}
```