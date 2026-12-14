## What I did

One `nmr_process` call on `./bmse000312/1H` (Bruker, zgpr = single pulse with water presaturation, TD 32768, SW 14.01 ppm, SFO1 499.842 MHz, NS 4, solvent D2O):

- Advised Processing (window, zero-fill, FT), automatic phase (ph0 +0.8, ph1 0.0), full-auto Whittaker baseline.
- Referencing: the sharp singlet at 0.06 ppm is DSS (confirmed by its own CH2 multiplets at 2.91, 1.75, 0.63), so the axis was set to DSS = 0.000 rather than to the temperature-sensitive HDO line. Residual HDO then falls at 4.58, bleached and phase-distorted by the presaturation at 4.70 ppm.
- Plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-183349/spectrum.png` (processed document `processed.mnova` in the same folder; it carries Mnova's solvent reference, not the −0.061 ppm DSS correction).

I did **not** accept Mnova's automatic multiplet table: in the 1.2–1.7 ppm region GSD split two very sharp lines plus their weak neighbours into six "singlets" with integrals of 0.07–10, which is not interpretable. I re-read Mnova's own processed spectrum and re-grouped and re-integrated that region by line position and J; everything else is Mnova's. Linewidths are 1.3–2.0 Hz, so the line positions are solid.

**No structure was supplied, so integrals are relative areas, normalised to the 5.494 doublet = 1.00.** On that scale the two intense singlets at 1.516/1.612 come out at 4.44 and 4.40 — equal to each other (1:1) but not an integer ratio to the 5.49/4.17/3.69/3.50 set. This is a mixture, not one compound: a major component giving the 1:1 pair of sharp methyl-type singlets 48 Hz apart (the classic diastereotopic gem-dimethyl / isopropylidene signature), plus a minor, sugar-like component (anomeric-type d at 5.494, J = 4.2). If you give me the structure I will rescale the integrals to the H count.

There is no signal above 6 ppm (max 0.10 vs noise 0.015), i.e. nothing aromatic or olefinic.

## Peak table

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (rel.) | note |
|---|---|---|---|---|---|
| 5.592 | 5.570–5.610 | d | 4.1 | 0.05 | minor component |
| 5.494 | 5.483–5.508 | d | 4.2 | 1.00 | reference signal |
| 5.474 | 5.460–5.483 | d | 4.1 | 0.09 | minor component |
| 4.58 | 4.45–4.95 | — | — | (0.7) | residual HDO, presaturated — not quantitative |
| 4.266 | 4.245–4.285 | s | — | 0.05 | minor |
| 4.168 | 4.145–4.190 | s | — | 0.86 | sharp, FWHM 1.3 Hz |
| 3.688 | 3.640–3.730 | dd | 17.7, 8.4 | 0.12 | symmetric 4-line pattern |
| 3.498 | 3.475–3.535 | d | 7.0 | 0.13 | |
| 1.638 | 1.625–1.652 | s | — | 0.27 | |
| 1.612 | 1.599–1.625 | s | — | 4.40 | major |
| 1.588 | 1.578–1.599 | s | — | 0.62 | |
| 1.57 | 1.535–1.578 | m | — | 0.29 | |
| 1.516 | 1.508–1.535 | s | — | 4.44 | major; 48.0 Hz from 1.612 |
| 1.502 | 1.493–1.508 | s | — | 0.33 | |
| 1.481 | 1.470–1.493 | s | — | 0.18 | |
| 1.44 | 1.400–1.470 | m | — | 0.11 | |
| 1.385 | 1.375–1.395 | s | — | 0.03 | |
| 1.319 | 1.310–1.330 | s | — | 0.02 | |
| 1.237 | 1.225–1.250 | d | 4.8 | 0.45 | two lines, 1.5:1 intensity — may be two singlets rather than a doublet |
| 1.21 | 1.195–1.225 | m | — | 0.05 | |

Not compound signals (DSS internal standard): 0.000 (s, 9H), 0.63 (m, 2H), 1.75 (m, 2H), 2.91 (m, 2H). The 1.75 line sits inside the 1.6–1.8 clutter; I excluded it from the table above.

Two things worth your judgement at the bench: (i) the weak lines flanking the two intense singlets (1.48–1.50, 1.56–1.60, 1.64) are 3–14 % of their parents at irregular offsets (−12 to +20 Hz), so they are lineshape/shimming artefacts or genuine trace impurities, not protons of the major component — I have listed them but would not assign them; (ii) each strong line has a ~5 % copy ≈0.098 ppm (49 Hz) downfield, which is also why the 1.612/1.516 pair should be checked against a known structure before being called one gem-dimethyl group.

```json
{"peaks": [{"shift": 5.592, "range": [5.570, 5.610], "mult": "d", "J": [4.1], "integral": 0.05}, {"shift": 5.494, "range": [5.483, 5.508], "mult": "d", "J": [4.2], "integral": 1.0}, {"shift": 5.474, "range": [5.460, 5.483], "mult": "d", "J": [4.1], "integral": 0.09}, {"shift": 4.266, "range": [4.245, 4.285], "mult": "s", "J": [], "integral": 0.05}, {"shift": 4.168, "range": [4.145, 4.190], "mult": "s", "J": [], "integral": 0.86}, {"shift": 3.688, "range": [3.640, 3.730], "mult": "dd", "J": [17.7, 8.4], "integral": 0.12}, {"shift": 3.498, "range": [3.475, 3.535], "mult": "d", "J": [7.0], "integral": 0.13}, {"shift": 1.638, "range": [1.625, 1.652], "mult": "s", "J": [], "integral": 0.27}, {"shift": 1.612, "range": [1.599, 1.625], "mult": "s", "J": [], "integral": 4.4}, {"shift": 1.588, "range": [1.578, 1.599], "mult": "s", "J": [], "integral": 0.62}, {"shift": 1.57, "range": [1.535, 1.578], "mult": "m", "J": [], "integral": 0.29}, {"shift": 1.516, "range": [1.508, 1.535], "mult": "s", "J": [], "integral": 4.44}, {"shift": 1.502, "range": [1.493, 1.508], "mult": "s", "J": [], "integral": 0.33}, {"shift": 1.481, "range": [1.470, 1.493], "mult": "s", "J": [], "integral": 0.18}, {"shift": 1.44, "range": [1.400, 1.470], "mult": "m", "J": [], "integral": 0.11}, {"shift": 1.385, "range": [1.375, 1.395], "mult": "s", "J": [], "integral": 0.03}, {"shift": 1.319, "range": [1.310, 1.330], "mult": "s", "J": [], "integral": 0.02}, {"shift": 1.237, "range": [1.225, 1.250], "mult": "d", "J": [4.8], "integral": 0.45}, {"shift": 1.21, "range": [1.195, 1.225], "mult": "m", "J": [], "integral": 0.05}]}
```