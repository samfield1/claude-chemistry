## Processing

**Raw data:** Bruker 1D `zg`, 400.13 MHz, D₂O, 306 K, TD = 32768 (16384 complex), SW = 4807.7 Hz (12.02 ppm), NS = 1, DSPFVS 12 / DECIM 32.

Pipeline:
1. **Digital-filter / group-delay removal** (freq-domain shift, `rm_dig_filter`).
2. **Apodization** 0.3 Hz exponential (narrow lines, high S/N — minimal broadening), **zero-fill** 16k → 64k, first point × 0.5.
3. **FT**, reverse.
4. **Phasing** — ph0/ph1 optimized (negative-lobe + entropy minimization over the signal regions): **ph0 = −17.9°, ph1 = −62.3°**. Residual negative lobes ≤ 1–2 % of peak height.
5. **Baseline** — weighted penalized-least-squares (2nd-difference, λ = 5×10⁹) fitted only through signal-free points. Signal-free regions afterwards: mean ≈ 0, σ ≈ 150 (vs. 2.3×10⁵ tallest peak ⇒ S/N ≈ 1500).
6. **Referencing** — sharp internal singlet set to **δ 0.000 (DSS/TSP)**; HDO then falls at 4.82 ppm and the four analyte signals land within 0.005 ppm of literature tyrosol values.

**Spectrum:** `spectrum.png` (full spectrum + the four multiplet insets with integral regions shaded). Text preview:

```
                                        |  HDO                                                                 
                                        |                                                                      
                                        |^                                                                     
              ^     ^                   ||                 ^                 ^                                 
              |^   ^|                   ||^^^^^           ^|^               ||^                        ^ DSS   
^^^^^^^^^^^^^^||^^^||^^^^^^^^^^^^^^^^^^^|||||||^^^^^^^^^^^|||^^^^^^^^^^^^^^^|||^^^^^^^^^^^^^^^^^^^^^^^^^|^^^^^^
8                7                 6                 5                4                 3                 1  0
```

The compound is **tyrosol, 2-(4-hydroxyphenyl)ethanol** — AA′BB′ aromatic pair + two mutually coupled CH₂ triplets, 2H each (total 8H), integrals self-consistent to ±1 %.

## Peak table

| δ (ppm) | Region (ppm) | Mult. | J (Hz) | Integral (H) | Assignment |
|---|---|---|---|---|---|
| 7.177 | 7.235 – 7.125 | d (AA′BB′) | 8.4 | 2.00 | H2/H6 (ortho to CH₂) |
| 6.861 | 6.915 – 6.805 | d (AA′BB′) | 8.5 | 2.01 | H3/H5 (ortho to OH) |
| 3.779 | 3.825 – 3.735 | t | 6.7 | 1.99 | CH₂–OH |
| 2.774 | 2.820 – 2.730 | t | 6.7 | 2.01 | Ar–CH₂ |

Line positions used: 7.1879/7.1668; 6.8713/6.8501 (plus the weak inner AA′BB′ lines at 7.1600, 6.8785, 6.8666, 6.8430 — second-order satellites of the *para*-pattern, not separate couplings); triplets 3.7955/3.7787/3.7619 and 2.7908/2.7740/2.7573 (1 : 2 : 1 heights, 6.72 Hz spacings).

Not sample signals: **HDO** δ 4.82 (br s, 4.55–5.05, ≈28 H equiv.) and **DSS** δ 0.000 (s, −0.06–0.06, 0.04 H equiv.) — solvent and chemical-shift reference.

```json
{"peaks": [{"shift": 7.177, "range": [7.125, 7.235], "mult": "d", "J": [8.4], "integral": 2.0}, {"shift": 6.861, "range": [6.805, 6.915], "mult": "d", "J": [8.5], "integral": 2.01}, {"shift": 3.779, "range": [3.735, 3.825], "mult": "t", "J": [6.7], "integral": 1.99}, {"shift": 2.774, "range": [2.73, 2.82], "mult": "t", "J": [6.7], "integral": 2.01}]}
```