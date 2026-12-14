**Processed** (MestReNova: Advised Processing → autophase ph0 1.1/ph1 2.1 → Whittaker auto baseline → referenced on DMSO-d6 2.509→2.500). 500 MHz, DMSO-d6.

Spectrum plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-171921/spectrum.png`
Processed document: `.../processed.mnova`

Reference check: a sharp singlet sits at −0.011 ppm. If that is TMS the axis is off by only 0.011 ppm, which is within the linewidth of everything else here, so I left the solvent referencing in place. No structure was supplied, so integrals are relative (Mnova normalisation), not scaled to an H count.

| δ (ppm) | range | mult | J (Hz) | integral (rel.) |
|---|---|---|---|---|
| 9.06 | 9.10–9.04 | t | 1.5 | 1.7 |
| 7.74 | 7.76–7.72 | d | 2.1 | 1.0 |
| 7.67 | 7.71–7.63 | m (overlapped) | — | 3.3 |
| 7.59 | 7.61–7.56 | d | 1.7 | 1.0 |
| 7.54 | 7.56–7.50 | dd | 8.4, 2.1 | 1.6 |
| 7.42 | 7.46–7.39 | m | — | 5.1 |
| 5.20 | 5.24–5.16 | dd | 7.8, 3.6 | 1.8 |
| 4.53 | 4.61–4.46 | m | — | 2.4 |
| 4.44 | 4.46–4.42 | s | — | 2.8 |

Excluded as non-compound: DMSO-d6 residual at 2.50 (quintet, which is why Mnova's multiplet fit failed there), and the 0.00/−0.01 singlet (TMS/grease). Water in DMSO near 3.3 should also be ignored if you see it on the plot.

Two label corrections to Mnova's output: the 7.67 "dt, 1.7/11.8" is an overlap of two aromatic signals, not a real dt (11.8 Hz is not an aromatic coupling), so I call it m; and the 4.44 "s" sits on the shoulder of the 4.53 multiplet, so its integral is soft. Give me the structure and I will scale the integrals to the proton count and assign them.

```json
{"peaks": [{"shift": 9.064, "range": [9.04, 9.10], "mult": "t", "J": [1.5], "integral": 1.7}, {"shift": 7.740, "range": [7.72, 7.76], "mult": "d", "J": [2.1], "integral": 1.0}, {"shift": 7.665, "range": [7.63, 7.71], "mult": "m", "J": [], "integral": 3.3}, {"shift": 7.593, "range": [7.56, 7.61], "mult": "d", "J": [1.7], "integral": 1.0}, {"shift": 7.536, "range": [7.50, 7.56], "mult": "dd", "J": [8.4, 2.1], "integral": 1.6}, {"shift": 7.419, "range": [7.39, 7.46], "mult": "m", "J": [], "integral": 5.1}, {"shift": 5.200, "range": [5.16, 5.24], "mult": "dd", "J": [7.8, 3.6], "integral": 1.8}, {"shift": 4.530, "range": [4.46, 4.61], "mult": "m", "J": [], "integral": 2.4}, {"shift": 4.445, "range": [4.42, 4.46], "mult": "s", "J": [], "integral": 2.8}]}
```