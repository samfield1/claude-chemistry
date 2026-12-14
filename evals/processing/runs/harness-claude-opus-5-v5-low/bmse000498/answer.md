## Processing

One pass through MestReNova (Advised Processing → auto phase ph0 0.9/ph1 −0.1 → full-auto Whittaker baseline → GSD peak picking + automatic multiplets).

Two corrections to the automation, both evidence-based:

- **Solvent: the header is wrong.** It says D2O, but there is a singlet at 7.30 with 13C satellites (J ≈ 209 Hz) — that is residual CHCl3. Spectrum is CDCl3, 500 MHz.
- **Reference.** In the raw axis, CHCl3 sat at 7.304 (should be 7.26) and the sharp singlet (S/N ~1800) at 0.037 (TMS, should be 0.00). Both independently say the axis was **+0.037 ppm high**, so I shifted everything by −0.037. (My second call double-corrected, applying solvent referencing *and* the TMS shift; the table below is the single, correct −0.037 axis.)

Plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-183430/spectrum.png` (document `processed.mnova` alongside it).

## Peak table

Integrals normalized to the 4.11 ppm carbinol CH = 1.00 H (no structure was supplied, so no absolute H scaling).

| δ (ppm) | range (ppm) | mult | J (Hz) | integral |
|---|---|---|---|---|
| 4.11 | 4.13–4.06 | q (app.) | 2.9 | 1.00 |
| 1.84 | 1.87–1.78 | dq | 13.8, 3.4 | 1.22 |
| 1.70 | 1.78–1.60 | m | – | 3.59 |
| 1.53 | 1.59–1.45 | dsept (app.) | 9.3, 6.6 | 0.99 |
| 1.26 | 1.30–1.21 | m | – | 2.19 |
| 1.09 | 1.13–1.04 | ddd | 14.1, 12.2, 2.5 | 1.23 |
| 0.89 | 0.98–0.80 | m (overlapping methyl d/s) | ~6.6 (unresolved) | 13.9 |

Notes a chemist should act on:
- The 1.26 and 1.30 "skipped signals" from the automation were merged into one region; the 0.96 fragment was merged into the 0.89 envelope.
- 0.00 ppm (TMS) and 7.26 (CHCl3) are excluded as non-compound lines.
- The 0.89 lump is clearly larger than the rest of the pattern implies (1.00 : 13.9). It is a stack of methyl doublets/singlets plus probably an aliphatic impurity; do not trust its integral as a single environment. Everything else is consistent with a saturated bicyclic/cyclohexyl secondary alcohol (narrow q-like CHOH at 4.11, J ≈ 3 Hz → equatorial/exo H).
- No exchangeable OH is listed; if there is one it is inside the 1.6–1.7 envelope (broad, concentration-dependent).

```json
{"peaks": [{"shift": 4.11, "range": [4.13, 4.06], "mult": "q", "J": [2.9], "integral": 1.00}, {"shift": 1.84, "range": [1.87, 1.78], "mult": "dq", "J": [13.8, 3.4], "integral": 1.22}, {"shift": 1.70, "range": [1.78, 1.60], "mult": "m", "J": [], "integral": 3.59}, {"shift": 1.53, "range": [1.59, 1.45], "mult": "dsept", "J": [9.3, 6.6], "integral": 0.99}, {"shift": 1.26, "range": [1.30, 1.21], "mult": "m", "J": [], "integral": 2.19}, {"shift": 1.09, "range": [1.13, 1.04], "mult": "ddd", "J": [14.1, 12.2, 2.5], "integral": 1.23}, {"shift": 0.89, "range": [0.98, 0.80], "mult": "m", "J": [], "integral": 13.9}]}
```