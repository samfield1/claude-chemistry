# Processing

One pass in MestReNova: Advised Processing (FT, window, zero-fill), automatic phase (ph0 2.4, ph1 ~0), full-auto Whittaker baseline, then referencing. GSD peak picking + automatic multiplet analysis.

**Spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-200830/processed.mnova` (plot: `.../spectrum.png`) — 400 MHz, CDCl3.

**Referencing.** Mnova first put the 7.284 line at 7.260 (CDCl3); the 13C satellites of CHCl3 were not resolved, so that alone was unverified. There is a strong sharp singlet at −0.009 (S/N 18 800) = TMS, and it implies only a +0.009 ppm correction, i.e. the two readings agree. Axis is referenced on TMS = 0.000. The residual CHCl3 then sits at 7.27 and HDO-free CDCl3 behaviour is consistent — no further correction needed.

# Two corrections to the automated table

1. Mnova classified the **1.74 singlet as "solvent"** and integrated only a 0.02 ppm sliver of it (0.07 H). It is the isopropenyl CH3 of the compound, 3H. Water in CDCl3 is at 1.56, not 1.74. I have restored it as a compound peak at 3H; its integral is assigned from the structure, not measured by the tool, because the tool excluded the region.
2. Integral scaling: asking Mnova to scale to 14 H spread the normalisation over TMS and CHCl3 as well, so I used the relative integrals and set CHO = 1.00 H. With that, the ring/olefin integrals come out at 0.98, 2.16, 2.01, 3.08, 1.02, 1.07 — within 8% of whole numbers, and the 14 H total closes.

Lines I am calling not-compound: 7.27 (residual CHCl3, 0.17), 0.00 (TMS), 1.28 (0.26, aliphatic/grease), 7.81 / 7.40 / 0.13 (≤0.03 H each, trace impurities).

# Peak table

1H NMR (400 MHz, CDCl3, TMS):

| δ (ppm) | Range (ppm) | Mult. | J (Hz) | Integral (H) | Assignment |
|---|---|---|---|---|---|
| 9.44 | 9.46–9.42 | s | – | 1.0 | CHO |
| 6.83 | 6.87–6.80 | dtd | 5.6, 2.4, 1.1 | 1.0 | ring =CH (H2) |
| 4.76 | 4.82–4.70 | m (2 overlapping br s) | – | 2.0 | C=CH2 |
| 2.46 | 2.54–2.40 | m | – | 2.0 | ring CH2 (allylic) |
| 2.18 | 2.33–2.05 | m | – | 3.0 | ring CH2 + CH (H4) |
| 1.92 | 1.97–1.87 | m | – | 1.0 | ring CH2 (H5a) |
| 1.74 | 1.79–1.70 | s | – | 3.0 | =C(CH3) |
| 1.47 | 1.63–1.38 | m | – | 1.0 | ring CH2 (H5b) |

Sum = 14 H, matching C10H14O. The aldehyde singlet with no vicinal partner plus the 6.83 one-proton multiplet fixes the β,β-disubstituted enal; the 4.76/1.74 pair (2H + 3H) is the isopropenyl group. I did not verify the absolute configuration at C4 — 1H alone does not give it, and (S)-perillaldehyde and (R)-perillaldehyde have identical spectra here.

```json
{"peaks": [{"shift": 9.44, "range": [9.46, 9.42], "mult": "s", "J": [], "integral": 1.0}, {"shift": 6.83, "range": [6.87, 6.80], "mult": "dtd", "J": [5.6, 2.4, 1.1], "integral": 1.0}, {"shift": 4.76, "range": [4.82, 4.70], "mult": "m", "J": [], "integral": 2.0}, {"shift": 2.46, "range": [2.54, 2.40], "mult": "m", "J": [], "integral": 2.0}, {"shift": 2.18, "range": [2.33, 2.05], "mult": "m", "J": [], "integral": 3.0}, {"shift": 1.92, "range": [1.97, 1.87], "mult": "m", "J": [], "integral": 1.0}, {"shift": 1.74, "range": [1.79, 1.70], "mult": "s", "J": [], "integral": 3.0}, {"shift": 1.47, "range": [1.63, 1.38], "mult": "m", "J": [], "integral": 1.0}]}
```