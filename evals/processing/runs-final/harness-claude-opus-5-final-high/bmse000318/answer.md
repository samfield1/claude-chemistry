## Processing

One pass through MestReNova: Advised Processing (zero-fill, apodization, FT), automatic phase (ph0 +0.7, ph1 0.0), full-auto Whittaker baseline, then referencing. Header solvent D2O, 500 MHz.

Referencing note: Mnova first set the HDO line to 4.79 ppm, but there is a sharp, strong singlet at 0.022 ppm (S/N 274). In D2O that line is the internal standard (DSS/TSP, not TMS — TMS is insoluble in D2O; BMRB metabolite sets use DSS). HDO drifts with temperature, the standard does not, so the axis was moved −0.022 ppm to put the standard at exactly 0.000. All shifts below are on that axis.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-191037/spectrum.png`
Processed document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-191037/processed.mnova`

## Peak table

Integrals are Mnova's, normalised to the smaller vinyl doublet = 1.00H and rounded to whole protons (the raw values were 0.94 / 2.18 / 1.00 / 6.39, i.e. 1:2:1:6 within 7%).

| δ (ppm) | Range (ppm) | Mult | J (Hz) | Integral (H) |
|---|---|---|---|---|
| 7.19 | 7.23–7.16 | d | 15.9 | 1 |
| 6.71 | 6.74–6.68 | s | – | 2 |
| 6.30 | 6.33–6.26 | d | 15.9 | 1 |
| 3.81 | 3.84–3.78 | s | – | 6 |

Total 10 H.

What I verified vs. inferred: the shifts, the two 15.9 Hz doublets (reciprocal, so a genuine coupled pair) and the integral ratios come from the processed data. The 15.9 Hz pair is a *trans*-disubstituted alkene; a 2H aromatic singlet with a 6H OMe singlet means a symmetric 3,5-disubstituted (two equivalent OMe) ring — consistent with a sinapate-type cinnamoyl, but I did not confirm the identity against a structure and no 13C or exchangeable-H information is present here (COOH/OH are invisible in D2O).

Two caveats on the table itself: the 6.71 singlet is formally a narrow meta-coupled pair (J ≈ 2 Hz) that is not resolved at this linewidth, and its integral (2.18) sits on the high side, which usually means a small amount of unresolved intensity at its edges rather than a third proton. No solvent, water or grease lines were included in the compound list; HDO near 4.8 ppm and the 0.00 standard are excluded.

```json
{"peaks": [{"shift": 7.19, "range": [7.16, 7.23], "mult": "d", "J": [15.9], "integral": 1.0}, {"shift": 6.71, "range": [6.68, 6.74], "mult": "s", "J": [], "integral": 2.0}, {"shift": 6.30, "range": [6.26, 6.33], "mult": "d", "J": [15.9], "integral": 1.0}, {"shift": 3.81, "range": [3.78, 3.84], "mult": "s", "J": [], "integral": 6.0}]}
```