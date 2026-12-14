## Processing

One pass in MestReNova: Advised Processing (apodisation, zero-fill, FT), automatic phase (ph0 −4.9, ph1 +2.3), full-auto Whittaker baseline, referenced on the solvent line (3.308 → 3.310 ppm). 500 MHz (BF1 499.84), `zgcppr` (composite-pulse presaturation, carrier at 4.70 ppm), NS = 16, AQ 1.50 s, header solvent MeOD.

Solvent check: the header is supported by the data — the 3.31 line shows the CHD₂OD quintet fine structure (line spacing ≈1.8 Hz), so no re-referencing was needed. The broad 5.01 line is HOD, partly bleached by the presaturation. No TMS/DSS line is present.

Spectrum: `…/spectra/1H-mnova-202713/spectrum.png` (processed document `processed.mnova` alongside it).

Because Mnova flagged two multiplets as "analysis skipped", I re-picked those regions from the raw FID independently; line positions agreed with Mnova to <0.001 ppm, so the table below is the Mnova analysis with my corrections to labels and integrals.

## Peak table

Integrals normalised to the 8.04 singlet = 1.00.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral | note |
|---|---|---|---|---|---|
| 8.04 | 8.07–8.00 | s (FWHM 2.4 Hz) | – | 1.00 | main component |
| 5.01 | 5.15–4.80 | br s (w½ ≈ 10 Hz) | – | 1.43 | HOD, presat-attenuated — solvent |
| 3.31 | 3.36–3.26 | quint | 1.7 | 0.60 | CHD₂OD residual — solvent |
| 2.16 | 2.18–2.10 | app d + weak third line (2.157/2.140/2.124) | 8.3 | 0.33 | minor component |
| 1.29 | 1.33–1.25 | app d + weak third line (1.297/1.280/1.264) | 8.6 | 0.14 | minor component |

Notes on the two aliphatic clusters: each is three lines evenly spaced by 8.2–8.6 Hz, but the line **intensities are not 1:1** (heights 12:4:1 at 2.15, 10:5:1 at 1.29; areas 0.179:0.105:0.039 and 0.066:0.053:0.014). They are therefore not a clean doublet, and most likely two overlapping minor species each (e.g. a singlet plus one line of a doublet) rather than one coupled multiplet. Mnova's "d, J = 8.3/8.5" takes only the two tallest lines; I would not report a J for these without a 2D or a re-run.

Rejected as artifacts, not listed: weak humps flanking the very intense 8.04 line at +41, −34 and ±83 Hz (1.8%, 1.6%, 0.7% of its height) — sidebands/baseline ripple on the dominant peak; they scale with peak height and are absent on the small peaks.

Interpretation (inferred, not verified): the sample is essentially a single one-proton-singlet compound at δ 8.04 in CD₃OD — formate/formic acid fits that shift — with ~10% and ~5% level aliphatic impurities (2.157 matches acetone in CD₃OD at 2.15; the 1.29 group is in the alkane/grease or lactate-CH₃ window). I did not confirm the identity; there is no other compound signal above 8× noise anywhere in 0–10 ppm.

```json
{"peaks": [
  {"shift": 8.04, "range": [8.00, 8.07], "mult": "s", "J": [], "integral": 1.00, "note": "main component"},
  {"shift": 5.01, "range": [4.80, 5.15], "mult": "br s", "J": [], "integral": 1.43, "note": "HOD, solvent"},
  {"shift": 3.31, "range": [3.26, 3.36], "mult": "quint", "J": [1.7], "integral": 0.60, "note": "CHD2OD, solvent"},
  {"shift": 2.16, "range": [2.10, 2.18], "mult": "m", "J": [8.3], "integral": 0.33, "note": "minor; lines 2.157/2.140/2.124, not 1:1"},
  {"shift": 1.29, "range": [1.25, 1.33], "mult": "m", "J": [8.6], "integral": 0.14, "note": "minor; lines 1.297/1.280/1.264, not 1:1"}
]}
```