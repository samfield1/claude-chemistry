## Processing

| step | what I did |
|---|---|
| read | `TD=19478` → 9739 complex pts, `SW=6493.5 Hz` (12.99 ppm), `SFO1=499.8423 MHz`, CDCl₃, `zgcppr` (presat @ 4.70 ppm), NS=16, d1=2 s |
| digital filter | removed Bruker group delay (`GRPDLY=67.99`) |
| window | 0.3 Hz exponential (FID is still ~5 % non-decayed at AQ = 1.5 s → suppresses truncation wiggles) |
| FT | zero-fill to 64 k, first-point ×0.5, complex FT |
| phase | PH0 = **−105.0°**, PH1 = **−240.8°**. Obtained by fitting the phase of the *baseline-corrected complex integral* of each multiplet vs. frequency — the 7 points are linear to <6° (a pure negativity/entropy search alone was ambiguous because of the residual fractional group delay) |
| baseline | asymmetric least-squares (λ=1e5, 8× decimated grid); residual offset in blank regions ≈ 2× noise |
| referencing | TMS → 0.000 ppm (residual CHCl₃ then lands at 7.268 — correct) |
| quality | FWHM 1.1–1.3 Hz, S/N ≈ 2×10⁵ on the CH₃ line |

Figure written to **`spectrum.png`** (full spectrum with shaded integral regions + 4 zoom panels). Inline preview:

```
                                                                                      |
                                                                                      |
                                                                                      |
                                                                                      |
                                                                                     ||
                                                 |                                   ||
                                                 |                                   ||
                                                 |                                   ||
                                                 |                                   ||
         | |                                     ||                                  ||
         | |                                     ||                                  ||
         | |                                     ||                               |  ||               |
         | |  |                                  ||                               |  ||               |
         | |  |                                  ||                               |  ||               |
         | |  |                                  ||                               | ||||              |
         | |  |                                  ||                               |||||||             |
         | |  |                               ||||||                            |||||||||||           ||
   |||||||||||||||                    |   ||||||||||||                        ||||||||||||||||   |||||||||||
------+-----------+-----------+-----------+-----------+-----------+------------+-----------+-----------+------
      8           7           6           5           4           3            2           1           0   ppm
```

## Peak table

Integrals = numeric sum over the stated range on the baseline-corrected spectrum, normalised to the CH₃ triplet = 6.00 H.

| δ (ppm) | range (ppm) | mult. | J (Hz) | integral | assignment |
|---|---|---|---|---|---|
| 7.728 | 7.700–7.760 | m (AA′ of AA′BB′; apparent dd) | 5.7, 3.3 | 1.53 | ArH‑3,6 (2 H) |
| 7.535 | 7.500–7.570 | m (BB′ of AA′BB′; apparent dd) | 5.7, 3.3 | 1.70 | ArH‑4,5 (2 H) |
| 7.268 | 7.248–7.288 | s | – | 0.15 | residual CHCl₃ |
| 4.372 | 4.330–4.415 | q | 7.15 | 3.28 | 2 × OCH₂ (4 H) |
| 1.647 | 1.625–1.672 | s (br) | – | 0.43 | H₂O |
| 1.373 | 1.335–1.412 | t | 7.13 | 6.00 | 2 × CH₃ (6 H) |
| 0.000 | −0.025–0.025 | s | – | 0.26 | TMS |

**Identity:** the pattern (t 7.1 / q 7.1 ethyl ester + ortho‑disubstituted AA′BB′, 2:2:4:6) is **diethyl phthalate**. I verified it by exact 4‑spin simulation: with δ 7.728/7.535 and J(ortho)=7.7/7.5, J(meta)=1.3, J(para)=0.5 Hz the simulation reproduces all 12 observed lines (incl. the weak outer second‑order lines at 7.711/7.744 and 7.518/7.552) to ±0.3 Hz. The "5.7, 3.3 Hz" values are the apparent spacings of the four strong lines, not true couplings.

**Caveats on the integrals:** the ethyl/aromatic ratio is not stoichiometric — Lorentzian deconvolution gives ArH:ArH:OCH₂ = 1.9 : 2.1 : 4.0 (exactly 2:2:4), while CH₃ comes out ~15–20 % high relative to all of them. Cause: short recycle (2 s + 1.5 s AQ) with a fast‑relaxing CH₃, plus presaturation spill‑over onto the OCH₂ only 165 Hz from the 4.70 ppm presat frequency. Don't use this spectrum for quantitation without a longer d1.

Minor lines at 1.244/1.498, 4.222/4.517, 7.37/7.89 and 7.06/7.48 are the ¹³C satellites (¹J_CH = 127, 148, ~160, 209 Hz) of CH₃, OCH₂, ArH and CHCl₃ respectively — no genuine impurity above 0.3 %.

```json
{"peaks": [
  {"shift": 7.728, "range": [7.700, 7.760], "mult": "m", "J": [5.7, 3.3], "integral": 1.53},
  {"shift": 7.535, "range": [7.500, 7.570], "mult": "m", "J": [5.7, 3.3], "integral": 1.70},
  {"shift": 7.268, "range": [7.248, 7.288], "mult": "s", "J": [], "integral": 0.15},
  {"shift": 4.372, "range": [4.330, 4.415], "mult": "q", "J": [7.15], "integral": 3.28},
  {"shift": 1.647, "range": [1.625, 1.672], "mult": "s", "J": [], "integral": 0.43},
  {"shift": 1.373, "range": [1.335, 1.412], "mult": "t", "J": [7.13], "integral": 6.00},
  {"shift": 0.000, "range": [-0.025, 0.025], "mult": "s", "J": [], "integral": 0.26}
]}
```