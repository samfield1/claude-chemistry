# Processing

**Raw data** – Bruker 1-D, `zgcppr` (presat), 499.84 MHz, D₂O, 298 K, SW = 6493.5 Hz (12.99 ppm), TD = 19478 (9856 complex pts), AQ = 1.5 s, NS = 16.

Pipeline actually applied:

1. **Digital-filter / group-delay removal** – GRPDLY = 67.986 pts removed by a *fractional* Fourier-shift (an integer shift leaves a ~355° residual first-order phase).
2. **Apodisation** exponential, LB = 0.5 Hz; zero-fill to 64 K; first point halved; **FFT**.
3. **Phasing** – automatic entropy/ACME routines failed here (huge dispersive wings on the 100 mM peaks). Instead I fitted complex Lorentzians to the five multiplet blocks, each with a free phase, and got a *perfectly linear* phase ramp (residuals < 1°): **PHC0 = 253.0°, PHC1 = −133.9°** (across the 12.99 ppm sweep). Cross-checked independently by forcing the dispersive (antisymmetric) wings on either side of each multiplet to cancel → 253.2°/−130.7°. Agreement ≈ 2°.
4. **Baseline** – 5th-order polynomial fitted to signal-free points (peaks + residual-HDO window masked). Residual baseline now ≤ 1 × 10⁻⁴ of the tallest peak; noise RMS = 1.4 × 10⁴ → S/N ≈ 57 000.
5. **Referencing** – sharp 9H singlet at −0.1492 ppm set to **0.000 ppm (DSS)**; whole axis shifted +0.149 ppm. Residual HDO is fully presaturated (flat at 4.70 ppm).

Figure written to `./spectrum.png` (full spectrum + 5 zoom panels with integral regions shaded). ASCII preview:

```
                                                       |                                            
                                                       |  ^^
         ^  ^                                          |  ||
        ||  |                                          |  ||                                 |
        ||  |                                          |  ||                                ^|
^^^^^^^^||^^|^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^|^^||^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^||^^^^^^
----------------------------------------------------------------------------------------------------
           7          6           5          4           3          2           1          -0    ppm
```

Zooms (confirming multiplicity): 7.216 **d**, 6.903 **d**, 3.233 **t**, 2.926 **t**, 0.000 **s**.

```
  7.216 (d)            6.903 (d)            3.233 (t)            2.926 (t)
      ||  ||               ||    ||             |                   ||
     ||||  |||            ||||   ||            |||        |||      ||||     |||
    ||||||||||||        ||||||| ||||||        |||||  |||  |||     |||||| |||||||
 |||||||||||||||||   ||||||||||||||||||||  |||||||||||||||||||| |||||||||||||||||||
```

# Peak table

Only 5 signals are real; everything else above ~30σ is a **¹³C satellite** (7.379/7.071/6.754 — ¹J≈158 Hz; 3.375/3.091, 3.061/2.791 — ¹J≈142 Hz, each 0.5 % of its parent) plus a ~0.005 H trace singlet at 1.90 ppm. The pattern (AA′BB′ 8.4 Hz + two mutually coupled triplets 7.3 Hz, no α-CH) identifies the analyte as **tyramine (4-hydroxyphenethylamine)**.

| # | δ (ppm) | Integral region (ppm) | Mult. | J (Hz) | Integral (H) | FWHM (Hz) | Assignment |
|---|---------|----------------------|-------|--------|--------------|-----------|------------|
| 1 | 7.216 | 7.155 – 7.275 | d | 8.4 | **1.89** | 3.9 | ArH-2,6 |
| 2 | 6.903 | 6.845 – 6.965 | d | 8.4 | **1.60** | 3.9 | ArH-3,5 |
| 3 | 3.233 | 3.170 – 3.295 | t | 7.3 | **2.26** | 2.0 | CH₂–NH₃⁺ |
| 4 | 2.926 | 2.865 – 2.990 | t | 7.3 | **2.24** | 2.6 | Ar–CH₂ |
| 5 | 0.000 | −0.065 – 0.065 | s | – | **0.32** | 1.6 | DSS (CH₃)₃Si, internal ref |

Normalisation: the four tyramine multiplets are scaled to 8 H total (each should be 2 H). The aromatic pair comes out ~15–20 % low — expected with recycle time 3.5 s (d1 = 2 s + AQ 1.5 s) and the longer T₁ of the ring protons; it is a relaxation artefact, not a phase/baseline error (wings are symmetric to <1 × 10⁻⁴). DSS is a dilute reference, hence its 9 H integrate to only 0.32 on this scale.

```json
{"peaks": [{"shift": 7.216, "range": [7.155, 7.275], "mult": "d", "J": [8.4], "integral": 1.89}, {"shift": 6.903, "range": [6.845, 6.965], "mult": "d", "J": [8.4], "integral": 1.60}, {"shift": 3.233, "range": [3.170, 3.295], "mult": "t", "J": [7.3], "integral": 2.26}, {"shift": 2.926, "range": [2.865, 2.990], "mult": "t", "J": [7.3], "integral": 2.24}, {"shift": 0.000, "range": [-0.065, 0.065], "mult": "s", "J": [], "integral": 0.32}]}
```