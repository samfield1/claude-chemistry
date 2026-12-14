## Processing

One `nmr_process` run (MestReNova: Advised Processing → auto phase ph0 −1.1°, ph1 +0.2° → full-auto Whittaker baseline → solvent reference), then one corrective call to put the sharp 0 ppm singlet exactly on 0.000.

Plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-193843/spectrum.png` (500 MHz, D2O).

Two checks needed judgement:

- **Missing HDO line.** The tool flagged that the D2O residual at 4.79 is absent. That is not a wrong header: `PULPROG = zgpr`, i.e. presaturation on the water resonance (O1 = 2349.7 Hz = 4.70 ppm, exactly on HDO). Solvent D2O stands; the water line is suppressed, and the 4.6–4.9 region is a suppression hole, not a baseline.
- **Sharp singlet at 0.043.** In D2O this is a water-soluble silyl standard (DSS/TSP type), not TMS, but it is still the 0.00 ppm reference, so I shifted the axis by −0.043 ppm. That moves the two aromatic multiplets from 7.770/7.514 to 7.727/7.471. No DSS methylene signals (0.6/1.7/2.9) are visible, so the standard is present only at trace level or is a TSP-type with no CH2.

I also tried an independent FT/phase in Python to pull line positions out of the two multiplets. It was noise- and phase-limited (it could not even find the 0 ppm standard) and I discarded it; the numbers below are Mnova's. Consequence: no reliable J values.

## Spectrum

1H NMR (500 MHz, D2O, water presaturation, ref. internal silyl standard 0.00 ppm): δ 7.73 (m, 2H), 7.47 (m, 2H).

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 7.73 | 7.76–7.66 | m (AA′BB′) | not extractable | 2.00 |
| 7.47 | 7.50–7.40 | m (AA′BB′) | not extractable | 2.00 |

Normalised to 4H total; raw relative integrals were 1.03 : 0.98, i.e. 1:1 within 3%.

Not compound signals: 0.00 (s, silyl reference standard, ~0.02 rel.) and a 0.03-rel. line at 7.26 (trace impurity; nothing in a D2O sample sits there from the solvent). Nothing above noise anywhere else in 0.3–12 ppm, and the 4.6–4.9 window is blanked by presaturation.

**Multiplicity call.** Both signals are ~45–50 Hz wide envelopes with internal structure that Mnova's multiplet analysis declined to fit, and the two 2H sets are only 128 Hz apart — that is a second-order AA′BB′ pattern, not two doublets. Writing "d, J = 8" here would be inventing a first-order fit. If you want real couplings, a resolution-enhanced (Gaussian) transform or a simple spin-system fit of the two 2H envelopes will give J(ortho) and J(meta); say the word and I'll do the fit on the saved document.

**Inferred, not verified:** 4 contiguous aromatic H in two equivalent pairs, no aliphatic and no exchangeable signals, in D2O — a symmetric ortho-disubstituted benzene (phthalate-like). I have not confirmed an identity, and the entry label `bmse000517` is not structural evidence I can check with the tools here.

```json
{"peaks": [{"shift": 7.73, "range": [7.66, 7.76], "mult": "m", "J": [], "integral": 2.0}, {"shift": 7.47, "range": [7.40, 7.50], "mult": "m", "J": [], "integral": 2.0}]}
```