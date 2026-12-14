**Spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-193853/spectrum.png` (Mnova document alongside it: `processed.mnova`).

Processing: Advised Processing (FT with the acquisition's apodization/zero-fill), automatic phase (ph0 −1.2, ph1 +0.1), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis. 500 MHz.

Two referencing/metadata fixes worth knowing about:
- The acqus header says **D2O**; the spectrum is **CDCl3** (singlet with 13C satellites, J = 209 Hz). I overrode the header.
- A sharp, strong singlet (S/N 780) is TMS. I referenced the axis to **TMS = 0.000**. On that axis residual CHCl3 falls at 7.230 rather than 7.26, i.e. there is a 0.03 ppm ambiguity between the two internal references; I took TMS because it does not drift with concentration, and because it puts the methyl at 2.33. If you prefer CHCl3 = 7.26, add 0.030 to every shift.

The data are **3-methylindole (skatole)**, C9H9N, 9 H: 5 aromatic CH + NH + CH3, with the 2.33 ppm 3H doublet (J ≈ 1.1 Hz, long-range to H2) and the narrow 6.95 multiplet (H2, coupled to NH and CH3) being diagnostic. Integrals are scaled to 9 H on that basis.

| # | δ (ppm) | Range (ppm) | Mult | J (Hz) | Integral (H) | Assignment |
|---|---------|-------------|------|--------|--------------|------------|
| 1 | 7.82 | 7.87–7.76 | br s | – | 1 | NH (broad; raw area 0.71) |
| 2 | 7.58 | 7.61–7.55 | dt | 7.9, 1.0 | 1 | H4 |
| 3 | 7.33 | 7.36–7.29 | dt | 8.0, 0.9 | 1 | H7 |
| 4 | 7.19 | 7.25–7.15 | ddd | 8.1, 7.0, 1.2 | 1 | H6 (overlaps residual CHCl3) |
| 5 | 7.12 | 7.15–7.08 | ddd | 8.0, 7.0, 1.1 | 1 | H5 |
| 6 | 6.95 | 6.97–6.92 | m (dq, 2.3, 1.2) | 2.3, 1.2 | 1 | H2 (to NH and CH3) |
| 7 | 2.33 | 2.36–2.28 | d | 1.1 | 3 | 3-CH3 |

Not compound: 1.53 ppm (H2O in CDCl3), 0.00 ppm (TMS), 7.23 ppm (residual CHCl3, inside region 4 — the raw area there, 1.08 H, is inflated by it).

Touch-ups I made to Mnova's automatic table: regions 4 and 5 were labelled "m"; both are resolved ortho/ortho/meta triplets-of-doublets and are reported as ddd (region 5's J values from the pre-reference run, where it was fitted as ddd 8.0, 7.0, 1.1). The 1.53 line Mnova skipped is water, removed from the compound list. Integrals rounded to whole H.

```json
{"peaks": [{"shift": 7.82, "range": [7.76, 7.87], "mult": "br s", "J": [], "integral": 1.0}, {"shift": 7.58, "range": [7.55, 7.61], "mult": "dt", "J": [7.9, 1.0], "integral": 1.0}, {"shift": 7.33, "range": [7.29, 7.36], "mult": "dt", "J": [8.0, 0.9], "integral": 1.0}, {"shift": 7.19, "range": [7.15, 7.25], "mult": "ddd", "J": [8.1, 7.0, 1.2], "integral": 1.0}, {"shift": 7.12, "range": [7.08, 7.15], "mult": "ddd", "J": [8.0, 7.0, 1.1], "integral": 1.0}, {"shift": 6.95, "range": [6.92, 6.97], "mult": "m", "J": [2.3, 1.2], "integral": 1.0}, {"shift": 2.33, "range": [2.28, 2.36], "mult": "d", "J": [1.1], "integral": 3.0}]}
```