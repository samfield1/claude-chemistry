## Processing

**Acquisition (from `acqus`)** — Bruker, 499.84 MHz, CDCl₃, `zgcppr`, NS = 8, TD = 32768 (16 384 complex), SW = 8012.8 Hz (16.03 ppm), GRPDLY = 67.98.

| step | what I did |
|---|---|
| apodisation | exponential, LB = 0.3 Hz (lines are only ~1.2 Hz wide, so almost no broadening) |
| zero-fill | 16 384 → 65 536 complex (0.122 Hz/pt) |
| FT | complex FT + reverse |
| phase | the digital-filter group delay shows up as a huge 1st-order phase. I fitted complex Lorentzians to 4 isolated singlets (TMS, CHCl₃, δ 6.835, δ 1.879) and solved for the linear phase ramp: **PHC0 = +62.6°, PHC1 = −24 360°** (= −67.7 cycles ≈ GRPDLY). Diagnostic: the 1/Δδ dispersive tails that flank every strong line before correction vanish completely afterwards. |
| baseline | airPLS (λ = 1 × 10⁷) on the real spectrum. Flat to <1σ in all signal-free regions (checked 12→9, 6.2→2.2, 0.5→−1, −1.5→−2.8 ppm); result is insensitive to λ over 3×10⁵–3×10⁷. σ(noise) = 3.5 × 10³. |
| referencing | internal **TMS = 0.000 ppm**; CHCl₃ then lands at 7.266 ppm ✓ |

**Spectrum → `spectrum.png`** (full 9 → −0.5 ppm trace, plus two expansions of the aromatic region with the integral regions shaded and labelled).

The pattern is textbook **flavone (2-phenyl-4H-chromen-4-one)**: 7 multiplets, 10 H, including the diagnostic H-3 vinyl singlet at 6.835 and the AA'BB'C 2H+3H phenyl pair.

## Peak table

Integrals normalised so that the seven analyte multiplets sum to 10 H. *J* from 4-/8-line Lorentzian multiplet fits (rms residual 2–5 %).

| δ (ppm) | region (ppm) | mult. | J (Hz) | integral (H) | assign. |
|---|---|---|---|---|---|
| 8.237 | 8.28–8.19 | dd | 7.9, 1.7 | 0.83 | H-5 |
| 7.930 | 7.98–7.86 | m (2nd-order, ≈dd 7.2, 2.2) | – | 2.08 | H-2′,6′ |
| 7.704 | 7.76–7.64 | ddd | 8.4, 7.1, 1.7 | 1.04 | H-7 |
| 7.574 | 7.620–7.556 | dd | 8.5, 1.0 | 0.99 | H-8 |
| 7.533 | 7.556–7.468 | m | – | 2.97 | H-3′,4′,5′ |
| 7.424 | 7.468–7.380 | ddd | 7.9, 7.1, 1.0 | 1.16 | H-6 |
| 6.835 | 6.870–6.800 | s | – | 0.92 | H-3 |

Non-analyte lines (same scale): CHCl₃ 7.266 s (0.21), TMS 0.000 s (0.20), impurities 8.10 (0.05), 6.96 (0.08), 1.879 s (0.15), 1.26 (0.01), 0.85 (0.02).

Notes: the ±10–15 % scatter from the ideal 1:2:1:1:3:1:1 (H-5 low, H-6 high) is reproducible and baseline-independent — expected with D1 = 2 s on this `zgcppr` experiment (T₁ differences), not a processing artefact. H-8's "doublet" lines are 2.6 Hz wide vs 1.3 Hz for a true singlet, which is where the resolved 1.0 Hz meta coupling comes from; H-6's central line likewise hides the 1.0 Hz splitting.

```json
{"peaks": [
  {"shift": 8.237, "range": [8.19, 8.28], "mult": "dd", "J": [7.9, 1.7], "integral": 0.83},
  {"shift": 7.930, "range": [7.86, 7.98], "mult": "m", "J": [], "integral": 2.08},
  {"shift": 7.704, "range": [7.64, 7.76], "mult": "ddd", "J": [8.4, 7.1, 1.7], "integral": 1.04},
  {"shift": 7.574, "range": [7.556, 7.620], "mult": "dd", "J": [8.5, 1.0], "integral": 0.99},
  {"shift": 7.533, "range": [7.468, 7.556], "mult": "m", "J": [], "integral": 2.97},
  {"shift": 7.424, "range": [7.380, 7.468], "mult": "ddd", "J": [7.9, 7.1, 1.0], "integral": 1.16},
  {"shift": 6.835, "range": [6.800, 6.870], "mult": "s", "J": [], "integral": 0.92}
]}
```