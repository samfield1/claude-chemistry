## Processing

Read with `nmrglue` from `./bmse001339/1H` — 1H, 500 MHz (BF1 = 499.84 MHz, SFO1 = 499.8423 MHz), DMSO‑d₆, `zgcppr` (water presat), TD = 32768 (16 384 complex), SW = 8012.8 Hz (16.03 ppm), NS = 32, GRPDLY = 67.98.

| step | what I did |
|---|---|
| digital filter | group‑delay (67.98 pts) removed as a linear phase *after* FT (no FID truncation → flat baseline) |
| window | exponential, LB = 0.3 Hz (lines are ~1.3 Hz wide, AQ 2.05 s) |
| zero‑fill / FT | 16 384 → 65 536 pts, complex FT (0.122 Hz/pt) |
| phase | PH0/PH1 fitted from the phase of 19 resolved lines, then refined by minimising negative lobes: **ph0 = +83.6°, ph1 = −24304°** (= −24474° group delay + ~+170° real). Check: real‑part heights = magnitude heights to <1 % for all major lines → properly phased |
| baseline | iteratively re‑weighted 8th‑order polynomial on signal‑free points; residual baseline ±2.4 × 10⁴ vs 1H line height ~1.8 × 10⁸ (flat to ~0.01 %) |
| reference | residual DMSO quintet set to 2.500 ppm (−0.0083 ppm shift) |

Plot saved as **`spectrum.png`** (full spectrum + zoom panels on all integrated regions). In‑chat view (bin max, √‑scaled, normalised so 1H = 1):

```
 2.17 |###########################    441.8   CH3
 2.50 |##########      70.5   DMSO-d6
 3.37 |############################################################  2170   H2O
 3.75 |################################   628.2  OMe
 3.81 |#################################   679.9  OMe
 3.85 |##############################   562.7  OMe
 6.72 |###############   145.1  AB
 6.94 |############    87.7   br (NH?)
 7.0-8.2 | #  ~0.7  (very broad hump, ~1H)
 8.37 |############    91.7   d
 8.95 |############    96.0   s
 9.02 |############    99.6   d
12.36 |####    12.5   br s
 1.05 |######    22.2   EtOH impurity
```

## Peak table

Integrals from direct summation over the ranges given (global baseline already flat), normalised so that the three methoxy singlets sum to 9H (1H = 1.95 × 10⁶ a.u.).

| δ (ppm) | range (ppm) | mult. | J (Hz) | integral (H) | w½ (Hz) |
|---|---|---|---|---|---|
| 12.356 | 12.10–12.66 | br s | – | 0.98 | 22 (exchangeable) |
| 9.012 | 8.988–9.048 | d | 8.45 | 0.80 | 1.3 |
| 8.948 | 8.916–8.988 | s | – | 0.94 | 3.2 |
| 8.364 | 8.330–8.400 | d | 8.45 | 0.73 | 1.2 |
| 6.943 | 6.880–7.010 | br s | – | 2.11 | 7.3 (exchangeable, e.g. NH₂) |
| 6.717 | 6.662–6.772 | AB (2 × d) | 8.5 (Δν = 14.6 Hz; δ_A 6.732, δ_B 6.702) | 1.96 | 1.6 |
| 3.851 | 3.832–3.876 | s | – | 3.11 | 1.7 |
| 3.811 | 3.790–3.832 | s | – | 2.76 | 1.2 |
| 3.753 | 3.730–3.790 | s | – | 3.13 | 1.5 |
| 2.171 | 2.145–2.200 | s | – | 2.90 | 2.0 |

Not in the table (solvent/impurities, same scale): H₂O 3.356 (≈20H, presaturated), DMSO‑d₅ 2.500 (quintet, J = 1.8), ethanol 1.051 (t, J = 7.0, 0.14H) + 4.37 (t, OH) + CH₂ buried under water, methanol 3.16 (d, J≈5, 0.06H) + 4.12 (q), traces at 6.55/6.52, 8.79, 9.47, 10.13 (<3 % of 1H).

Notes / caveats
- The 6.70–6.74 four‑line pattern is a textbook AB quartet (equal 8.4–8.6 Hz spacings, inner/outer = 2.9 ≈ 3 ⇒ Δν = √3·J), i.e. two mutually ortho‑coupled H, 2H total — not two independent doublets.
- The 9.012 and 8.364 doublets are the same coupled pair (J identical, 8.45 Hz) and integrate consistently low (0.73–0.80H). Most likely incomplete relaxation (D1 = 2 s + AQ 2 s, 90° pulse) for these two isolated aromatic CH; treat them as 1H each.
- There is a genuine, very broad hump (~1.0–1.8 × 10⁶, ≈1H total) spanning 7.0–8.2 ppm, 50× above baseline noise and not removable by the polynomial baseline — probably a strongly exchange‑broadened NH. I left it out of the table since no shift/J can be defined for it; it inflates the 8.364 window by <2 %.
- 3.851/3.811/3.753 are three inequivalent OMe (3H each); the middle one fits ~10 % low in both direct integration and Lorentzian deconvolution (overlap of the narrow line with its neighbours' wings).

```json
{"peaks": [{"shift": 12.356, "range": [12.10, 12.66], "mult": "br s", "J": [], "integral": 0.98}, {"shift": 9.012, "range": [8.988, 9.048], "mult": "d", "J": [8.45], "integral": 0.80}, {"shift": 8.948, "range": [8.916, 8.988], "mult": "s", "J": [], "integral": 0.94}, {"shift": 8.364, "range": [8.330, 8.400], "mult": "d", "J": [8.45], "integral": 0.73}, {"shift": 6.943, "range": [6.880, 7.010], "mult": "br s", "J": [], "integral": 2.11}, {"shift": 6.717, "range": [6.662, 6.772], "mult": "AB", "J": [8.5], "integral": 1.96}, {"shift": 3.851, "range": [3.832, 3.876], "mult": "s", "J": [], "integral": 3.11}, {"shift": 3.811, "range": [3.790, 3.832], "mult": "s", "J": [], "integral": 2.76}, {"shift": 3.753, "range": [3.730, 3.790], "mult": "s", "J": [], "integral": 3.13}, {"shift": 2.171, "range": [2.145, 2.200], "mult": "s", "J": [], "integral": 2.90}]}
```