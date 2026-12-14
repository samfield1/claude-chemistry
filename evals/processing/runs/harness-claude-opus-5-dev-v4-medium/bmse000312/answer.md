## Processing

One pass in MestReNova on `./bmse000312/1H` (Bruker, 499.84 MHz → 500 MHz, D2O):

- Advised Processing (exponential apodisation, zero-fill, FT), automatic phase (ph0 +0.8°, ph1 0.0 — the FID was essentially in phase already), full-auto Whittaker baseline.
- Referencing: Mnova first referenced on HDO (4.639 → 4.790). The spectrum contains a sharp singlet (S/N 423) at 0.061 ppm on that axis, with partner CH2 multiplets at 2.97/1.81/0.69 — that is **DSS**, not grease. Since HDO drifts with temperature and DSS does not, the axis was re-referenced on the DSS singlet (−0.061 ppm). On the corrected axis HDO sits at 4.59, which is normal for this sample temperature.

Spectrum (plot): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-170111/spectrum.png`
Processed document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-170111/processed.mnova` (it carries Mnova's HDO reference, not the DSS re-reference; shift the axis by −0.061 if you reopen it).

## Peak table

No structure was supplied, so integrals are **relative** (not scaled to an H count). DSS (0.00 s, 2.91, 1.75, 0.63) and HDO (4.59) are excluded from the compound list.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (rel.) |
|---|---|---|---|---|
| 5.50 | 5.53–5.46 | d | 4.2 | 2.3 |
| 4.17 | 4.19–4.15 | s (br) | – | 1.8 |
| 3.68 | 3.69–3.66 | m | – | 0.07 (trace) |
| 3.51 | 3.52–3.49 | m | – | 0.17 (trace) |
| 1.61 | 1.66–1.57 | m | – | 11.4 |
| 1.52 | 1.55–1.48 | m | – | 10.1 |
| 1.24 | 1.27–1.21 | d | 4.8 | 1.1 |

Touch-ups I made to Mnova's automatic output, and why:

- Mnova split 1.66–1.57 into four "singlets" (1.639, 1.612, 1.589, 1.559). The 11–14 Hz line spacings are too large for a methyl long-range coupling and the lines are not a clean first-order set, so this is one unresolved CH2/CH envelope, reported as a single multiplet. Same for 1.55–1.48.
- The DSS CH2 multiplet at 1.75 overlaps the upfield edge of this region; the 1.66–1.57 integral is therefore an upper bound.
- 4.586 in the automatic list is the residual HDO line, removed.
- 1.24 is given as "d, 4.8" as Mnova found it, but only two lines are resolved and it sits on the shoulder of the 1.5 ppm envelope — treat the J as soft.
- 3.68 and 3.51 are at the 1 % level: impurity or minor component, not part of the main spin system.

The relative integrals (2.3 : 1.8 : 11.4 : 10.1 : 1.1) do not reduce to small whole numbers, which is consistent with more than one species in the tube (the two large aliphatic envelopes dominate while the 5.50/4.17 pair is much weaker). Give me the expected structure and I will rescale the integrals to the proton count and assign them.

```json
{"peaks": [{"shift": 5.50, "range": [5.46, 5.53], "mult": "d", "J": [4.2], "integral": 2.3}, {"shift": 4.17, "range": [4.15, 4.19], "mult": "s", "J": [], "integral": 1.8}, {"shift": 3.68, "range": [3.66, 3.69], "mult": "m", "J": [], "integral": 0.07}, {"shift": 3.51, "range": [3.49, 3.52], "mult": "m", "J": [], "integral": 0.17}, {"shift": 1.61, "range": [1.57, 1.66], "mult": "m", "J": [], "integral": 11.4}, {"shift": 1.52, "range": [1.48, 1.55], "mult": "m", "J": [], "integral": 10.1}, {"shift": 1.24, "range": [1.21, 1.27], "mult": "d", "J": [4.8], "integral": 1.1}]}
```