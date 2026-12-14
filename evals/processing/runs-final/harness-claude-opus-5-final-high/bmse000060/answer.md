## What the data are

Bruker 1D, `zgcppr` (presaturation on the HDO line at 4.70 ppm), 499.84 MHz, D2O, NS = 16, TD = 19478 complex points, SW = 6493.5 Hz (11.20 → −1.80 ppm).

## Processing

`nmr_process` (MestReNova: Advised Processing → autophase → Whittaker baseline → solvent reference, then GSD picking + automatic multiplets) ran, and its spectrum is at
`/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-185815/spectrum.png`.

**I rejected its automatic multiplet table** for three reasons, all visible in its own output: it returned ph1 = 0.0 (the dataset needs a large first-order correction, GRPDLY = 68), its integral for the DSS singlet came out **negative** (−0.35), and it listed 13C satellites as compound peaks at 8.01/7.94. So I re-processed independently (digital-filter removal, 0.3 Hz exponential apodization, 64k zero-fill, FT, ACME autophase ph0 −27.2° / ph1 −34.8°, Whittaker-type baseline, referenced to the DSS Si(CH3)3 line at 0.000) and picked and integrated from that. My plots: `spectrum_full.png` (9 → −0.6 ppm) and `spectrum_aromatic.png` (8.25 → 7.90 ppm) in the session directory.

## What is actually in the spectrum

Only **two** compound resonances, both sharp singlets (FWHM 1.29 Hz, so no coupling is resolved):

- 8.141 ppm, 8.006 ppm, integrals 1.00 : 1.06
- Each carries 13C satellites at ±99.5 Hz (0.8 % of the parent each): **1J(C,H) ≈ 199 Hz** for both CH. That is diagnostic of N=CH–N carbons (purine H-2/H-8 type). Those four small lines at 8.337, 7.940, 8.201 and 7.804 ppm are satellites, not compound peaks — this is what the automated table mis-assigned. I did not identify the compound; the two-singlet, 1J ≈ 199 Hz pattern is consistent with a 2,8-unsubstituted purine, which is an inference, not a verified assignment.
- Everything else is the internal standard DSS (0.000 s 9H; CH2 at ~0.63, 1.88, 2.92) plus the presaturation notch at 4.70 ppm. The DSS CH2 integrals are distorted by the presat/baseline and are not quantitative. On the compound scale, the DSS 9H singlet integrates 0.58, i.e. the analyte is ~15× more concentrated than the standard per proton.
- Residual lines at 8.51 and 7.45 ppm are <0.1 % of the main peaks (impurities/noise); not tabulated.

## Peak table

1H NMR (500 MHz, D2O, DSS 0.00 ppm):

| δ (ppm) | range (ppm) | mult | J (Hz) | integral |
|---|---|---|---|---|
| 8.141 | 8.19–8.10 | s | – (1J(C,H) 199 from satellites) | 1.00 (1H) |
| 8.006 | 8.06–7.96 | s | – (1J(C,H) 199 from satellites) | 1.06 (1H) |
| ~2.92, ~1.88, ~0.63 | – | m | – | DSS CH2 (standard, distorted by presat) |
| 0.000 | 0.08–−0.08 | s | – | 9H, DSS Si(CH3)3 (reference) |

JSON below contains the two compound peaks only; the DSS lines are excluded as internal standard.

```json
{"peaks": [{"shift": 8.141, "range": [8.10, 8.19], "mult": "s", "J": [], "integral": 1.0}, {"shift": 8.006, "range": [7.96, 8.06], "mult": "s", "J": [], "integral": 1.06}]}
```