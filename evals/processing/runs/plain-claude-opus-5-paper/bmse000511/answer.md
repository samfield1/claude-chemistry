## 1. What's in the file

`acqus` says: Bruker XWIN‑NMR, **zg**, 1H at **SFO1 = 499.8425 MHz** (BF1 = 499.84), SW = 7002.80 Hz (14.01 ppm), O1 = 2505.8 Hz (centre ≈ 5.01 ppm), TD = 16384 (→ 8192 complex pts, AQ = 1.17 s), NS = 16, **D1 = 0.1 s**, solvent **CDCl₃**, DSPFVS 12 / DECIM 24, NC = ‑2.

## 2. Processing actually applied

| step | what I did |
|---|---|
| digital filter | group delay for DSPFVS 12/DECIM 24 = 70.17 pts → dropped the first 69 points; the residual fractional delay was absorbed into the first‑order phase (circularly shifting the FID instead produced ~1 % wrap‑around ripples, so I avoided it) |
| window | exponential, **LB = 0.3 Hz** (natural widths are already 2.0–2.7 Hz) |
| zero‑fill / FT | 8192 → **65536**, complex FT (0.107 Hz/pt) |
| phase | automatic entropy phasing failed (left 20–25° error on the low‑field half). Instead I fitted complex Lorentzians to 20 isolated multiplets, got the phase of each, and did a robust regression of φ vs frequency → **PH0 = +185.6°, PH1 = +66.2°** (residual scatter ±5°) |
| baseline | asymmetric least squares (λ = 3·10⁷, p = 0.005); a global polynomial blew up in the crowded 1–6 ppm region. Residual baseline in signal‑free windows ≤ 2·10⁵ (≈0.05 H per 0.2 ppm) |
| referencing | TMS singlet set to 0.000 ppm (independent check: residual CHCl₃ lands at **7.270** ✓) |

Noise σ ≈ 1.0·10⁴; tallest line (3.85) = 3.9·10⁸ → S/N ≈ 4·10⁴.

## 3. The spectrum

Full‑resolution figure written to **`spectrum.png`** (full trace + 4 expansions with ppm/multiplicity/integral labels). Text overview (bin maxima, clipped at 60; the 3.85 singlet is really 386):

```
.                      |                                      ||                                                 
.                  |   |                        |             ||                                                 
.                  |   |                  |     |             ||          |                                      
.                  |   |                  |     |             ||          |                                      
.             |    |   |                  |     |             ||          |                                      
.     |      ||    |   |                  |     |             ||          |                                      
.     |      ||    |   |                  |     |             ||          |                                      
.     |      ||    |   |                  |     |             ||          |                |                     
.     |      ||    |   |                  |     |             ||          |             |  |                     
.     |      ||    |   |                  |     |             ||        | ||            |  |                     
.     |      ||    | | |                  |     |             ||        | |||           |  |   |                 
.     |      ||    | | |                  |     ||            ||        |||||     | |   |  |   |                 
.     |      ||    | | |                  |     ||            ||     |  |||||     | ||  |  |   |   |             
.     |      ||    | | |            |     |     ||            ||     |  |||||     | ||  |  |   |   |             
.     |      ||    | | |            |     |     ||  ||        ||     |  |||||     | ||  |  |   ||  |             
.     |      ||    | | |            ||    |     ||  ||        ||     |  |||||     | ||  |  ||  ||  |             
.     |      ||    | |||            ||    |     ||  ||        ||     |  |||||     ||||  | |||  || ||         |   
.     |      ||    | |||            ||    |     ||  ||        ||     |  ||||||    ||||  |||||  || ||         |   
.     |      ||   || |||            ||    |     ||  ||       ||||   ||  ||||||    ||||| |||||  || ||         |   
.||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||
.----------------------------------------------------------------------------------------------------------------
.9           8           7           6           5           4           3           2           1           0     ppm
```

## 4. Peaks, multiplicities, J and integrals

