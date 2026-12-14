## Processing

One pass in MestReNova: Advised Processing (apodisation, zero-fill, FT), automatic phase (ph0 −0.5, ph1 +0.2 — the FID was essentially in phase), full-auto Whittaker baseline, then referencing. 400 MHz, D2O.

Referencing: the header solvent (D2O) is confirmed by the strong HDO line at 4.80. There is a sharp singlet (S/N 73) at the low-field edge, which in D2O is the DSS/TSP internal standard; since HDO drifts with temperature, the axis is set from that line to 0.000 ppm (+0.010 ppm vs. the solvent reference). HDO then falls at 4.799, which is where it belongs.

Plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-190346/spectrum.png`
Mnova document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-190323/processed.mnova`

## Peak table

Integrals from the automated region integrals, normalised to the 3H methyl: 0.98 : 1.91 : 0.95 : 3.00 → 1 : 2 : 1 : 3, seven protons. Mnova returned all three aromatic signals as "m" with no J, so I measured the line positions and fitted Lorentzian multiplet models in those three windows (peak positions only, same processed data) to get the couplings.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 9.13 | 9.16–9.09 | br s | – (unresolved, lw 2.9 Hz) | 1 |
| 8.84 | 8.90–8.78 | m | two overlapped 1H doublets, ~8 and ~6 | 2 |
| 8.09 | 8.14–8.03 | dd | 7.9, 6.2 | 1 |
| 4.44 | 4.47–4.42 | s | – | 3 |

Not listed as compound: HDO at 4.80 (solvent, ~16H equivalent) and the standard singlet at 0.00 (DSS/TSP).

Notes, separating measured from inferred. Measured: all shifts, integral ratios, the dd at 8.09 (J = 7.9 and 6.2 Hz from a four-line fit, linewidth 2.1 Hz; total outer-line width 14.1 Hz). Inferred: the 8.84 signal is two coincident 1H multiplets; a two-doublet fit there is ill-conditioned (linewidth 3.9 Hz > the splittings) and returned 7.3/6.9 Hz, so I report it as "m" rather than quote those numbers. The 7.9/6.2 Hz pair at 8.09 implies its two partners are a d (J ≈ 6.2) and a d-like (J ≈ 7.9) hidden in that 8.84 envelope.

The pattern — 1H br s at 9.13, 2H at 8.84, 1H dd at 8.09, 3H s at 4.44 in D2O — is a 3-substituted N-methylpyridinium; it matches trigonelline (C7H7NO2), which is what BMRB entry bmse000152 would be expected to contain. That assignment is inferred from the spectrum, not verified against the entry metadata.

```json
{"peaks": [{"shift": 9.13, "range": [9.16, 9.09], "mult": "br s", "J": [], "integral": 1.0}, {"shift": 8.84, "range": [8.90, 8.78], "mult": "m", "J": [], "integral": 2.0}, {"shift": 8.09, "range": [8.14, 8.03], "mult": "dd", "J": [7.9, 6.2], "integral": 1.0}, {"shift": 4.44, "range": [4.47, 4.42], "mult": "s", "J": [], "integral": 3.0}]}
```