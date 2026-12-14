# Processing

**Acquisition** (from `acqus`): 400.13 MHz, `zg`, 1 scan, TD 32768 (16384 complex), SW 4807.7 Hz (12.02 ppm), D₂O, 306 K, no water suppression. `O1 = 1880.611 Hz` → the carrier sits on the water line, which fixes the reference (HDO = 4.700 ppm at 33 °C ✓).

**Steps**
1. **Group delay** (DECIM 32 / DSPFVS 12 → grpdly = 72.125) removed *fractionally* in the frequency domain (circular shift via FFT), not by integer point truncation — this is what makes a flat baseline achievable. Wrapped tail points zeroed (FID fully decayed, AQ 3.4 s vs T₂* ≈ 0.2 s).
2. 0.3 Hz exponential apodization, zero-fill to 64 k → 0.073 Hz/pt.
3. **FT**, then phase. Entropy/autops gave a poor answer with the dominant water line, so I phased on the phase of the complex spectrum at the three strongest isolated maxima and fitted it linearly: **PH0 = −38.2°, PH1 = −94.3°**. Check: the residual lineshape asymmetry (L/R = 0.90 and 0.87) has the *same* sign on both sides of the carrier → it is a shim tail, not a PH1 error.
4. **Baseline**: asymmetrically-reweighted penalized least squares (airPLS, λ=10⁸). Noise dropped 915 → 140 (6.5×).

Figures written: **`spectrum.png`** (full view + ×36 vertical zoom + four multiplet zooms with shaded integral regions) and **`water_region.png`** (4.4–5.0 ppm).

```
       2.31
         |                                           everything else is <0.5% 
  7.50   |                                           of this trace
    |    |      4.67 4.59   (HDO 4.70, off-scale)
────┴────┴───────┴────┴──────────────────────────────────────────────
  9   8   7   6   5   4   3   2   1   0  ppm
```

# Peak picking / assignment

Only **four** genuine resonances exist (≥8σ, after water-wing modelling). The remaining weak lines are fully accounted for:

| line | Δ to parent | rel. int. | identity |
|---|---|---|---|
| 7.7298 / 7.2643 | ±93.1 Hz | 0.4 / 0.5 % | ¹³C satellites of the 7.50 singlet, ¹J(C,H) = 186.3 Hz (aromatic C–H) |
| 2.4735 / 2.1501 | ±64.7 Hz | 0.5 / 0.5 % | ¹³C satellites of the CH₃, ¹J(C,H) = 129.4 Hz |
| −0.137 | – | 0.05 H | trace impurity (sharp, 1.2 Hz) |

The pattern **1 H (s, 7.50) : 2 H (s, 4.67) : 2 H (s, 4.59) : 3 H (s, 2.31)**, 8 observable protons with OH/exchangeables lost to D₂O, is **pyridoxine (vitamin B₆)**: H-6, 4′-CH₂OH, 5′-CH₂OH, 2-CH₃.

# Table

Integrals normalized to the 7.50 singlet = 1.00 H. FWHM 1.6–2.1 Hz (incl. 0.3 Hz LB); no splittings are resolved — the long-range CH₃↔H-6 coupling (<0.5 Hz) is inside the linewidth, so all four signals are singlets and **no J values can be extracted**.

| δ (ppm) | region (ppm) | mult. | J (Hz) | integral (H) | assignment |
|---|---|---|---|---|---|
| 7.4998 | 7.545 – 7.455 | s | – | 1.00 (ref) | H-6 |
| 4.6740 | 4.690 – 4.655 | s | – | 1.8 (≈2) | 4′-CH₂OH |
| 4.5916 | 4.610 – 4.574 | s | – | 2.1 (≈2) | 5′-CH₂OH |
| 2.3135 | 2.359 – 2.268 | s | – | 3.04 (≈3) | 2-CH₃ |
| *4.7007* | – | *s (br)* | – | *solvent* | residual HDO (not integrated) |
| *−0.1374* | −0.085 – −0.19 | *s* | – | *0.05* | impurity |

**Caveats worth stating:** the 7.50/2.31 ratio integrates to 1.00 : 3.04 directly, i.e. ±1–2 %. The two CH₂ singlets lie only 11 Hz and 44 Hz below an unsuppressed 5.4×10⁶-amplitude HDO line, so their integrals depend on how the water wing is modelled (local linear baseline, polynomial + multi-Lorentzian water deconvolution, and direct summation gave 1.3–2.1 and 2.0–2.3 H). Their **sum is 3.9 ± 0.3 H** and each is 2 H; I would not quote them better than ±15 %. A water-suppressed (or presaturated) acquisition with more than 1 scan would fix this.

```json
{"peaks": [{"shift": 7.4998, "range": [7.455, 7.545], "mult": "s", "J": [], "integral": 1.0}, {"shift": 4.674, "range": [4.655, 4.69], "mult": "s", "J": [], "integral": 1.8}, {"shift": 4.5916, "range": [4.574, 4.61], "mult": "s", "J": [], "integral": 2.1}, {"shift": 2.3135, "range": [2.268, 2.359], "mult": "s", "J": [], "integral": 3.04}]}
```