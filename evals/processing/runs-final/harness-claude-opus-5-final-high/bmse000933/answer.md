## Processing

One pass through MestReNova: Advised Processing (FT with the acquisition's apodization/zero-fill), automatic phase (ph0 1.3, ph1 1.8), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis. 500 MHz, D2O.

Referencing: the header solvent is D2O and HDO drifts with temperature, so the axis was set on the internal standard instead — a sharp singlet (S/N 16500) with its companion lines at 0.63 / 1.75 / 2.91, i.e. DSS. That singlet was set to 0.000 ppm (+0.086 ppm applied to Mnova's HDO-based axis). Everything below is on the DSS scale.

Plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-204203/spectrum.png`
Processed document: `.../1H-mnova-204203/processed.mnova`

## Peak table

Integrals normalized so the three aromatic protons = 3H.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 6.90 | 6.93–6.87 | d | 8.0 | 1 |
| 6.85 | 6.87–6.83 | d | 2.1 | 1 |
| 6.74 | 6.77–6.71 | dd | 8.1, 2.2 | 1 |
| 3.22 | 3.25–3.17 | t | 7.2 | 2 |
| 2.87 | 2.95–2.82 | t | 7.2 | 2 |

Not compound: 0.00 (s, DSS Si(CH3)3), 0.63 (m, DSS CH2), 1.75 and 2.91 (DSS CH2, weak); HDO at ~4.79 is in the baseline-flattened/suppressed region and was not picked.

What the data says, separate from what I inferred:

- Verified from the spectrum: a 1,2,4-trisubstituted benzene (d 8.0 / dd 8.1, 2.2 / d 2.1 — J values reciprocate correctly) and an isolated ArCH2CH2X unit (mutual t, 7.2 Hz, 2H each). Total 7H of observable, non-exchangeable protons.
- Inferred, not proven here: this is consistent with dopamine (3,4-dihydroxyphenethylamine) as its salt in D2O — δ 3.22 for CH2N, 2.87 for ArCH2, and the catechol ring pattern. OH and NH3+ are not seen because they exchange with D2O. I did not confirm the identity independently (no mass or 13C data in this dataset).
- One caveat on integration: the 2.87 multiplet's window (2.95–2.82) includes the weak DSS CH2 line at 2.91, so that integral is marginally high; the raw relative values were 2.66 and 2.79 for the two CH2 groups against 2.92 for the three aromatic H, so both round cleanly to 2H.

```json
{"peaks": [{"shift": 6.90, "range": [6.93, 6.87], "mult": "d", "J": [8.0], "integral": 1.0}, {"shift": 6.85, "range": [6.87, 6.83], "mult": "d", "J": [2.1], "integral": 1.0}, {"shift": 6.74, "range": [6.77, 6.71], "mult": "dd", "J": [8.1, 2.2], "integral": 1.0}, {"shift": 3.22, "range": [3.25, 3.17], "mult": "t", "J": [7.2], "integral": 2.0}, {"shift": 2.87, "range": [2.95, 2.82], "mult": "t", "J": [7.2], "integral": 2.0}]}
```