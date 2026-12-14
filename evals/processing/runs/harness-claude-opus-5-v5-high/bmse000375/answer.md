# Processed spectrum

**Plot:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-183643/spectrum.png`
**Mnova document:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-183643/processed.mnova`

Processing (MestReNova): Advised Processing (window + FT + zero-fill), automatic phase (ph0 0.7, ph1 0.0), full-auto Whittaker baseline, GSD peak picking + automatic multiplet analysis. 500 MHz.

Two things I had to override, both worth knowing:

- **Solvent.** `acqus` says D2O. The spectrum has a singlet at 7.26 carrying ¹³C satellites with J = 209 Hz — that is residual CHCl₃, not HDO. I re-ran with `solvent='CDCl3'`. The sample is in CDCl₃.
- **Reference.** The raw axis was ~0.04 ppm high. TMS (sharp, S/N ≈ 1670) and the satellite-confirmed CHCl₃ line agree to within 0.01 ppm. I set **TMS = 0.00**; residual CHCl₃ then falls at 7.27 (vs. 7.26 lit), which is the cross-check. All shifts below are on that axis.

# Peak table

Integrals are scaled to 18 H. Mnova's automatic regions summed correctly but split the 1.8–2.2 ppm envelope at an arbitrary 2.00 ppm boundary and clipped the 1.65 ppm multiplet to a 0.02 ppm sliver; I merged/widened those two regions so the counts are whole protons. The envelope 2.20–1.78 integrates to 5.09 relative H, which rounds cleanly to 5 H.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 2.35 | 2.39–2.31 | ddd | 12.9, 4.0, 2.2 | 1 |
| 1.98 | 2.20–1.78 | m | – | 5 |
| 1.65 | 1.72–1.55 | m | – | 1 |
| 1.37 | 1.45–1.28 | m | – | 2 |
| 1.00 | 1.04–0.96 | d | ≈6.5 | 3 |
| 0.91 | 0.96–0.88 | d | 6.9 | 3 |
| 0.85 | 0.88–0.80 | d | 6.8 | 3 |

Not compound peaks: TMS 0.00 (s), residual CHCl₃ 7.27 (s).

Caveats, separated from the measurement: the 6.9 and 6.8 Hz couplings are Mnova's fits to resolved doublets. The 6.5 Hz for the 1.00 ppm doublet is my read of the doublet spacing — Mnova classified that region as "m" because the 1.00 and 0.91 doublets overlap, so treat it as approximate. Raw region integrals scatter ±15% (range truncation and methyl tails), so the whole-number assignment leans on the 18 H constraint.

**What the spectrum is:** three methyl doublets (9 H), one deshielded ddd at 2.35 with a 12.9 Hz geminal coupling, no signal below 2.4 ppm. That is menthone (C₁₀H₁₈O, 18 H, shown above); the 2.35 ddd is the equatorial H α to the ketone. This identification is inferred from the data — I did not verify the BMRB entry name for `bmse000375`, and the stereochemistry (which menthone diastereomer/enantiomer) cannot be determined from a 1H spectrum. The 18 H used for scaling follows from that inference; if the compound is something else the absolute integrals scale, but the ratios stand.

```json
{"peaks": [{"shift": 2.35, "range": [2.39, 2.31], "mult": "ddd", "J": [12.9, 4.0, 2.2], "integral": 1.0}, {"shift": 1.98, "range": [2.20, 1.78], "mult": "m", "J": [], "integral": 5.0}, {"shift": 1.65, "range": [1.72, 1.55], "mult": "m", "J": [], "integral": 1.0}, {"shift": 1.37, "range": [1.45, 1.28], "mult": "m", "J": [], "integral": 2.0}, {"shift": 1.00, "range": [1.04, 0.96], "mult": "d", "J": [6.5], "integral": 3.0}, {"shift": 0.91, "range": [0.96, 0.88], "mult": "d", "J": [6.9], "integral": 3.0}, {"shift": 0.85, "range": [0.88, 0.80], "mult": "d", "J": [6.8], "integral": 3.0}]}
```