## Processing (what I did)

**Raw data** — Bruker 1D `zg`, TD = 32768 (16384 complex), SW = 4807.7 Hz, SFO1 = 400.131881 MHz, D₂O, 306 K, **NS = 1**, DSPFVS 12 / DECIM 32.

1. **Digital filter**: removed the DSP group delay (74 points) before FT — otherwise the first‑order phase is unmanageable.
2. **Apodisation / FT**: EM, LB = 0.5 Hz (lines are 1.3–2.7 Hz wide), zero‑fill to 128 k → **0.037 Hz/pt**, FT, reverse.
3. **Phasing**: instead of trusting an auto‑phase cost function (ACME gave a ~10–20° error here), I measured the *absolute* phase at three isolated resonances by complex‑lineshape least squares (after calibrating the pipeline's dispersion sign with a synthetic FID): φ = +48.7°, +51.3°, +71.5° at 1292, 743, −1930 Hz. These are linear in frequency to < 0.8°, giving **p0 = −40.1°, p1 = −34.7°**. Residual phase at all three peaks ≈ 0.
4. **Baseline**: iterative peak‑masked piecewise‑median spline (HDO wings excluded from the baseline model); residual noise σ = 111, no DC/roll left (integrals of blank regions ≈ 0).
5. **Referencing**: O1 = 1880.611 Hz = 4.700 ppm and the HDO line sits 0.6 Hz from the carrier → axis = **HDO ≡ 4.70 ppm**. (Caveat: a trace Si(CH₃)₃‑type singlet lands at −0.122 ppm; if you prefer DSS ≡ 0.00, add +0.122 ppm to everything — but that would put HDO at 4.82, impossible at 306 K, so I kept the HDO reference.)

**Spectrum** → saved as `spectrum_bmse000223.png` (full spectrum + zooms on both multiplets, HDO and the −0.12 singlet). Text rendering:

```
FULL  10.2 -> -0.9 ppm  (HDO clipped)                      7.93 dd           6.556 dd
                                                 ^              ^                 ^
                                                 |             ^|                ^|^
                                ^                |          ^^ ||  ^^          ^||||^
                    ^           |^               |^        ^|||||^^||^^      ^^|||||||^^
^^^^^^^^^^^^^^^^^^^^|^^^^^^^^^^^||^^^^^^^^^^^^^^^||^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^|^^^^^
   10        8      7.93  6.56  4.70(HDO)                                                 -0.12
```

**Multiplet analysis** (4‑Lorentzian fits, shared width):
- δ 7.929: four equal‑intensity lines (1298.56/1294.46/1289.54/1285.36 Hz) → **dd, J = 9.06, 4.14 Hz**; lines 2.7 Hz wide (vs 2.0 Hz for the other multiplet) ⇒ a further unresolved coupling < 1 Hz.
- δ 6.556: **dd, J = 8.97, 1.48 Hz** (the 1.5 Hz splitting is partly resolved; a 2‑line "d" fit is clearly worse: rms 0.044 vs 0.030).
- I explicitly tested an AA′BB′ (p‑disubstituted‑benzene) 4‑spin simulation: **ruled out** — an AA′XX′ half must show the dominant N/2 = ±4.6 Hz doublet, which is absent. The shared 9.0 Hz means these two protons are mutually (ortho/vicinally) coupled, 1:1; the small 4.1 and 1.5 Hz couplings are to a partner that is not observable (exchanged X–H, or hidden under HDO).

## Peak table

| δ (ppm) | integrated range (ppm) | mult. | J (Hz) | integral (rel. 1H) | S/N | note |
|---|---|---|---|---|---|---|
| 7.929 | 7.884 – 7.974 | dd | 9.1, 4.1 | 1.00 (1H) | 1180 | +unresolved <1 Hz |
| 6.556 | 6.511 – 6.601 | dd | 9.0, 1.5 | 1.00 (1H) | 1700 | |
| 4.701 | 4.55 – 4.85 | s (br) | – | 7.79 | 48000 | HDO (solvent) |
| −0.122 | −0.175 – −0.072 | s | – | 0.017 | 70 | trace Si(CH₃)₃ reference |

Integral ratio of the two analyte signals is **1.000 : 1.003** (stable to ±1 % over integration windows of ±0.03–0.07 ppm) — a clean 1 H : 1 H.

Trace impurities (0.2–0.7 % of 1 H each, too weak for multiplicity/J): 8.14, 7.73, 6.76, 6.35, 2.79, 1.06 ppm — not included in the JSON below.

```json
{"peaks": [{"shift": 7.929, "range": [7.884, 7.974], "mult": "dd", "J": [9.1, 4.1], "integral": 1.0}, {"shift": 6.556, "range": [6.511, 6.601], "mult": "dd", "J": [9.0, 1.5], "integral": 1.0}, {"shift": 4.701, "range": [4.55, 4.85], "mult": "s", "J": [], "integral": 7.79}, {"shift": -0.122, "range": [-0.175, -0.072], "mult": "s", "J": [], "integral": 0.02}]}
```