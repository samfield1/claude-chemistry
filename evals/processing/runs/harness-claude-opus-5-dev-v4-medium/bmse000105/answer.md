**Peak table**

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) | assignment |
|---|---|---|---|---|---|
| 8.65 | 8.69–8.60 | m (overlapped H2 + H6) | not resolved | 2 | pyridine H2, H6 |
| 8.04 | 8.07–8.03 | ddd | not extracted | 1 | pyridine H4 |
| 7.60 | 7.62–7.58 | dd | not extracted | 1 | pyridine H5 |
| 4.42 | 4.44–4.39 | t (app) | not extracted | 1 | H2′ (NCH, benzylic) |
| 3.80 | 3.84–3.77 | m | — | 1 | H5′a (NCH2) |
| 3.33 | 3.35–3.27 | m | — | 1 | H5′b (NCH2) |
| 2.75 | 2.77–2.72 | s | — | 3 | N‑CH3 |
| 2.59 | 2.64–2.55 | m | — | 1 | H3′a |
| 2.33 | 2.45–2.23 | m | — | 3 | H3′b + H4′a,b |
| (4.87) | 4.87–4.84 | — | — | (0.09) | residual HDO shoulder — solvent, not compound |

Notes on what I did and did not verify: the shifts, ranges and integrals come from Mnova's automatic peak picking/integration on the processed data. Mnova's multiplet analysis skipped the coupling extraction on every multiplet except the NCH3 singlet, so I am not quoting J values — the aromatic ones would be ~8 (H4–H5 ortho) and ~5.5 (H5–H6), but those are expectations for a 3‑substituted pyridinium, not measurements from this FID. The multiplicity labels above are the chemically expected ones (Mnova printed "m" for all of them); the 8.65 signal is genuinely two overlapped 1H resonances. 2.23–2.45 is a 3H overlapped envelope and cannot be split cleanly.

```json
{"peaks": [
  {"shift": 8.65, "range": [8.60, 8.69], "mult": "m", "J": null, "integral": 2.0},
  {"shift": 8.04, "range": [8.03, 8.07], "mult": "ddd", "J": null, "integral": 1.0},
  {"shift": 7.60, "range": [7.58, 7.62], "mult": "dd", "J": null, "integral": 1.0},
  {"shift": 4.42, "range": [4.39, 4.44], "mult": "t", "J": null, "integral": 1.0},
  {"shift": 3.80, "range": [3.77, 3.84], "mult": "m", "J": null, "integral": 1.0},
  {"shift": 3.33, "range": [3.27, 3.35], "mult": "m", "J": null, "integral": 1.0},
  {"shift": 2.75, "range": [2.72, 2.77], "mult": "s", "J": [], "integral": 3.0},
  {"shift": 2.59, "range": [2.55, 2.64], "mult": "m", "J": null, "integral": 1.0},
  {"shift": 2.33, "range": [2.23, 2.45], "mult": "m", "J": null, "integral": 3.0}
]}
```