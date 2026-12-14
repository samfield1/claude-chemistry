**Processing** (MestReNova, one pass): Advised Processing → autophase (ph0 1.3, ph1 1.8) → full-auto Whittaker baseline → referenced on residual CHCl3 at 7.260 ppm, confirmed by its ¹³C satellites (±104.5 Hz). A sharp singlet at −0.018 ppm is TMS/grease; since the satellite-verified solvent line says the axis is already correct, I left the reference alone rather than shifting by −0.018 ppm.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-174815/spectrum.png` (processed document `processed.mnova` in the same folder). All compound signals lie between 1.6 and 4.1 ppm — no aromatic or olefinic resonances; the only peaks above 4.1 ppm are CHCl3 and the 0 ppm reference.

**Peak table** (integrals normalised to the 4.01 ppm multiplet = 1.00; no structure was given, so these are relative, not absolute H counts). Mnova's multiplet analysis declined to fit J values on every signal — the lines are broad/overlapped envelopes, so I report them as multiplets without J rather than invent couplings.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (rel.) |
|---|---|---|---|---|
| 4.01 | 4.02–3.99 | m | – | 1.00 |
| 3.07 | 3.08–3.05 | m | – | 2.00 |
| 2.29 | 2.30–2.29 | m | – | 0.15 |
| 2.25 | 2.26–2.24 | m | – | 3.57 |
| 2.05 | 2.10–1.96 | m | – | 7.45 |
| 1.67 | 1.68–1.63 | m | – | 3.37 |

Two cautions: the 2.29 and 2.25 signals are almost certainly one multiplet split by the automatic picker (combined 3.72), and the integrals are strongly dependent on where the overlapping 1.96–2.30 envelope is cut. If you tell me the structure I will rescale to whole protons and re-cut the regions.

```json
{"peaks": [{"shift": 4.01, "range": [3.99, 4.02], "mult": "m", "J": [], "integral": 1.00}, {"shift": 3.07, "range": [3.05, 3.08], "mult": "m", "J": [], "integral": 2.00}, {"shift": 2.29, "range": [2.29, 2.30], "mult": "m", "J": [], "integral": 0.15}, {"shift": 2.25, "range": [2.24, 2.26], "mult": "m", "J": [], "integral": 3.57}, {"shift": 2.05, "range": [1.96, 2.10], "mult": "m", "J": [], "integral": 7.45}, {"shift": 1.67, "range": [1.63, 1.68], "mult": "m", "J": [], "integral": 3.37}]}
```