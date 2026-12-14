## Processing (`./bmse001263/1H`, Bruker zgcppr, 499.84 MHz, CDCl₃, TD 32768 = 16 384 complex, SW 8012.8 Hz, NS 8, D1 2 s)

| step | what I did |
|---|---|
| digital filter | group delay (GRPDLY = 67.98) removed **exactly** in the frequency domain (no point truncation) |
| window / FT | EM, LB = 0.5 Hz → zero-fill 16 k → 64 k → complex FT |
| phase | ph0 = **+97.5°**, ph1 = **+155.1°**. Note: ACME/entropy autophase *failed* here (gave 133°/84°) and left dispersive wings that corrupted the integrals by 20–40 %. I instead took the **complex integral of each multiplet** (with flanking complex baseline removed); its argument is the local phase error – the 8 values are linear in frequency to < 8°, which is the correct phase, and the real-part integrals then equal \|A\| (phase-independent) to ~2 % |
| baseline | 5th-order polynomial fit to 8 signal-free windows only (8.4–11.5, 7.45–8.05, 6.15–6.6, 5.22–5.45, 4.15–4.9, 2.1–3.1, 0.3–1.4, −1.6…−0.35 ppm) – avoids eating peak feet |
| referencing | TMS → 0.000 ppm (−0.0437 ppm shift); check: CHCl₃ lands at **7.261** ✓ |
| quality | S/N ≈ 1.3 × 10⁵, FWHM ≈ 1.8 Hz, but the shim is imperfect: every line carries a ~+2.4 Hz shoulder (the huge OCH₃ even shows a split top). For J's I therefore deconvoluted each multiplet with the **empirical lineshape taken from CHCl₃** as kernel (fit rms 1–11 %) rather than reading line maxima |

```
                                                      █                                                     
                                                      █    <- OCH3 x2 (6H)
                                                      █                                                     
                                                      █                                                     
                                                      █                                                     
                                                      █                                                     
                                                      █                                                     
                                                      █     █                                               
                  ██                                  █     █                                               
                  ██                                  █     ██                                              
                  ██                   █              █     ██                                       █      
            █     ██        █          █              █     ██                    █                  █      
            █     ██        ██         █             ██     ██                    █                  █      
            █    ███        ██         █            ███     ██                    █   █ ██          ███     
  █         █ ██████ █   █ ███    █  ████          ██████  ████                   █   █ ██          ███     
------------------------------------------------------------------------------------------------------------
          CHCl3  ArH       CH=       =CH2           OCH3  ArCH2                  H2O                TMS     
   8           7            6           5           4            3           2           1           0   ppm
```
(sqrt intensity scale; full-resolution plots written to `spectrum_final.png` – top: full spectrum, middle: ×5 zoom 7.05→3.2 ppm, bottom: five multiplet insets)

The spectrum is **4-allyl-1,2-dimethoxybenzene (methyl eugenol)**: two OCH₃ singlets only 5.1 Hz apart (6 H, ratio OCH₃/ArCH₂ = 3.2 ⇒ 6 H : 2 H, not 3 H : 2 H), a 1,2,4-trisubstituted ring (d 8.1 / dd 8.1,1.8 / d 1.8), an allyl group, and **no OH**. The little symmetric satellite pairs at 4.014/3.726, 3.471/3.217 and 6.970/6.869 ppm are ¹³C satellites (¹J_CH = 144, 128, 155 Hz).

## Peak table

Integrals normalised to the ArCH₂ doublet = 2.000 H. Overlapping pairs (6.73/6.71 and the two OCH₃) were apportioned from the deconvolution; ranges are split at the intervening minimum.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral | nominal H | assignment |
|---|---|---|---|---|---|---|
| 7.261 | 7.225–7.295 | s | – | 0.15 | – | CHCl₃ (solvent) |
| 6.808 | 6.776–6.845 | d | 8.1 | 0.97 | 1 | H-5 (ArH ortho) |
| 6.732 | 6.722–6.776 | dd | 8.1, 1.8 | 0.87 | 1 | H-6 |
| 6.714 | 6.690–6.722 | d | 1.8 | 0.86 | 1 | H-2 |
| 5.961 | 5.885–6.030 | ddt | 17.0, 10.0, 6.6 | 0.71 | 1 | –CH= |
| 5.073 | 5.015–5.135 | m | 17.0, 10.0 (2 overlapping dq: 17.0/2.4/1.4 at 5.083 and 10.0/2.4/1.4 at 5.063) | 1.54 | 2 | =CH₂ |
| 3.873 | 3.868–3.925 | s | – | 3.15 | 3 | OCH₃ |
| 3.862 | 3.820–3.868 | s | – | 3.25 | 3 | OCH₃ |
| 3.339 | 3.300–3.382 | d | 6.6 | 2.00 | 2 | Ar–CH₂– |
| 1.581 | 1.545–1.620 | s (br) | – | 0.17 | – | H₂O |
| 0.000 | −0.050–0.050 | s | – | 0.28 | – | TMS (reference) |

**Caveat on the integrals:** they are reproducible to ~2 % (real part vs. phase-independent \|A\|), but the *absolute* H-ratios are distorted by **incomplete relaxation** – the recycle time is only D1 2 s + AQ 2.04 s. Relative to OCH₃/ArCH₂ (short T₁), the aromatic (0.86–0.97 per H), vinyl CH (0.71) and =CH₂ (0.77 per H) read 5–30 % low; they are *not* a processing artefact (same deficit appears in the phase-independent magnitudes). Minor impurities (~1–2 % each) at 8.098, 7.114/7.097, 6.95 and 3.905/3.891 ppm are excluded.

```json
{"peaks": [{"shift": 7.261, "range": [7.225, 7.295], "mult": "s", "J": [], "integral": 0.15},
 {"shift": 6.808, "range": [6.776, 6.845], "mult": "d", "J": [8.1], "integral": 0.97},
 {"shift": 6.732, "range": [6.722, 6.776], "mult": "dd", "J": [8.1, 1.8], "integral": 0.87},
 {"shift": 6.714, "range": [6.690, 6.722], "mult": "d", "J": [1.8], "integral": 0.86},
 {"shift": 5.961, "range": [5.885, 6.030], "mult": "ddt", "J": [17.0, 10.0, 6.6], "integral": 0.71},
 {"shift": 5.073, "range": [5.015, 5.135], "mult": "m", "J": [17.0, 10.0], "integral": 1.54},
 {"shift": 3.873, "range": [3.868, 3.925], "mult": "s", "J": [], "integral": 3.15},
 {"shift": 3.862, "range": [3.820, 3.868], "mult": "s", "J": [], "integral": 3.25},
 {"shift": 3.339, "range": [3.300, 3.382], "mult": "d", "J": [6.6], "integral": 2.00},
 {"shift": 1.581, "range": [1.545, 1.620], "mult": "s", "J": [], "integral": 0.17},
 {"shift": 0.000, "range": [-0.050, 0.050], "mult": "s", "J": [], "integral": 0.28}]}
```