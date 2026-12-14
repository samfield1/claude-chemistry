**Spectrum** (500 MHz, CDCl3, TMS at 0.00): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-184845/spectrum.png`

Processing notes:
- Advised Processing (FT, window, zero-fill), automatic phase (ph0 0.7), full-auto Whittaker baseline.
- The acquisition header says D2O, but the residual solvent line is CDCl3, confirmed by its 13C satellites (J 209 Hz). I reprocessed with solvent = CDCl3; CDCl3 sits at 7.260 and the TMS singlet falls at −0.009 ppm, so the two independent references agree to 0.01 ppm. No manual re-referencing needed (an earlier attempt to force TMS to 0.00 made the axis worse by 0.05 ppm and was discarded).
- Only aliphatic signals, 0.7–2.4 ppm, consistent with a C10 terpenoid ketone (the shift pattern — three methyl doublets plus a 2.35 ddd — matches menthone).

Integrals are normalized so the two clean methyl doublets are 3H each.

| δ (ppm) | range | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 2.35 | 2.38–2.29 | ddd | 12.9, 4.0, 2.2 | 1.0 |
| 2.07 | 2.18–1.99 | m | – | 2.6 |
| 1.88 | 1.99–1.79 | m | – | 2.5 |
| 1.64 | 1.65–1.63 | m (weak, on the 1.88/1.36 shoulder) | – | 0.1 |
| 1.36 | 1.44–1.27 | m | – | 1.7 |
| 0.99 | 1.03–0.95 | d (overlapped) | ~6.5 | 3.0 |
| 0.90 | 0.95–0.87 | d | 6.9 | 3.0 |
| 0.84 | 0.87–0.79 | d | 6.8 | 3.0 |

Caveats: the 1.64 line is a shoulder Mnova's multiplet analysis skipped; it is not a separate proton environment at this S/N and is better absorbed into the 1.79–1.99 / 1.27–1.44 envelopes. The 0.99 doublet is partly overlapped with the 0.90 one, so its J is approximate and the 2.07/1.88/1.36 envelopes carry ±0.2 H each. Total ≈ 17 H, consistent with 18 H after the overlapped-region losses.

```json
{"peaks": [{"shift": 2.35, "range": [2.29, 2.38], "mult": "ddd", "J": [12.9, 4.0, 2.2], "integral": 1.0}, {"shift": 2.07, "range": [1.99, 2.18], "mult": "m", "J": [], "integral": 2.6}, {"shift": 1.88, "range": [1.79, 1.99], "mult": "m", "J": [], "integral": 2.5}, {"shift": 1.64, "range": [1.63, 1.65], "mult": "m", "J": [], "integral": 0.1}, {"shift": 1.36, "range": [1.27, 1.44], "mult": "m", "J": [], "integral": 1.7}, {"shift": 0.99, "range": [0.95, 1.03], "mult": "d", "J": [6.5], "integral": 3.0}, {"shift": 0.90, "range": [0.87, 0.95], "mult": "d", "J": [6.9], "integral": 3.0}, {"shift": 0.84, "range": [0.79, 0.87], "mult": "d", "J": [6.8], "integral": 3.0}]}
```