## Processing

One pass in MestReNova on `./bmse000584/1H`: Advised Processing (FT with the acquisition parameters, window, zero-fill), automatic phase (ph0 −1.6, ph1 +0.2), full-auto Whittaker baseline, referenced on the DMSO-d6 residual (2.507 → 2.500 ppm). GSD peak picking + automatic multiplet analysis.

- Spectrum plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-184237/spectrum.png`
- Processed document (open to touch up by hand): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-184237/processed.mnova`

Checks: header solvent DMSO-d6 agrees with the observed residual quintet at 2.50 and the HDO line at 3.35; no TMS peak, so the solvent reference stands (a 7 ppb move). 500 MHz.

## Peak table (1H, 500 MHz, DMSO-d6)

Integrals normalised to one aromatic H (Mnova's relative value 1.78 = 1H); solvent and water rows removed from the compound list.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral |
|---|---|---|---|---|
| 9.97 | 10.00–9.93 | s (br, exchangeable) | – | 1H |
| 7.50 | 7.53–7.47 | dd | 8.2, 2.0 | 1H |
| 7.44 | 7.46–7.40 | d | 2.0 | 1H |
| 6.86 | 6.89–6.82 | d | 8.2 | 1H |
| 3.82 | 3.85–3.78 | s | – | 3H |

Not compound: 3.35 (HDO), 2.50 (DMSO-d5 quintet). The J reciprocity is clean — 8.2 Hz shared by 7.50/6.86, 2.0 Hz shared by 7.50/7.44.

## What the spectrum says (inferred, not asked for)

The 8.2/2.0 Hz pattern is a 1,2,4-trisubstituted benzene; one OCH3 (3H, 3.82); one broad exchangeable H at 9.97 (phenol in DMSO). The upfield aromatic doublet at 6.86 is ortho to a free phenol. This is consistent with vanillic acid (4-hydroxy-3-methoxybenzoic acid): nmrshiftdb2 experimental analogs give 6.85 for the H ortho to OH (r = 3), 7.39 for the meta-coupled H, and 3.85 for the OCH3. The COOH (expected ~12.4, br) is not in the picked list — either too broad or outside the integrated window, which is why only 7 of 8 H are accounted for. If you want it, re-examine the 11–13 ppm region with a wide manual integral.

A vanillin assignment is the main alternative but fits worse: its CHO/ArH would sit at ~9.75 with the dd/d pair near 7.33/7.38, 0.1 ppm upfield of what is observed here.

```json
{"peaks": [{"shift": 9.97, "range": [10.00, 9.93], "mult": "s", "J": [], "integral": 1.0}, {"shift": 7.50, "range": [7.47, 7.53], "mult": "dd", "J": [8.2, 2.0], "integral": 1.0}, {"shift": 7.44, "range": [7.40, 7.46], "mult": "d", "J": [2.0], "integral": 1.0}, {"shift": 6.86, "range": [6.82, 6.89], "mult": "d", "J": [8.2], "integral": 1.0}, {"shift": 3.82, "range": [3.78, 3.85], "mult": "s", "J": [], "integral": 3.0}]}
```