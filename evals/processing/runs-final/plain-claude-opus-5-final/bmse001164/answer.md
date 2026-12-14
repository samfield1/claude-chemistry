## Processing

| step | what I did |
|---|---|
| read | Bruker `fid`, TD = 32768 → 16384 complex pts, SW = 8012.8 Hz (16.03 ppm), SFO1 = 499.8424 MHz, NS = 8, DMSO‑d6, `zgcppr`, 298 K, AQ = 2.045 s |
| digital filter | GRPDLY = 67.984 pts removed as an **exact (fractional) shift** in the frequency domain, not integer truncation — this removes the huge residual linear phase that `remove_digital_filter` leaves behind |
| window / FT | exponential, LB = 0.5 Hz; zero‑fill to 64 k (0.122 Hz/pt); first point × 0.5; complex FT |
| phase | p0/p1 obtained by fitting the complex integral of three isolated singlets (9.62, 0.65, TMS). Correction is linear in ppm: φ = 143.1° + 10.68°·ppm (≈ p0 –194°, p1 +171° over the sweep). Check: all lines come out symmetric Lorentzians, FWHM 1.3–2.9 Hz |
| baseline | signal mask at 10σ, median nodes every 256 pts, interpolated + smoothed, subtracted. Blank‑region σ = 1.9 × 10⁴ (flat to <0.1 % of tallest peak) |
| referencing | TMS line → 0.000 ppm. Sanity check: H₂O falls at 3.371 and the DMSO‑d5 quintet at **2.507 (q, J = 1.9 Hz)** — both exactly where they should be, so the scale is right |
| normalisation | 1 H = mean integral of the three 1 H aromatic multiplets |

Plots written to **`spectrum.png`** (full + 8 zoom panels, with H counts) and **`integrals.png`** (integral curves overlaid). Text preview:

```
  sqrt-scaled 1H spectrum (DMSO-d6, 500 MHz)
                                                                          |                                       
                                                                          |                            |          
                                                                          |                            |          
                                                                          |                            |          
                                                                          |                            |          
                                                                          |                            |          
                                                                          |                            |          
                                                                          |                            |          
      |                                                                   |                            |          
      |                                                                   |                            |          
      |                        |                                          |                            |          
      |                        |                                          |                            |          
      |                        |                                          |        | |                 |          
      |                        |  |                                       |        |||         |       |      |   
      |                        |  |                                 |     |        ||||   ||   |       |      |   
      |                        |  |                                 ||    |        ||||   |||| ||      |      |   
      |                        |  |                        |        ||   ||        ||||   |||| ||      |      |   
      |                        |  |                        |        ||   ||        ||||   ||||||||     |      |   
      |                        |  |                        |        ||   |||       ||||   ||||||||     |      |   
   | ||                    ||||||||                        |     |  ||   ||||    ||||||   ||||||||    ||||   || | 
  ----------------------------------------------------------------------------------------------------------------
  10        9          8          7          6          5          4          3         2          1          0  ppm
       OH/NH          3×ArH                            H2O ─┘  OH?  ─┘  m  m   m(CH2's)      CH3(s) ─┘  └─ TMS
                                                                 (DMSO 2.507)
```

## Peak table

Multiplicities/J from the deconvolved line lists (9 regions were fitted with Lorentzians; line spacings quoted ±0.1 Hz).

| # | δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|---|
| 1 | 9.616 | 9.560–9.670 | s | – | 0.99 → 1 (sharp, 2.0 Hz; exchangeable OH/NH) |
| 2 | 7.297 | 7.278–7.335 | d | 8.5 | 1.09 → 1 |
| 3 | 7.266 | 7.250–7.278 | d | 2.8 | 0.90 → 1 |
| 4 | 6.996 | 6.975–7.021 | dd | 8.5, 2.8 | 1.01 → 1 |
| 5 | 4.691 | 4.665–4.712 | d | 5.1 | 0.15 (partially exchanged OH) |
| 6 | 3.841 | 3.775–3.878 | m (9 lines, 21 Hz wide) | – | 1.15 → 1 |
| 7 | 3.302 | 3.270–3.332 | t (1:2:1) | 5.25 | 1.16 → 1 |
| 8 | 2.449 | 2.398–2.495 | m | – | 1.98 → 2 |
| 9 | 2.274 | 2.198–2.336 | m | – | 2.18 → 2 |
| 10 | ~1.2–1.9 | 1.200–1.880 | m (overlapped CH₂ envelope) | – | 7.65 → 8 |
| 11 | 0.653 | 0.600–0.715 | s | – | 3.23 → 3 |

**Total ≈ 21 H.** Not listed (solvent/reference): H₂O 3.371 (br s, ≈2.6 rel. units), DMSO‑d5 2.507 (quint, J = 1.9, ≈0.85 units), TMS 0.000. Trace impurities <0.03 H each at 9.84, 7.60, 6.84, 6.36, 4.75, 4.14, 3.99, 3.70, 3.17.

Structural read‑out from the data (not an ID): peaks 2–4 are a textbook **1,2,4‑trisubstituted benzene** (J_ortho 8.5, J_meta 2.8); the 3 H singlet at 0.653 is a strongly shielded quaternary/angular CH₃; with the 8 H CH₂ envelope at 1.2–1.9 and the two 2 H multiplets this looks like a fused polycyclic (steroid/tetralin‑type) aryl compound carrying one exchangeable proton at 9.62.

Caveats: region 8 butts directly against the DMSO quintet — I cut it at the 2.495 minimum and the deconvolution confirms DMSO contributes 0.85 units centred at 2.5075, leaving 1.98 H of analyte. Region 10 is a dense unresolved envelope, so "m" is all that's extractable. Any analyte protons hiding under H₂O (3.33–3.43) cannot be quantified.

```json
{"peaks": [
  {"shift": 9.616, "range": [9.560, 9.670], "mult": "s",  "J": [],          "integral": 1.0},
  {"shift": 7.297, "range": [7.278, 7.335], "mult": "d",  "J": [8.5],       "integral": 1.0},
  {"shift": 7.266, "range": [7.250, 7.278], "mult": "d",  "J": [2.8],       "integral": 1.0},
  {"shift": 6.996, "range": [6.975, 7.021], "mult": "dd", "J": [8.5, 2.8],  "integral": 1.0},
  {"shift": 4.691, "range": [4.665, 4.712], "mult": "d",  "J": [5.1],       "integral": 0.15},
  {"shift": 3.841, "range": [3.775, 3.878], "mult": "m",  "J": [],          "integral": 1.0},
  {"shift": 3.302, "range": [3.270, 3.332], "mult": "t",  "J": [5.25],      "integral": 1.0},
  {"shift": 2.449, "range": [2.398, 2.495], "mult": "m",  "J": [],          "integral": 2.0},
  {"shift": 2.274, "range": [2.198, 2.336], "mult": "m",  "J": [],          "integral": 2.0},
  {"shift": 1.540, "range": [1.200, 1.880], "mult": "m",  "J": [],          "integral": 8.0},
  {"shift": 0.653, "range": [0.600, 0.715], "mult": "s",  "J": [],          "integral": 3.0}
]}
```