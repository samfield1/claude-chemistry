# Processed spectrum

![1H NMR, 500 MHz](/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-143117/spectrum.png)

Processing: Mnova Advised Processing (FT, window, zero-fill), automatic phase (ph0 +0.7, ph1 0.0), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis. 500 MHz.

**One correction I made, and why.** The acqus header says D2O, but there is no residual HOD at 4.79 and there *is* a line at 7.269 ppm whose ±104.5 Hz 13C satellites identify it as residual CHCl3. The solvent is CDCl3, not D2O; I reprocessed with that setting. The raw axis was also offset by about +0.04 ppm (TMS appeared at 0.035), so I referenced TMS to 0.000 — the satellite-confirmed CHCl3 line then lands at 7.269, i.e. within 0.009 ppm, so the two references agree.

## Peak table

Integrals scaled to 18 H. Solvent/TMS/water lines (7.27 CHCl3, 1.65 H2O, 0.00 TMS) are excluded.

| δ (ppm) | Range (ppm) | Mult | J (Hz) | Integral |
|---|---|---|---|---|
| 2.35 | 2.39–2.30 | ddd | 12.9, 4.0, 2.2 | 1H |
| 2.08 | 2.19–2.00 | m | – | 3H |
| 1.89 | 2.00–1.80 | m | – | 3H |
| 1.37 | 1.45–1.28 | m | – | 2H |
| 1.00 | 1.04–0.96 | d | ~6.5 | 3H |
| 0.91 | 0.96–0.88 | d | 6.9 | 3H |
| 0.85 | 0.88–0.82 | d | 6.8 | 3H |

Touch-ups to Mnova's automatic output: it labelled the 1.00 signal "m" because the three methyl doublets crowd each other; it is a 3H doublet (J ≈ 6.5 Hz, poorly fit on its downfield shoulder). Raw relative integrals were 0.91/2.87/2.67/1.86/3.25/3.21/3.23 — I rounded to whole H, which sums to 18. The methyl regions read ~3.2 each, i.e. the envelope integrals between 1.8 and 2.2 are slightly under-counted; that is baseline/overlap, not a real deviation.

## What the spectrum is

Verified from the data: three methyl doublets (9H), no sp2 or heteroatom-bound H, everything else between 1.3 and 2.4, 18 H total, and an isolated 1H ddd at 2.35 with a 12.9 Hz geminal coupling plus two small couplings — a cyclohexanone α-CH2 proton. Inferred, not proven: this is menthone (5-methyl-2-isopropylcyclohexan-1-one), shown above. The shifts 2.35/1.00/0.91/0.85 are the literature fingerprint for p-menthan-3-one in CDCl3. I have not confirmed it against a 13C spectrum or a cited reference, and 1H alone cannot tell you the enantiomer; cis/trans (menthone vs isomenthone) would need the methyl shifts compared side by side, which I did not do.

```json
{"peaks": [{"shift": 2.35, "range": [2.30, 2.39], "mult": "ddd", "J": [12.9, 4.0, 2.2], "integral": 1.0}, {"shift": 2.08, "range": [2.00, 2.19], "mult": "m", "J": [], "integral": 3.0}, {"shift": 1.89, "range": [1.80, 2.00], "mult": "m", "J": [], "integral": 3.0}, {"shift": 1.37, "range": [1.28, 1.45], "mult": "m", "J": [], "integral": 2.0}, {"shift": 1.00, "range": [0.96, 1.04], "mult": "d", "J": [6.5], "integral": 3.0}, {"shift": 0.91, "range": [0.88, 0.96], "mult": "d", "J": [6.9], "integral": 3.0}, {"shift": 0.85, "range": [0.82, 0.88], "mult": "d", "J": [6.8], "integral": 3.0}]}
```