Multiplicities/J come from fitting first‑order multiplet models (A, centre, linewidth, J‑set) to each region; integrals are trapezoidal over the listed window, **normalised so the 3.85 singlet = 3.00 H**.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral |
|---|---|---|---|---|
| 8.536 | 8.44–8.62 | d | 4.5 | 0.68 |
| 7.920 | 7.86–7.98 | d | 9.2 | 0.64 |
| 7.492 | 7.44–7.54 | d | 4.5 | 0.87 |
| 7.272 | 7.246–7.300 | dd | 9.2, 2.6 | 0.69 *(incl. CHCl₃ s at 7.270, ≈0.15)* |
| 7.163 | 7.12–7.20 | d | 2.6 | 1.04 |
| 6.034 | 5.98–6.09 | ddd | 17.7, 9.8, 7.5 | 0.70 *(vinyl CH)* |
| 5.557 | 5.53–5.59 | d (br, w½ 4.1 Hz) | 4.4 | 1.12 |
| 5.034 | 4.98–5.08 | m (2 H, =CH₂; 2nd‑order AB of ABX, apparent splitting ≈13.5) | – | 1.48 |
| 4.687 | 4.55–4.83 | br s (w½ ≈ 18 Hz, OH) | – | 0.94 |
| 3.848 | 3.81–3.89 | s (OCH₃; a weak foreign line at 3.839 sits on it) | – | 3.00 (ref) |
| 3.319 | 3.28–3.36 | ddd | 13.7, 7.8, 2.2 | 1.05 |
| 3.027 | 2.99–3.06 | td | 9.5, 4.2 | 1.18 |
| 2.871 | 2.82–2.93 | m (≥2 H, overlapping) | – | 2.34 |
| 2.726 | 2.65–2.79 | m | – | 1.47 |
| 2.213 | 2.17–2.25 | m (app. q) | ≈8.4 | 0.87 |
| 2.031 | 1.99–2.07 | dd | 13.1, 9.3 | 1.04 |
| 1.741 | 1.65–1.80 | br s (w½ ≈ 12 Hz) | – | 0.98 |
| 1.470 | 1.33–1.57 | m | – | 2.78 |
| 1.128 | 1.09–1.17 | ddd | 13.4, 9.3, 4.6 | 1.07 |
| 0.859 | 0.835–0.885 | t (impurity) | 7.2 | 0.34 |
| 0.000 | −0.02–0.02 | s (TMS, reference) | – | 0.07 |

Minor unassigned intensity (each ≤0.25 H): 3.89–4.10, 1.90–1.99, 1.17–1.29 (sharp s at 1.253), 2.93–2.99.

**Caveats you should know about**
* The aromatic pattern (d 4.5 / d 9.2 / d 4.5 / dd 9.2,2.6 / d 2.6 + 3 H OCH₃ + vinyl ddd + 2 H =CH₂ + CHOH) is a 6‑methoxy‑4‑substituted quinoline, i.e. a cinchona‑type alkaloid (quinine/quinidine family), with ~0.1–0.2 ppm concentration/aggregation offset from typical literature values.
* **Integrals are only semi‑quantitative**: D1 = 0.1 s with AQ = 1.17 s (1.27 s recycle) means T₁‑dependent saturation. Five protons that *must* be 1 H each (the quinoline CHs) measure 0.64–1.04 — that ±25 % spread is the real error bar on every integral in this table, whatever normalisation is chosen.
* Lines show a 1–2 % asymmetric "foot" on their high‑frequency side (shim/lineshape, not phase — it survives any phase choice); it is partly clipped by the baseline fit and adds a few % uncertainty to areas of sharp peaks.

```json
{"peaks": [{"shift": 8.536, "range": [8.44, 8.62], "mult": "d", "J": [4.5], "integral": 0.68}, {"shift": 7.920, "range": [7.86, 7.98], "mult": "d", "J": [9.2], "integral": 0.64}, {"shift": 7.492, "range": [7.44, 7.54], "mult": "d", "J": [4.5], "integral": 0.87}, {"shift": 7.272, "range": [7.246, 7.300], "mult": "dd", "J": [9.2, 2.6], "integral": 0.69}, {"shift": 7.163, "range": [7.12, 7.20], "mult": "d", "J": [2.6], "integral": 1.04}, {"shift": 6.034, "range": [5.98, 6.09], "mult": "ddd", "J": [17.7, 9.8, 7.5], "integral": 0.70}, {"shift": 5.557, "range": [5.53, 5.59], "mult": "d", "J": [4.4], "integral": 1.12}, {"shift": 5.034, "range": [4.98, 5.08], "mult": "m", "J": [], "integral": 1.48}, {"shift": 4.687, "range": [4.55, 4.83], "mult": "br s", "J": [], "integral": 0.94}, {"shift": 3.848, "range": [3.81, 3.89], "mult": "s", "J": [], "integral": 3.00}, {"shift": 3.319, "range": [3.28, 3.36], "mult": "ddd", "J": [13.7, 7.8, 2.2], "integral": 1.05}, {"shift": 3.027, "range": [2.99, 3.06], "mult": "td", "J": [9.5, 4.2], "integral": 1.18}, {"shift": 2.871, "range": [2.82, 2.93], "mult": "m", "J": [], "integral": 2.34}, {"shift": 2.726, "range": [2.65, 2.79], "mult": "m", "J": [], "integral": 1.47}, {"shift": 2.213, "range": [2.17, 2.25], "mult": "m", "J": [8.4], "integral": 0.87}, {"shift": 2.031, "range": [1.99, 2.07], "mult": "dd", "J": [13.1, 9.3], "integral": 1.04}, {"shift": 1.741, "range": [1.65, 1.80], "mult": "br s", "J": [], "integral": 0.98}, {"shift": 1.470, "range": [1.33, 1.57], "mult": "m", "J": [], "integral": 2.78}, {"shift": 1.128, "range": [1.09, 1.17], "mult": "ddd", "J": [13.4, 9.3, 4.6], "integral": 1.07}, {"shift": 0.859, "range": [0.835, 0.885], "mult": "t", "J": [7.2], "integral": 0.34}, {"shift": 0.000, "range": [-0.02, 0.02], "mult": "s", "J": [], "integral": 0.07}]}
```