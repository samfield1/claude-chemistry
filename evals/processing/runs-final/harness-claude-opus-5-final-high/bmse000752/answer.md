## Processing

One pass through MestReNova on `./bmse000752/1H` (Bruker `zg`, TD 19478, SW 12.99 ppm, SF 499.84 MHz, NS 16, solvent flag CDCl3, 298 K): Advised Processing (apodisation + zero-fill + FT), automatic phase (ph0 −0.2, ph1 0.8), full-auto Whittaker baseline, then peak picking and multiplet analysis.

**Spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-202224/spectrum.png` (processed document `processed.mnova` in the same folder — open it to adjust integral limits by hand).

Referencing: Mnova set the solvent line 7.284 → 7.260, which puts the sharp singlet at 0.003 ppm, i.e. TMS is present (S/N 4.3 × 10⁴) and the axis is already on it. I kept that.

I did run an independent check in Python, because Mnova's automatic multiplet analysis skipped four of the six signals and fitted the aromatic region as a "qd, 2.6, 4.5 Hz", which is not a real pattern. Independent FT/phase/baseline put the three strong lines at 0.000, 4.597 and 7.444 ppm with CHCl3 falling at 7.258 ppm — the same spectrum Mnova produced, so the positions and the 2:1 integral ratio are confirmed by two routes.

## Peak table

Integrals normalised to the 4.60 doublet = 1.00. Two independent integrations give aromatic/4.60 = 2.03 and 2.08, so the ratio is 2.0 ± 0.1.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral | note |
|---|---|---|---|---|---|
| 7.444 | 7.40–7.49 | m | unresolved (lines at 2.0–5.1 Hz spacing) | 2.00 | compound |
| 4.597 | 4.56–4.63 | d | 3.2 | 1.00 | compound |
| 7.258 | 7.24–7.28 | s | – | 0.05 | residual CHCl₃ |
| 1.61 | 1.48–1.72 | br s | – | 0.05 | H₂O |
| 0.13 | 0.11–0.15 | s | – | 0.01 | impurity (grease-type) |
| 0.003 | −0.05–0.05 | s | – | 1.54 | TMS, internal standard |

Notes on the two compound signals:

- **7.444** spans only 12.6 Hz (6 lines: 3713.8, 3718.8, 3721.2, 3723.0, 3725.0, 3726.3 Hz). TMS FWHM is 1.66 Hz, so splittings below ~1.7 Hz are not resolved; "m" is the honest label. A 12-Hz-wide 2H signal means two near-degenerate protons with small couplings, not a spread-out phenyl.
- **4.597** is a clean two-line doublet, lines at 2296.4 and 2299.6 Hz, J = 3.2 Hz (Mnova fitted 3.3 Hz from the same lines).
- Lineshape is imperfect: both strong lines carry mild one-sided dispersive wiggles (−4% / +7% of peak height at ∓0.05 ppm around 7.444). These are lineshape artefacts, not sidebands or compound peaks; they are why the aromatic integral moves by a few percent with the limits chosen.

I have **not** scaled the integrals to an absolute proton count, because no structure was supplied. The spectrum contains only two compound resonances in a 2:1 ratio (most naturally 2H + 1H, or 4H + 2H); if you tell me the compound I will rescale and assign.

```json
{"peaks": [{"shift": 7.444, "range": [7.40, 7.49], "mult": "m", "J": [], "integral": 2.0}, {"shift": 4.597, "range": [4.56, 4.63], "mult": "d", "J": [3.2], "integral": 1.0}, {"shift": 7.258, "range": [7.24, 7.28], "mult": "s", "J": [], "integral": 0.05}, {"shift": 1.61, "range": [1.48, 1.72], "mult": "br s", "J": [], "integral": 0.05}, {"shift": 0.13, "range": [0.11, 0.15], "mult": "s", "J": [], "integral": 0.01}, {"shift": 0.003, "range": [-0.05, 0.05], "mult": "s", "J": [], "integral": 1.54}]}
```

(The last four entries are residual CHCl₃, water, a grease-type impurity and the TMS reference, not compound signals.)