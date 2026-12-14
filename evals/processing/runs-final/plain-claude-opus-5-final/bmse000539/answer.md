## Processing

**Acquisition (from `acqus`)**: Bruker Avance, `zgpr` (1D with f1 presaturation), ¹H at 400.1319 MHz, D₂O, 306 K, SW = 4807.7 Hz (12.02 ppm), TD = 32768 (16384 complex), NS = 4, AQ = 3.4 s, DECIM 32 / DSPFVS 12.

Pipeline actually applied:

1. **Digital-filter / group delay**: grpdly = 72.125 pts (DECIM 32, DSPFVS 12) → first 72 points discarded; the residual 0.125-pt shift was absorbed into the first-order phase.
2. **Apodisation**: exponential, LB = 0.5 Hz (FID is fully decayed, so no truncation artefacts).
3. **Zero-fill** 16 k → 64 k, **FT**, reverse (Bruker convention).
4. **Phasing**: p0 = +164.1°, p1 = −32.8°. (Obtained by forcing the dispersion wings of three strong isolated lines — TSP, 3.72, 5.32 — to be symmetric; entropy/ACME autophase left a ~3° residual that produced visible one-sided wings.)
5. **Baseline**: order-8 Chebyshev fit through signal-free points (signal regions masked + dilated). Residual baseline over 8.5–9.5 ppm: 0 ± 312 (rms noise); max S/N ≈ 6 × 10⁴.
6. **Referencing**: the huge sharp singlet with ±59 Hz ¹³C satellites (¹J = 118 Hz, Si–CH₃) is the internal standard (TSP/DSS-d₆) → set to 0.000 ppm (axis was off by +0.021 ppm).

**Plot written to `spectrum.png`** (full spectrum + 4 insets with the integral regions shaded). Inline sketch (cube-root intensity scale, TSP at 0 dominates):

```
                                                                                                   |
                                 ^                  ^^                                            ||
                                 |                  ||                                            ||
         ^                       |                  ||                                            ||
       ^||                       |                  ||                        ^                  ^||^
       |||                      ^|                  ||                        |^  ^|   ^|       ||||
     ^^|||^^                  ^^|| ^              ^^|| ^             ^^       ||  ||   ||       |||||
========================================================================================================
8           7            6           5           4           3            2           1           0   ppm
```
Nothing above ~1 % of 1 H anywhere else (2.0–3.5, 4.0–5.1 incl. the presat hole at 4.70, 5.6–6.9, 7.9–9.5 are empty).

## Peaks, multiplicities, integrals

Integrals normalised so the four analyte resonances sum to 8 H (they come out 2:2:2:2 within 4 %). Line positions measured on the 0.073 Hz/pt grid; FWHM 2.4–4.4 Hz.

| δ (ppm) | region integrated (ppm) | mult | J (Hz) | integral | ≈ nH |
|---|---|---|---|---|---|
| 7.327 (lines 7.3672, 7.3489, 7.3342, 7.3304, 7.3097, 7.2939) | 7.273 – 7.389 | m (2nd-order) | ≈ 7.6 (ortho) | 1.89 | 2 H |
| 7.243 (lines 7.2622, 7.2380, 7.2182) | 7.176 – 7.273 | m (2nd-order) | ≈ 7.9 (ortho) | 1.96 | 2 H |
| 5.319 | 5.280 – 5.358 | s | – (¹J<sub>CH</sub> = 149.3 from satellites) | 2.08 | 2 H |
| 3.718 | 3.680 – 3.756 | s | – (¹J<sub>CH</sub> = 131.6) | 2.07 | 2 H |
| 1.635 | 1.610 – 1.662 | s (br, 7.2 Hz) | – | 0.11 | impurity |
| 1.255 | 1.238 – 1.272 | s | – | 0.04 | impurity |
| 0.000 | −0.030 – 0.030 | s | – (¹J<sub>CH</sub> = 118.2) | 6.79 | TSP/DSS-d₆ ref (9 H, independent conc.) |

Notes
- The aromatic envelope is one coupled spin system (7.18–7.39) that splits into two cleanly separated 2 H blocks (ratio 2.03 : 1.97); the overall pattern is *not* mirror-symmetric, so it is an ABCD (ortho-disubstituted ring) rather than an AA′BB′. Couplings are second-order, so the quoted J's are apparent line spacings (6.3–9.7 Hz observed, ortho ≈ 7.5–8 Hz).
- The two 2 H singlets with ¹J<sub>CH</sub> = 149 Hz (δ 5.32, Ar–CH₂–O) and 132 Hz (δ 3.72, Ar–CH₂–C=O) plus 4 ArH are consistent with a benzo-fused CH₂–O/CH₂–CO compound (e.g. isochroman-3-one type), but I'm only reporting the spectrum, not claiming the assignment.
- Pairs of weak lines at 7.46/7.44/7.04, 5.503/5.130, 3.881/3.552 and 0.146/−0.149 are ¹³C satellites (0.55 % each), not separate species; they are excluded from the integral windows (every window loses the same ~1 %, so ratios are unaffected).
- The aromatic integrals are ~5 % low relative to the CH₂ singlets; with a 5.4 s recycle (d1 2 s + AQ 3.4 s) this is the expected T₁ bias for ArH, not a baseline artefact.

```json
{"peaks": [{"shift": 7.327, "range": [7.273, 7.389], "mult": "m", "J": [7.6], "integral": 1.89}, {"shift": 7.243, "range": [7.176, 7.273], "mult": "m", "J": [7.9], "integral": 1.96}, {"shift": 5.319, "range": [5.28, 5.358], "mult": "s", "J": [], "integral": 2.08}, {"shift": 3.718, "range": [3.68, 3.756], "mult": "s", "J": [], "integral": 2.07}, {"shift": 1.635, "range": [1.61, 1.662], "mult": "s", "J": [], "integral": 0.11}, {"shift": 1.255, "range": [1.238, 1.272], "mult": "s", "J": [], "integral": 0.04}, {"shift": 0.0, "range": [-0.03, 0.03], "mult": "s", "J": [], "integral": 6.79}]}
```