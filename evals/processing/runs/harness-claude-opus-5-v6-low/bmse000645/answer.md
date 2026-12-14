**Spectrum** (processed in MestReNova: Advised Processing → autophase (ph0 −3.1, ph1 0.2) → Whittaker auto baseline; referenced on TMS at 0.000, S/N 640; DMSO-d6, 400 MHz):

![plot] /home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-185132/spectrum.png

Peak table (integrals relative, normalized to the 1H aldehyde-type singlet; no structure given so they are not scaled to a formula):

| δ (ppm) | range (ppm) | mult | J (Hz) | integral |
|---|---|---|---|---|
| 9.94 | 9.97–9.92 | s | – | 0.9 |
| 8.29 | 8.32–8.26 | s (br) | – | 1.1 |
| 8.10 | 8.13–8.06 | dd | 7.2, 1.6 | 1.0 |
| 7.52 | 7.55–7.47 | ddd | 8.4, 7.2, 1.6 | 1.1 |
| 7.24 | 7.31–7.18 | m (2 overlapping ddd) | ~7.2, 1.3 | 2.5 |

Not compound: 3.35 (H2O), 2.51 (DMSO-d5 quintet), 0.00 (TMS) — removed from the list above. Mnova's "dtd, 17.7 Hz" at 7.24 is an artefact of fitting two overlapped aromatic protons as one multiplet; I relabelled it. The 8.29 singlet is broad and solvent-exchangeable in character (OH/NH), which is why its integral runs high.

```json
{"peaks": [
  {"shift": 9.94, "range": [9.92, 9.97], "mult": "s", "J": [], "integral": 0.9},
  {"shift": 8.29, "range": [8.26, 8.32], "mult": "s", "J": [], "integral": 1.1},
  {"shift": 8.10, "range": [8.06, 8.13], "mult": "dd", "J": [7.2, 1.6], "integral": 1.0},
  {"shift": 7.52, "range": [7.47, 7.55], "mult": "ddd", "J": [8.4, 7.2, 1.6], "integral": 1.1},
  {"shift": 7.24, "range": [7.18, 7.31], "mult": "m", "J": [], "integral": 2.5}
]}
```