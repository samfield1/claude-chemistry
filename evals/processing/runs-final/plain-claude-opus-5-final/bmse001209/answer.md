## Processing

| step | what I did |
|---|---|
| read | `nmrglue` Bruker read → 16 384 complex points, SW = 8012.8 Hz, SFO1 = 499.8424 MHz, DMSO‑*d*₆, `zgcppr` (presat at 4.750 ppm) |
| group delay | GRPDLY = 67.98 removed **exactly** as a frequency‑domain ramp `exp(2πi·g·k/N)` after the FT (a truncated time shift left a huge residual ramp) |
| window / ZF | exponential LB = 0.3 Hz, zero‑fill 16 k → 64 k |
| FT | complex FT; axis sense fixed empirically (DMSO‑*d*₅ quintet 1.9 Hz lands at 2.509, HDO at 3.41 — the mirrored option was nonsense) |
| phase | auto‑routines failed (the 8.7·10⁸ methyl tail dominates every peak‑top phase). Instead I integrated 9 isolated multiplets, took arg(∫) of each, and fitted it linearly vs δ → φ(δ) = –(134.05° + 11.685°·δ/ppm), i.e. **p0 ≈ –134°, p1 ≈ –187° over the 16.03 ppm SW**. All multiplet phases then came out within ±4° of 0. |
| baseline | residual DC/roll (≈ –3.3·10⁶) removed with an iterative asymmetric Whittaker smoother (λ = 1e8, peaks masked). Peak‑free medians now ≈ 10²–10³ vs noise 6.7·10³ |
| reference | sharp singlet at 0.000 ppm (TMS) set to 0 → DMSO‑*d*₅ 2.509, consistent |

Plot written to **`spectrum.png`** (full spectrum + ×40 trace + 7 multiplet insets). Text preview:

```
   intensity (sqrt scale)
                                                                     ^                
                                                                     |                
                              ^                                      |                
       ^                      |                                      |                
       ||                    ||^      ^                              |                
       ||                    |||      |                ^             |                
       ||                    |||      |                |^^  |^       |                
     ^^||   ^                |||      |                |||  ||  ^    |           ^^   
     ||||   ||               |||      |          ||     |||  ||  |^   ^|^          ||   
  ^^^|||||^||||^^^^^^^^^^^^^||||||^^^||^^^^^^^^^^||^^^^^^||||||||^||^^^|||||^^^^^^^|||^^
  ----------------------------------------------------------------------------------
       9         8         7          6         5        4         3        2       1       0  ppm
```

## Peak table

Integrals normalised so the three aromatic protons = 3.00 H (equivalently the 1.23 ppm block = 6.07 H). Line widths 1.3–2.2 Hz for the sharp signals; J's from Lorentzian multiplet fits (the CH₂ was fitted as a full **ABX** simulation, not first‑order).

| δ (ppm) | region (ppm) | mult | J (Hz) | ∫ (H) | assignment |
|---|---|---|---|---|---|
| 9.192 | 9.09–9.30 | br s (w ≈ 24 Hz) | – | 0.95 | NH⁺ |
| 9.032 | 9.012–9.056 | s | – | 1.04 | Ar‑OH |
| 8.993 | 8.974–9.012 | s | – | 1.01 | Ar‑OH |
| 8.524 | 8.42–8.63 | br s (w ≈ 25 Hz) | – | 0.95 | NH⁺ |
| 6.807 | 6.788–6.826 | d | 2.1 | 0.99 | ArH |
| 6.736 | 6.713–6.766 | d | 8.1 | 0.99 | ArH |
| 6.631 | 6.603–6.657 | dd | 8.1, 2.1 | 1.02 | ArH |
| 5.956 | 5.935–5.975 | d | 3.9 | 1.02 | CH–**OH** |
| 4.816 | 4.775–4.845 | ddd | 9.9, 3.6, 2.9 | 0.21* | C**H**(OH) – *sits 30 Hz from the presat carrier → ~80 % saturated, integral not quantitative* |
| 3.407 | 3.390–3.430 | s | – | 0.26 | H₂O (HDO) |
| 3.304 | 3.250–3.360 | sept | 6.3 | 1.08 | C**H**(CH₃)₂ (lines broadened ≈5 Hz by unresolved NH⁺ coupling) |
| 2.939 | 2.906–2.980 | dd | 12.2, 3.8 | 1.05 | CH₂ (H_B) |
| 2.867 | 2.830–2.906 | dd | 12.2, 9.3 | 1.04 | CH₂ (H_A) |
| 2.509 | 2.487–2.531 | quint | 1.9 | 0.16 | DMSO‑*d*₅ |
| 1.258 | 1.245–1.280 | d | 6.5 | 3.10 | CH₃ |
| 1.233 | 1.216–1.245 | d | 6.5 | 2.88 | CH₃ |
| 0.000 | −0.03–0.03 | s | – | 0.02 | TMS |

