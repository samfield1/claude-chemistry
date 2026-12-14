## Processing

**Acquisition** (from `acqus`): 499.84 MHz ¹H, `zgcppr` (water presaturation), D₂O, SW = 6493.5 Hz (12.99 ppm), TD = 19478 (9739 complex, AQ = 1.50 s), digital filter group delay = 67.99.

Pipeline:
1. **Group-delay removal** (`remove_digital_filter`), 0.3 Hz exponential apodization, zero-fill 9.7k → 64k, FT, reverse.
2. **Phase** — automatic (ACME) phasing gave an inconsistent result, so I solved for the phase by requiring the four strongest lines to be purely absorptive: **p0 = −61.5°, p1 = −259.8°**. Check: Re/|S| = 1.000, 1.000, 0.999, 0.999 at 8.14 / 8.01 / 1.95 / 0.00 ppm.
3. **Baseline** — 9th-order polynomial fit over a signal-free mask (removed a ~−50 kunit roll), then local linear baselines inside each integration window.
4. **Referencing** — the dataset has no `procs`/SR, so I self-referenced on the sharp 9H singlet of the internal standard, which its ¹³C satellites (±59 Hz, ¹J<sub>CH</sub> = 118 Hz) confirm is a Si(CH₃)₃ group (DSS/TSP-type) → set to 0.000 ppm (= +0.197 ppm vs. the raw carrier axis).

Spectrum written to **`spectrum.png`** (full view + insets + ×70 aromatic view). Quick-look overview:

```
     sqrt intensity, ppm (right = upfield)
    |               # #                                                       #
    |               # #                                                       #
    |               # #                                                       #
    |               # #                                        #              #
    |             ##### #                 #                    # ##    #    #####
    +--------------------------------------------------------------------------------
          9           8         7        6        5       4      3     2     1      0
```
Lines are sharp: w½ = 1.14, 1.19, 1.04 and 0.89 Hz; S/N ≈ 19 000.

## Peak table

Integrals normalised to the 8.141 ppm proton = 1.00.

| # | δ (ppm) | range (ppm) | mult | J (Hz) | integral | assignment / note |
|---|---------|-------------|------|--------|----------|-------------------|
| 1 | 8.141 | 8.097 – 8.187 | s | – | 1.00 | aromatic CH (w½ 1.1 Hz) |
| 2 | 8.005 | 7.961 – 8.051 | s | – | 1.05 | aromatic CH (w½ 1.2 Hz) |
| 3 | 1.947 | 1.909 – 1.989 | m (8 lines) | ~2.2 (apparent spacing) | 0.12 | minor CH₂ component, span 17.7 Hz |
| 4 | 0.000 | −0.065 – 0.065 | s | – | 0.58 | Si(CH₃)₃ internal standard, 9H |
| 5 | 4.909 | 4.80 – 5.02 | s (br) | – | 0.04* | residual HDO, presaturated |

\*not quantitative — the solvent is saturated.

**Notes**
- The two aromatic singlets are 1:1 (within 5%) and show no resolvable ¹H–¹H coupling; each is flanked by ¹³C satellites at ±99 Hz (**¹J<sub>CH</sub> = 198 Hz**, 0.6% each), a value typical of an imidazole/purine-type N–CH. Satellites are deliberately *outside* the integration windows.
- The ~2% symmetric humps at ±5 Hz on the aromatic lines are lineshape (shim) artefacts, not couplings.
- Peak 3 shows only ~2 Hz splittings and ~0.12 relative area, i.e. a minor species (the small spacings look like H–D couplings of a partly deuterated component, e.g. the standard's chain).
- Referencing caveat: anchoring the Si(CH₃)₃ at 0.00 puts HDO at 4.91 ppm (slightly downfield of the usual 4.70–4.80). If you'd rather keep the raw carrier-based axis, subtract 0.197 ppm from every shift (→ 7.943, 7.808, 1.751, −0.197, 4.712).

```json
{"peaks": [{"shift": 8.141, "range": [8.097, 8.187], "mult": "s", "J": [], "integral": 1.0}, {"shift": 8.005, "range": [7.961, 8.051], "mult": "s", "J": [], "integral": 1.05}, {"shift": 1.947, "range": [1.909, 1.989], "mult": "m", "J": [2.2], "integral": 0.12}, {"shift": 0.0, "range": [-0.065, 0.065], "mult": "s", "J": [], "integral": 0.58}, {"shift": 4.909, "range": [4.8, 5.02], "mult": "s", "J": [], "integral": 0.04}]}
```