## Processing

One pass in MestReNova: Advised Processing (window + FT), automatic phase (ph0 0.6, ph1 0.1), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis. 500 MHz, D2O.

Referencing: Mnova first set the HDO line to 4.790 ppm, which left a sharp singlet at +0.046. In D2O that singlet is the internal standard (DSS/TSP — TMS itself is not water-soluble, but it is at 0.000 by convention either way), and it is a far better reference than HDO, which drifts with temperature and pH. I re-referenced that line to 0.000, shifting the whole axis by −0.046 ppm. All shifts below are on that axis.

Plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-191123/spectrum.png`
Processed document: `.../1H-mnova-191123/processed.mnova`

Integrals: Mnova's raw normalisation summed to 12.86 over the nine compound multiplets. I rescaled to 9 H (not 13 — in D2O the NH₂ and both OH exchange away), giving 0.77–1.18 per signal, i.e. 1 H each within the usual GSD/baseline error. The residual HDO at 4.75 is solvent, not compound, and is dropped from the table.

## Peak table

| δ (ppm) | range (ppm) | mult | J (Hz) | int (H) |
|---|---|---|---|---|
| 7.82 | 7.85–7.78 | d | 7.6 | 1 |
| 6.26 | 6.29–6.23 | t | 6.6 | 1 |
| 6.04 | 6.06–6.01 | d | 7.5 | 1 |
| 4.43 | 4.46–4.40 | dt | 6.6, 4.0 | 1 |
| 4.05 | 4.08–4.01 | dt (≈ m) | 5.2, 3.8 | 1 |
| 3.84 | 3.87–3.79 | dd | 12.4, 3.6 | 1 |
| 3.75 | 3.79–3.72 | dd | 12.5, 5.2 | 1 |
| 2.42 | 2.47–2.38 | ddd | 14.1, 6.5, 4.1 | 1 |
| 2.29 | 2.33–2.24 | dt | 13.9, 6.7 | 1 |
| 4.75 | 4.77–4.71 | — | — | HDO, solvent (excluded) |

Edits I made to Mnova's automatic output: dropped the 4.75 residual-water line from the compound list, put the larger J first in each multiplet, and rounded integrals to whole protons.

J reciprocity checks out: 7.6/7.5 for the two aromatic doublets; geminal 12.4/12.5 for the 3.84/3.75 pair; geminal 14.1/13.9 for the 2.42/2.29 pair.

## What the spectrum says (inferred, not verified against a standard)

Nine non-exchangeable protons, an AB pair of ring CH's with J = 7.6, an anomeric-type triplet at 6.26 (J = 6.6, flanked by a diastereotopic CH₂), one CH-O, one CH-O, and a diastereotopic OCH₂ — this is a 2'-deoxyribonucleoside of a pyrimidine. The H6/H5 pair at 7.82/6.04 (Δ 1.78) fits 2'-deoxycytidine; 2'-deoxyuridine would put H5 near 5.90 (Δ ≈ 1.97). Assignment on that basis: H6 7.82, H1' 6.26, H5 6.04, H3' 4.43, H4' 4.05, H5'a/H5'b 3.84/3.75, H2'a/H2'b 2.42/2.29. I have not confirmed the identity independently — no formula or standard was supplied with the FID.

```json
{"peaks": [{"shift": 7.82, "range": [7.78, 7.85], "mult": "d", "J": [7.6], "integral": 1.0}, {"shift": 6.26, "range": [6.23, 6.29], "mult": "t", "J": [6.6], "integral": 1.0}, {"shift": 6.04, "range": [6.01, 6.06], "mult": "d", "J": [7.5], "integral": 1.0}, {"shift": 4.43, "range": [4.40, 4.46], "mult": "dt", "J": [6.6, 4.0], "integral": 1.0}, {"shift": 4.05, "range": [4.01, 4.08], "mult": "dt", "J": [5.2, 3.8], "integral": 1.0}, {"shift": 3.84, "range": [3.79, 3.87], "mult": "dd", "J": [12.4, 3.6], "integral": 1.0}, {"shift": 3.75, "range": [3.72, 3.79], "mult": "dd", "J": [12.5, 5.2], "integral": 1.0}, {"shift": 2.42, "range": [2.38, 2.47], "mult": "ddd", "J": [14.1, 6.5, 4.1], "integral": 1.0}, {"shift": 2.29, "range": [2.24, 2.33], "mult": "dt", "J": [13.9, 6.7], "integral": 1.0}]}
```