Notes
- The two methyl doublets overlap (Δδ = 12.3 Hz, same J = 6.45/6.49 Hz); the split at 1.2453 ppm makes the individual integrals ±5 %, their **sum is 6.07 H**.
- Everything else in the spectrum is accounted for as ¹³C satellites (±62 Hz on 1.23; ±72 Hz on 2.87/2.94 and 3.30; ±80 Hz on the ArH's; ±72 Hz on 4.82) or the presat hole at 4.65–4.75 — no unassigned signals above 15σ.
- Proton count (17.3 H observed, 18 H expected with the 0.8 H lost from the saturated CH) and the pattern (6 H as two CH₃ d, iPr septet, ABX CH₂ + CHOH, OH d 3.9 Hz, 1,2,4‑trisubstituted catechol ring, 2 ArOH, 2 NH⁺) identify the sample as **isoprenaline (isoproterenol) hydrochloride**.

```json
{"peaks": [
 {"shift": 9.192, "range": [9.09, 9.30],    "mult": "br s", "J": [],          "integral": 0.95},
 {"shift": 9.032, "range": [9.012, 9.056],  "mult": "s",    "J": [],          "integral": 1.04},
 {"shift": 8.993, "range": [8.974, 9.012],  "mult": "s",    "J": [],          "integral": 1.01},
 {"shift": 8.524, "range": [8.42, 8.63],    "mult": "br s", "J": [],          "integral": 0.95},
 {"shift": 6.807, "range": [6.788, 6.826],  "mult": "d",    "J": [2.1],       "integral": 0.99},
 {"shift": 6.736, "range": [6.713, 6.766],  "mult": "d",    "J": [8.1],       "integral": 0.99},
 {"shift": 6.631, "range": [6.603, 6.657],  "mult": "dd",   "J": [8.1, 2.1],  "integral": 1.02},
 {"shift": 5.956, "range": [5.935, 5.975],  "mult": "d",    "J": [3.9],       "integral": 1.02},
 {"shift": 4.816, "range": [4.775, 4.845],  "mult": "ddd",  "J": [9.9, 3.6, 2.9], "integral": 0.21},
 {"shift": 3.407, "range": [3.390, 3.430],  "mult": "s",    "J": [],          "integral": 0.26},
 {"shift": 3.304, "range": [3.250, 3.360],  "mult": "sept", "J": [6.3],       "integral": 1.08},
 {"shift": 2.939, "range": [2.906, 2.980],  "mult": "dd",   "J": [12.2, 3.8], "integral": 1.05},
 {"shift": 2.867, "range": [2.830, 2.906],  "mult": "dd",   "J": [12.2, 9.3], "integral": 1.04},
 {"shift": 2.509, "range": [2.487, 2.531],  "mult": "quint","J": [1.9],       "integral": 0.16},
 {"shift": 1.258, "range": [1.245, 1.280],  "mult": "d",    "J": [6.5],       "integral": 3.10},
 {"shift": 1.233, "range": [1.216, 1.245],  "mult": "d",    "J": [6.5],       "integral": 2.88},
 {"shift": 0.000, "range": [-0.03, 0.03],   "mult": "s",    "J": [],          "integral": 0.02}
]}
```