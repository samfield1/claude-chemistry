## Processing

**Acquisition (from `acqus`)**: `zg`, 400.13 MHz (SFO1 = 400.131881 MHz), SW = 4807.69 Hz (12.02 ppm), TD = 32768 (16 384 complex), AQ = 3.41 s, D1 = 5 s, NS = 1, solvent D₂O, TE = 306 K, DSPFVS 12 / DECIM 32.

**Pipeline**
1. **Digital filter**: group delay = 72.125 pts → first 72 points dropped (residual fractional shift absorbed into the first‑order phase).
2. **Apodization**: exponential, LB = 0.3 Hz; **zero‑fill** 16 k → 64 k; **FT**, reversed to ppm (axis from SFO1/BF1 ⇒ carrier = 4.700 ppm, which sits exactly on HDO).
3. **Phase**: ACME alone was dragged off by the 3.6 M‑high HDO line, so I phased on the data itself: the absorption/dispersion balance was measured at 5 isolated lines (7.75, 4.70, 3.27, 3.10, −0.13 ppm). The local phases are linear in frequency to <2°, giving **p0 = −27°, p1 = −89°** (cross‑checked by a line‑symmetry criterion — same answer).
4. **Baseline**: signal regions masked (5σ + 400‑pt dilation, HDO ±0.5 ppm), cubic spline through bin medians of the signal‑free points, subtracted. Residual baseline ≈ 5 (noise σ ≈ 186) — i.e. flat.
5. **Integration**: symmetric ±0.05 ppm windows with a local linear baseline from the window edges. Ratios are stable to ±1 % for half‑widths 0.03–0.08 ppm and agree with a Lorentzian + dispersion deconvolution (1 : 2.81 : 2.73 : 2.71).

Files written: `spectrum.png` (full spectrum + 4 expansions, integrated regions shaded), `final_spec.npy`, `final_ppm.npy`.

```
^                                                           
                                                |               ^ ^
                                                |               | |          HDO (truncated)
                                                |          ^    | |             at 4.70
                                                |          |    | |
                                                |          |    | |
              ^                                 |         ^|    | |
              |                                 |         ||    | |
              |                                 |^        ||    | |
^^^^^^^^^^^^^^|^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^||^^^^^^^^||^^^^|^|^^^^^^^^^^^^^^^^
9          8          7          6          5           4          3          2          1          0  ppm
```

**Lineshape note:** every line carries a small intensity‑proportional asymmetric foot (≈+3 % tail to low ppm, ≈−4 % lobe to high ppm, zero net area — it fits as a *purely dispersive* 5–25 Hz component, i.e. a shim/field‑drift artefact, not a coupling). Symmetric integration windows cancel it.

## Peaks

All four solute lines are sharp singlets (FWHM 1.7–2.4 Hz); no resolved J anywhere in the spectrum.

| δ (ppm) | range (ppm) | mult. | J (Hz) | integral | ≈ H | FWHM |
|---|---|---|---|---|---|---|
| 7.748 | 7.698 – 7.798 | s | – | 1.00 | 1 H | 2.4 Hz |
| 3.751 | 3.701 – 3.801 | s | – | 2.83 | 3 H | 2.1 Hz |
| 3.270 | 3.220 – 3.320 | s | – | 2.85 | 3 H | 1.7 Hz |
| 3.102 | 3.052 – 3.152 | s | – | 2.81 | 3 H | 1.7 Hz |

Excluded / trace: **HDO 4.700** (≈12 H‑equivalents, truncated in the plot); trace singlets at 3.93, 3.57, 3.45, 2.92, 2.79 ppm (each ≤1.5 % of 1 H) and a sharp line at **−0.13 ppm** (0.04 H‑equiv.).

**Interpretation:** 1 : 3 : 3 : 3 — one lone aromatic H plus three N‑CH₃ singlets, with spacings (0.481 and 0.168 ppm) matching 1,3,7‑trimethylxanthine (caffeine: H‑8, N7‑, N3‑, N1‑CH₃).

**Referencing caveat:** no `procs`/SR was supplied, so the axis is the acquisition axis (0 ppm = BF1). It is self‑consistent (HDO at 4.700 ppm, the expected value at 306 K). If the sharp −0.13 ppm line is the DSS internal standard, every shift above would move +0.13 ppm (7.876 / 3.879 / 3.398 / 3.230) — I did *not* apply that, since it would put HDO at 4.83 ppm.

```json
{"peaks": [{"shift": 7.748, "range": [7.698, 7.798], "mult": "s", "J": [], "integral": 1.00},
           {"shift": 3.751, "range": [3.701, 3.801], "mult": "s", "J": [], "integral": 2.83},
           {"shift": 3.270, "range": [3.220, 3.320], "mult": "s", "J": [], "integral": 2.85},
           {"shift": 3.102, "range": [3.052, 3.152], "mult": "s", "J": [], "integral": 2.81}]}
```