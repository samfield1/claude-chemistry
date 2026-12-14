**Spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-163137/spectrum.png` (Mnova document alongside it: `processed.mnova`)

Processing: Advised Processing (apodization/zero-fill/FT), automatic phase (ph0 −0.9°, ph1 +0.1°), full-auto Whittaker baseline, then GSD peak pick + automatic multiplet analysis. 500 MHz.

**Two corrections to the raw file I had to make, both worth knowing:**

1. The acqus header says **D2O**, and the solvent check flagged that no HDO line at 4.79 exists. The real solvent is **acetone-d6**: the 10.4-relative-integral multiplet at 2.05 is the CD3 residual quintet, and referencing it to 2.050 shifted the axis by only 0.017 ppm. Nothing in the spectrum belongs to D2O.
2. Consequently the **H2O line of acetone-d6 (≈2.84 ppm) sits under the 2.75–2.89 multiplet**. That region integrates to 3.7 H where the compound only has 2; the excess is water, not substrate.

**Identity (inferred, not verified against a reference spectrum):** estrone, C18H22O2, 22 H. The 1,2,4-pattern at 7.10/6.60/6.54, the benzylic 2 H at 2.82, the single 3 H singlet at 0.89, and the absence of any CH–OH near 3.6 ppm (which would make it estradiol) all fit. I used that structure only to scale the integrals to 22 H.

**Peak table** (integrals rounded to whole H; the 2.75–2.89 and 1.97–2.14 raw values are corrected for water and solvent as described):

| δ (ppm) | range | mult | J (Hz) | H | assignment |
|---|---|---|---|---|---|
| 7.95 | 7.93–7.97 | br s | – | 1 | ArOH (exchangeable; raw integral 0.6, partially exchanged) |
| 7.10 | 7.07–7.13 | d | 8.5 | 1 | H1 |
| 6.60 | 6.57–6.63 | dd | 8.4, 2.6 | 1 | H2 |
| 6.54 | 6.52–6.57 | d | 2.6 | 1 | H4 |
| 2.82 | 2.75–2.89 | m | – | 2 | H6α/H6β (overlaps H2O) |
| 2.40 | 2.31–2.48 | m | – | 2 | H16β, H11 |
| 2.20 | 2.17–2.24 | m | – | 1 | H9 |
| ~2.03 | 1.97–2.14 | m | – | 3 | H7α, H11′, H15 — **obscured by the acetone-d6 quintet**; integral by difference |
| 1.83 | 1.78–1.89 | m | – | 1 | H15′ |
| 1.59 | 1.47–1.71 | m | – | 3 | H8, H12, H16α |
| 1.40 | 1.33–1.46 | m | – | 3 | H7β, H12′, H14 |
| 0.89 | 0.87–0.91 | s | – | 3 | C18 H3 |

Where I overrode Mnova: it called 7.10 a "dd, 1.1/8.5" (the 1.1 Hz is the unresolved meta coupling, so it reads as a d), called 6.54 a "t, 1.8" (it is the meta-coupled d, J ≈ 2.6, matching the 6.60 dd), and fitted 2.20 as "t" with J = 10.6 in one pass and 8.7 in the next — an unstable fit, so I report it as m. The 1.97–2.14 integral and the 2.75–2.89 integral are the only numbers not taken directly from the automated table.

Caveat: the three protons near 2.03 are unquantifiable in this dataset. A re-run in CDCl3 or DMSO-d6 would move the solvent line off them.

```json
{"peaks": [
  {"shift": 7.95, "range": [7.93, 7.97], "mult": "br s", "J": [], "integral": 1.0},
  {"shift": 7.10, "range": [7.07, 7.13], "mult": "d", "J": [8.5], "integral": 1.0},
  {"shift": 6.60, "range": [6.57, 6.63], "mult": "dd", "J": [8.4, 2.6], "integral": 1.0},
  {"shift": 6.54, "range": [6.52, 6.57], "mult": "d", "J": [2.6], "integral": 1.0},
  {"shift": 2.82, "range": [2.75, 2.89], "mult": "m", "J": [], "integral": 2.0},
  {"shift": 2.40, "range": [2.31, 2.48], "mult": "m", "J": [], "integral": 2.0},
  {"shift": 2.20, "range": [2.17, 2.24], "mult": "m", "J": [], "integral": 1.0},
  {"shift": 2.03, "range": [1.97, 2.14], "mult": "m", "J": [], "integral": 3.0},
  {"shift": 1.83, "range": [1.78, 1.89], "mult": "m", "J": [], "integral": 1.0},
  {"shift": 1.59, "range": [1.47, 1.71], "mult": "m", "J": [], "integral": 3.0},
  {"shift": 1.40, "range": [1.33, 1.46], "mult": "m", "J": [], "integral": 3.0},
  {"shift": 0.89, "range": [0.87, 0.91], "mult": "s", "J": [], "integral": 3.0}
]}
```