## Processing

**Acquisition** (from `acqus`): Bruker 500 MHz (SFO1 = 500.2731 MHz), `zg30`, 64 scans, TD = 65536 (32768 complex), SW = 20.65 ppm (10330.6 Hz), CDCl₃, 296 K.

**Pipeline applied**
1. Read FID, removed the Bruker digital‑filter group delay (DECIM 16 / DSPFVS 12).
2. Exponential apodisation, LB = 0.3 Hz; zero‑fill to 128 K (→ 0.079 Hz/pt).
3. Complex FT + reverse.
4. **Phasing**: 2‑D grid + Nelder–Mead search minimising negative/positive area → PHC0 = **+46.9°**, PHC1 = **−246.9°**. Residual negative area = 0.12 % of positive area; isolated lines are symmetric with no dispersive wings (TMS FWHM 0.74 Hz, CHCl₃ 0.71 Hz).
5. **Baseline**: signal mask (>5σ, dilated) + piecewise median/linear node fit, subtracted. Blank‑region offset after correction ≈ 3 × 10⁻⁵ of the tallest peak.
6. **Referencing**: a sharp (0.74 Hz) singlet sits at 0.0007 ppm → calibrated to **TMS = 0.000 ppm** (residual CHCl₃ then falls at 7.291).

## Spectrum

Full plot (with region insets) written to **`spectrum.png`**. Quick inline view:

```
  1H spectrum (sqrt intensity, max = 0.911 ppm peak)
                                                                                                     |                  
                                                                                                     |                  
                                                                                                     |                  
                                                                                                     |                  
                                                                                                     |                  
                                                                                                     |                  
                                                                                                     |                  
                                                                                                     |                  
                                                                                                     |                  
                                                                                        |            |                  
                                                                                        |            |                  
           |                                                                            |           |||                 
           |                                                                            |      |    |||                 
           |                                                                            ||   | |    |||                 
           |                                                                            ||   | ||   |||                 
           |                                                                            ||  || ||   |||                 
           |                    |                                                       ||  || ||   |||                 
           |                    |                                                       ||  || ||   |||                 
           |                    |                             |                         ||| |||||   |||           |     
           ||                   |                             |         ||              ||| ||||||  |||           |     
           ||                  |||                            |         ||              ||| |||||| |||||          |     
         | || ||          ||||||||                        | |||     |   ||        |    ||||||||||||||||||      |||||    
  +             +             +             +             +             +             +             +             +     
  8             7             6             5             4             3             2             1             0  ppm
```

## Peak table

Integrals normalised to the 3.711 ppm doublet = 1.00 H.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) | note |
|---|---|---|---|---|---|
| 7.291 | 7.27–7.31 | s | – | 0.80 | residual CHCl₃ (solvent) |
| 5.818 | 5.76–5.93 | s (br, FWHM 2.7 Hz) | 70.8 (¹¹⁷/¹¹⁹Sn satellites, 2 × 8 %) | 0.98 → 1 H | olefinic H β to Sn |
| 3.711 | 3.68–3.75 | d (broad lines, 4.6 Hz) | 11.1 | 1.00 → 1 H | |
| 2.946 | 2.90–2.99 | ddd | 9.5, 7.8, 3.0 | 1.07 → 1 H | 8 lines, Σ J = 20.3 Hz |
| 1.836 | 1.82–1.87 | m | – | 0.95 | |
| 1.809 | 1.80–1.82 | s (FWHM 1.7 Hz) | – | 3.05 → 3 H | vinylic CH₃ |
| 1.748 | 1.695–1.80 | m | – | 2.52 | |
| 1.650 | 1.60–1.695 | m | – | 0.27 | |
| 1.414 | 1.155–1.60 | m | – | 22.5 | Bu₃Sn CH₂CH₂ (2 × 6 H per Sn) |
| 0.911 | 0.665–1.07 | m (t + m overlapped) | ≈7.3 (CH₃ t) | 28.9 | Bu₃Sn SnCH₂ + CH₃ (15 H per Sn) |
| 0.000 | −0.03–0.03 | s | – | 0.11 | TMS reference |

**Remarks**
- The ±35.4 Hz pair flanking 5.818 ppm (8 % each, and visibly broader than the parent line because the ¹¹⁷Sn/¹¹⁹Sn doublets are unresolved) are tin satellites → the compound is an **organostannane** (³J(Sn,H) = 70.8 Hz), and the 0.67–1.07 / 1.16–1.60 ppm envelopes are the **tributylstannyl** butyl groups (15 H : 12 H ratio found 28.9 : 22.5 = 15 : 11.7 ✓).
- The butyl envelopes correspond to ~1.9 Bu₃Sn units per 1 H of the "core" signals, i.e. roughly 0.9 equiv of a co‑eluting Bu₃Sn by‑product (Bu₃SnH/Bu₃SnOH type) is present.
- Minor impurities (each ≤ 0.17 H): 7.497 (0.014), 7.079 (0.007), 7.010 (0.007), 6.0–6.3 (0.16), 5.040 (0.002), 3.969 (0.035), 3.778 (0.081), 3.631 (0.015), 3.265 (0.010), 2.302 (0.007), 2.148 (0.018), 1.112 (0.034), 0.10 (0.093, grease), −0.056 (0.014).

```json
{"peaks": [{"shift": 7.291, "range": [7.27, 7.312], "mult": "s", "J": [], "integral": 0.8}, {"shift": 5.818, "range": [5.76, 5.93], "mult": "s", "J": [70.8], "integral": 0.98}, {"shift": 3.711, "range": [3.679, 3.749], "mult": "d", "J": [11.1], "integral": 1.0}, {"shift": 2.946, "range": [2.898, 2.988], "mult": "ddd", "J": [9.5, 7.8, 3.0], "integral": 1.07}, {"shift": 1.836, "range": [1.819, 1.868], "mult": "m", "J": [], "integral": 0.95}, {"shift": 1.809, "range": [1.799, 1.819], "mult": "s", "J": [], "integral": 3.05}, {"shift": 1.748, "range": [1.695, 1.799], "mult": "m", "J": [], "integral": 2.52}, {"shift": 1.65, "range": [1.6, 1.695], "mult": "m", "J": [], "integral": 0.27}, {"shift": 1.414, "range": [1.155, 1.6], "mult": "m", "J": [], "integral": 22.53}, {"shift": 0.911, "range": [0.665, 1.07], "mult": "m", "J": [], "integral": 28.87}, {"shift": 0.0, "range": [-0.03, 0.03], "mult": "s", "J": [], "integral": 0.11}]}
```