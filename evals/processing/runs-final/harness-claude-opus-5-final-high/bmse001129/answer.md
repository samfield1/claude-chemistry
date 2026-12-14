## Processing

MestReNova, one pass: Advised Processing (zero-fill/apodization/FT), automatic phase (ph0 1.4, ph1 3.0), full-auto Whittaker baseline, then referencing. 500 MHz, DMSO‑d6.

Referencing: the sample contains TMS (sharp singlet, S/N 141). Mnova's solvent reference put DMSO at 2.500 and left TMS at −0.013; I moved the axis +0.013 ppm so TMS = 0.000. Both readings agree to 13 ppb, so no ambiguity.

![spectrum](/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-210600/spectrum.png)
Plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-210600/spectrum.png` · Mnova doc: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-210600/processed.mnova`

## What the spectrum is

The 8-proton pattern is the coumarin signature: an AB pair at 7.92/6.23 with J = 9.4 Hz (H‑4/H‑3 of the 2H-chromen-2-one), two para-type aromatic singlets, one OMe, one exchangeable OH at 10.34. That is 7-hydroxy-6-methoxy-2H-chromen-2-one (scopoletin), C10H8O4, InChIKey RODXRVNMMDRFIK-UHFFFAOYSA-N — verified by `identity`, assignment inferred from the spectrum, not from a database record. ("scopoletin" is a trivial name and does not parse in OPSIN; the systematic name does.)

## Peak table

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) | assignment |
|---|---|---|---|---|---|
| 10.34 | 10.37–10.31 | s (br) | – | 1 | 7‑OH |
| 7.92 | 7.96–7.89 | d | 9.4 | 1 | H‑4 |
| 7.23 | 7.26–7.20 | s | – | 1 | H‑5 |
| 6.79 | 6.81–6.77 | s | – | 1 | H‑8 |
| 6.23 | 6.26–6.20 | d | 9.4 | 1 | H‑3 |
| 3.82 | 3.86–3.79 | s | – | 3 | 6‑OCH3 |

Changes I made to the automated table: Mnova printed 9.5 and 9.4 Hz for the two halves of the same doublet pair — one J, reported as 9.4 for both. Integrals were raw-normalised across everything in the spectrum, including water and impurity; against the OMe = 3H the compound lines come to 0.85, 0.93, 0.96, 0.74, 0.73, so each is 1H (the ~20% spread is integration-range/baseline, and the OH is additionally exchange-broadened). Rounded to whole H.

Removed from the compound list (not scopoletin):
- 3.38 — HDO
- 2.51 — DMSO‑d5 residual quintet
- 0.00 — TMS
- 1.73 (dt, 12.6, 4.1), 1.62 (dt, 13.1, 4.1), 1.24 (m), 1.04 (m), ~0.16 H each — a minor aliphatic impurity, roughly 15–20 mol% of a cyclohexane-type CH2 set (axial/equatorial geminal 12.6–13.1 Hz). I cannot name it from this spectrum alone; it is not part of the coumarin, whose only aliphatic resonance is the methoxy.

```json
{"peaks": [
  {"shift": 10.34, "range": [10.37, 10.31], "mult": "s", "J": [], "integral": 1.0},
  {"shift": 7.92,  "range": [7.96, 7.89],   "mult": "d", "J": [9.4], "integral": 1.0},
  {"shift": 7.23,  "range": [7.26, 7.20],   "mult": "s", "J": [], "integral": 1.0},
  {"shift": 6.79,  "range": [6.81, 6.77],   "mult": "s", "J": [], "integral": 1.0},
  {"shift": 6.23,  "range": [6.26, 6.20],   "mult": "d", "J": [9.4], "integral": 1.0},
  {"shift": 3.82,  "range": [3.86, 3.79],   "mult": "s", "J": [], "integral": 3.0}
]}
```