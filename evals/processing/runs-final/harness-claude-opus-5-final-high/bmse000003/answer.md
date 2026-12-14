## Processing

One pass in MestReNova on `./bmse000003/1H`: Advised Processing (apodisation, zero-fill, FT), automatic phase (ph0 −0.4, ph1 0.0), full-auto Whittaker baseline, then referencing. 400 MHz, D2O.

- Solvent check: D2O confirmed by the strong HDO line at 4.81 ppm.
- Referencing: a sharp singlet sat at −0.016 ppm with S/N 36 — DSS/TSP, the normal internal standard for a D2O metabolite sample. Since HDO drifts with temperature, the axis was set on that singlet (+0.016 ppm applied). Known signals land where they should on that scale.
- Spectrum plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-185815/spectrum.png`
- Processed document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-185815/processed.mnova` (carries Mnova's own solvent reference, not the +0.016 re-reference)

I tried an independent peak sweep with my own FT in nmrglue as a cross-check for dropped lines; it was swamped by the HDO line and did not phase/reference usefully, so it confirmed nothing either way. The Mnova table below is the result I stand behind. Nothing was picked upfield of 2.45 ppm other than the standard at 0.00, so there is no methyl signal in this sample.

## Peak table

Integrals are relative, normalised so that the smallest multiplet = 1H; they sum to 8H. HDO (4.81) and DSS (0.00) are excluded.

| δ (ppm) | Range (ppm) | Mult. | J (Hz) | Integral |
|---|---|---|---|---|
| 7.97 | 7.99–7.95 | s | – | 1 |
| 6.29 | 6.33–6.25 | t (app. dd) | 6.9 | 1 |
| 4.61 | 4.65–4.57 | dt | 6.5, 3.5 | 1 |
| 4.12 | 4.16–4.08 | q (app.) | 3.8 | 1 |
| 3.78 | 3.85–3.70 | m (two overlapping dd, each ≈12.4, 4.1) | 12.4, 4.1 | 2 |
| 2.78 | 2.83–2.72 | dt | 13.7, 6.8 | 1 |
| 2.50 | 2.55–2.45 | ddd | 14.2, 6.5, 3.6 | 1 |

Changes I made to Mnova's automatic labels: the 3.78 ppm line was reported as a "qd" — it is a 2H AB pair of an ABX system (diastereotopic CH2, geminal J ≈ 12.4 Hz, vicinal ≈ 4 Hz), not a quartet of doublets. The 2.78/2.50 pair shares one geminal coupling; Mnova fitted it as 13.7 and 14.2 Hz, so the true value is ≈14 Hz and the small mismatch is fitting error, not two different couplings.

Structural read (inferred, not asked for): the set 6.29 (t, 6.9), 4.61, 4.12, 3.78 (2H), 2.78 and 2.50 is the classic 2'-deoxyribofuranose pattern of a 2'-deoxynucleoside (H1', H3', H4', H5'/H5'', H2'/H2''), with a single aromatic/base CH at 7.97. The absence of any 1.9 ppm methyl rules out thymidine. I am not naming the compound from the spectrum alone.

```json
{"peaks": [{"shift": 7.97, "range": [7.95, 7.99], "mult": "s", "J": [], "integral": 1.0}, {"shift": 6.29, "range": [6.25, 6.33], "mult": "t", "J": [6.9], "integral": 1.0}, {"shift": 4.61, "range": [4.57, 4.65], "mult": "dt", "J": [6.5, 3.5], "integral": 1.0}, {"shift": 4.12, "range": [4.08, 4.16], "mult": "q", "J": [3.8], "integral": 1.0}, {"shift": 3.78, "range": [3.70, 3.85], "mult": "m", "J": [12.4, 4.1], "integral": 2.0}, {"shift": 2.78, "range": [2.72, 2.83], "mult": "dt", "J": [13.7, 6.8], "integral": 1.0}, {"shift": 2.50, "range": [2.45, 2.55], "mult": "ddd", "J": [14.2, 6.5, 3.6], "integral": 1.0}]}
```