## Processing

One pass in MestReNova on `./bmse000658/1H`: Advised Processing (zero-fill, apodization, FT), automatic phase (ph0 1.0°, ph1 2.4°), full-auto Whittaker baseline, then GSD peak picking + automatic multiplet analysis. 500 MHz, D2O.

Referencing: the header solvent (D2O) is confirmed by the strong HDO line at 4.85. There is a sharp singlet at −0.060 ppm with S/N 2876 whose partner lines at 2.91 and 0.63 identify it as **DSS**, not grease, so the axis was set on DSS = 0.000 (+0.060 ppm applied). HDO was not used as the reference because it drifts with temperature.

Spectrum (plot): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-201444/spectrum.png`
Processed document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-201444/processed.mnova`

## Peak table

Mnova's integrals are on an arbitrary normalisation (no structure was supplied). The four compound regions come out as 2.50 : 3.64 : 3.70 : 3.78, i.e. **2 : 3 : 3 : 3**, so I scaled to 11 H total.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 7.41 | 7.46–7.37 | m (second-order, app. t) | ~7.5 (ortho, not resolvable cleanly) | 2.0 |
| 7.35 | 7.37–7.31 | m (second-order) | ~7.5, ~1.7 | 3.0 |
| 3.74 | 3.77–3.70 | s | – | 3.0 |
| 3.66 | 3.68–3.60 | s | – | 3.0 |
| *8.02* | *8.03–8.01* | *s (br)* | – | *0.14 — impurity, not compound* |

Touch-ups I made to the automated output:
- Mnova labelled 7.344 a "td, J = 1.7, 6.1". A 2H/3H pair of a monosubstituted benzene at 500 MHz is a second-order AA'BB'C pattern; "td" is a fitting artefact. Reported as m.
- Mnova labelled 3.738 a "d, J = 4.0". The region is 0.07 ppm (35 Hz) wide and integrates 3 H, which a 4 Hz doublet cannot produce; this is a methyl singlet with GSD shoulders. Reported as s, as is its partner at 3.66.
- 4.87 (HDO) and the DSS lines (0.00, 2.91, 0.63) are solvent/standard and are excluded.
- 8.02 (0.14 H) is a minor downfield impurity; left out of the compound list.

What this says about the sample, inferred not verified: 5 aromatic H in a 2:3 pattern (monosubstituted benzene) plus two inequivalent 3 H singlets at 3.74/3.66 (O- or N-methyl range), 11 H total. Any single CH between roughly 4.7 and 5.0 would be buried under HDO and invisible, so the proton count is a floor, not a formula. Give me the expected structure and I can rescale the integrals to the true H count and check the assignment.

```json
{"peaks": [{"shift": 7.41, "range": [7.46, 7.37], "mult": "m", "J": [], "integral": 2.0}, {"shift": 7.35, "range": [7.37, 7.31], "mult": "m", "J": [], "integral": 3.0}, {"shift": 3.74, "range": [3.77, 3.70], "mult": "s", "J": [], "integral": 3.0}, {"shift": 3.66, "range": [3.68, 3.60], "mult": "s", "J": [], "integral": 3.0}]}
```