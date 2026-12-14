Processed in MestReNova: FT with Advised Processing, autophase (ph0 −1.5, ph1 0.2), full-auto Whittaker baseline, GSD peak picking + multiplet analysis. Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-183706/spectrum.png`

One correction was needed: the acqus header says D2O, but there is no HDO line at 4.79 and there is a residual at 2.507 with an exchangeable NH at 10.63 — the solvent is DMSO-d6. Re-referenced to DMSO at 2.50.

The pattern (NH 10.63; ArH d 8.7 / d 2.4 / dd 2.5, 8.7 / indole H-2 d 2.5; OMe 3.75; two coupled CH2 at 2.80/2.71; broad NH2 1.35) is 5-methoxytryptamine, 14 H.

| δ (ppm) | range | mult | J (Hz) | integral |
|---|---|---|---|---|
| 10.63 | 10.68–10.57 | s (br, indole NH) | – | 1 |
| 7.22 | 7.25–7.18 | d | 8.7 | 1 |
| 7.08 | 7.10–7.05 | d | 2.4 | 1 |
| 6.99 | 7.01–6.95 | d | 2.5 | 1 |
| 6.70 | 6.74–6.67 | dd | 8.7, 2.5 | 1 |
| 3.75 | 3.79–3.70 | s | – | 3 |
| 2.80 | 2.84–2.75 | t | 7.2 | 2 |
| 2.71 | 2.75–2.67 | t | 7.2 | 2 |
| 1.35 | 1.42–1.28 | s (br, NH2) | – | 2 |

Notes: Mnova labelled the two CH2 as "m"; they are a mutually coupled A2X2 pair (t, ~7 Hz). The 1.35 and 10.63 integrals are exchange-broadened and only approximate.

```json
{"peaks": [
 {"shift": 10.63, "range": [10.57, 10.68], "mult": "s", "J": [], "integral": 1.0},
 {"shift": 7.22, "range": [7.18, 7.25], "mult": "d", "J": [8.7], "integral": 1.0},
 {"shift": 7.08, "range": [7.05, 7.10], "mult": "d", "J": [2.4], "integral": 1.0},
 {"shift": 6.99, "range": [6.95, 7.01], "mult": "d", "J": [2.5], "integral": 1.0},
 {"shift": 6.70, "range": [6.67, 6.74], "mult": "dd", "J": [8.7, 2.5], "integral": 1.0},
 {"shift": 3.75, "range": [3.70, 3.79], "mult": "s", "J": [], "integral": 3.0},
 {"shift": 2.80, "range": [2.75, 2.84], "mult": "t", "J": [7.2], "integral": 2.0},
 {"shift": 2.71, "range": [2.67, 2.75], "mult": "t", "J": [7.2], "integral": 2.0},
 {"shift": 1.35, "range": [1.28, 1.42], "mult": "s", "J": [], "integral": 2.0}
]}
```