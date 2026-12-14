## Processing

**Raw data** (`acqus`): 500 MHz (SFO1 = 499.8424 MHz), SW = 8012.8 Hz (16.03 ppm), TD = 32768 (16 384 complex), AQ = 2.05 s, NS = 16, CDCl₃, DQD with GRPDLY = 67.98.

| step | what I did |
|---|---|
| digital filter | exact **fractional** circular shift of the FID by GRPDLY = 67.984 pts (FFT shift theorem), wrapped pre‑echo zeroed |
| window | quantitative spectrum: EM, LB = 0.5 Hz · analysis spectrum: Lorentz→Gauss (LB = −4 Hz, GB) → FWHM 1.0 Hz |
| zero‑fill / FT | 16 384 → 65 536 (0.122 Hz/pt), complex FT |
| phase | **p0 = 62°, p1 = 120°** |
| baseline | asymmetric least squares (ALS, λ chosen so only ≫30 Hz features are fitted), applied over the whole spectrum |
| referencing | TMS line set to 0.000 ppm (residual CHCl₃ then falls at 7.270) |

Two things were worth the effort:

* **Autophasing (ACME/entropy) failed badly here.** Every line sits on a broad, ~±250 Hz pedestal (poor lineshape/shims), which fools entropy‑ and height‑based phasing. I got p0/p1 from two genuinely isolated singlets (TMS, CHCl₃, 3634 Hz apart) using three independent criteria — time‑domain fit of the band‑filtered single line, height maximisation and tail symmetry on the resolution‑enhanced spectrum — all agreeing on ≈102° at CHCl₃ and ≈157° at TMS, i.e. a real first‑order term (consistent with DE + pulse ring‑down). After this correction both reference lines are symmetric to <1 %.
* **Lineshape:** FWHM 2.3–2.6 Hz with broad feet carrying ~15 % of the area. J's were therefore read from the resolution‑enhanced spectrum (1.0 Hz), integrals from the normally‑apodised one with contiguous regions cut at the valleys.

**Spectrum: `spectrum.png`** — full spectrum with shaded integral regions + resolution‑enhanced insets of the key multiplets.

## Peak table (normalised to δ 5.138 = 1 H)

| δ /ppm | region /ppm | mult | J /Hz | ∫ (H) | note |
|---|---|---|---|---|---|
| 7.270 | 7.19–7.32 | s | – | 0.22 | residual CHCl₃ |
| 5.138 | 4.98–5.33 | t | 3.7 | 1.00 | olefinic CH |
| 3.533 | 3.40–3.63 | d | 11.1 | 1.00 | AB partner of 3.193 |
| 3.222 | 3.04–3.34 | dd | 11.1, 4.8 | 1.01 | ⎫ co‑integrated (2.03 H total) |
| 3.193 | 3.04–3.34 | d | 11.1 | 1.02 | ⎭ |
| 2.455 | 2.00–2.95 | br | – | 0.49 | broad, unresolved (OH / background) |
| 1.909 | 1.80–2.00 | m | – | 2.72 | |
| 1.769 | 1.70–1.80 | m | – | 0.36 | |
| 1.484 | 1.275–1.70 | m | – | 10.13 | CH/CH₂ envelope, unresolvable |
| 1.209 | 1.143–1.275 | m | – | 0.81 | |
| 1.103 | 1.052–1.143 | s | – | 2.04 | CH₃ |
| 0.998 | 0.967–1.052 | s | – | 2.86 | ⎫ shared region (5.83 H), split by height |
| 0.988 | 0.967–1.052 | s | – | 2.97 | ⎭ |
| 0.949 | 0.939–0.967 | s | – | 3.07 | CH₃ |
| 0.933 | 0.848–0.939 | s | – | 3.04 | CH₃ |
| 0.809 | 0.754–0.848 | d | 6.0 | 2.11 | ⎫ shared region (4.34 H) |
| 0.793 | 0.754–0.848 | s | – | 2.23 | ⎭ CH₃ |
| 0.734 | 0.656–0.754 | m | – | 0.81 | |
| 0.000 | −0.10–0.05 | s | – | 0.61 | TMS |

**Caveats worth knowing:** (i) the three low‑field CH signals come out at 1.00 : 1.00 : 2.03, which is a good internal check on phase/baseline; (ii) a broad pedestal at δ 0.05–0.65 (≈2.2 H‑equiv.) is the feet of the methyl lines — if added back, the methyl envelope (0.66–1.14) totals 21.3 H ≈ 7 × CH₃; (iii) integrals in the 1.1–2.0 ppm envelope are low by ~15–20 % (dense overlap + pedestal removed as baseline), so treat them as indicative only; (iv) J's are ±0.3 Hz. The pattern (1 H t J = 3.7 at 5.14, isolated AB J = 11.1 at 3.53/3.19, dd 11.1/4.8 at 3.22, seven methyls) is what you'd expect for a 12‑ene triterpenoid 3,28‑diol (erythrodiol/uvaol type) — a useful consistency check, not a formal assignment.

```json
{"peaks": [{"shift": 7.27, "range": [7.19, 7.32], "mult": "s", "J": [], "integral": 0.22}, {"shift": 5.138, "range": [4.98, 5.33], "mult": "t", "J": [3.7], "integral": 1.0}, {"shift": 3.533, "range": [3.4, 3.63], "mult": "d", "J": [11.1], "integral": 1.0}, {"shift": 3.222, "range": [3.04, 3.34], "mult": "dd", "J": [11.1, 4.8], "integral": 1.01}, {"shift": 3.193, "range": [3.04, 3.34], "mult": "d", "J": [11.1], "integral": 1.02}, {"shift": 2.455, "range": [2.0, 2.95], "mult": "br", "J": [], "integral": 0.49}, {"shift": 1.909, "range": [1.8, 2.0], "mult": "m", "J": [], "integral": 2.72}, {"shift": 1.769, "range": [1.7, 1.8], "mult": "m", "J": [], "integral": 0.36}, {"shift": 1.484, "range": [1.275, 1.7], "mult": "m", "J": [], "integral": 10.13}, {"shift": 1.209, "range": [1.143, 1.275], "mult": "m", "J": [], "integral": 0.81}, {"shift": 1.103, "range": [1.052, 1.143], "mult": "s", "J": [], "integral": 2.04}, {"shift": 0.998, "range": [0.967, 1.052], "mult": "s", "J": [], "integral": 2.86}, {"shift": 0.988, "range": [0.967, 1.052], "mult": "s", "J": [], "integral": 2.97}, {"shift": 0.949, "range": [0.939, 0.967], "mult": "s", "J": [], "integral": 3.07}, {"shift": 0.933, "range": [0.848, 0.939], "mult": "s", "J": [], "integral": 3.04}, {"shift": 0.809, "range": [0.754, 0.848], "mult": "d", "J": [6.0], "integral": 2.11}, {"shift": 0.793, "range": [0.754, 0.848], "mult": "s", "J": [], "integral": 2.23}, {"shift": 0.734, "range": [0.656, 0.754], "mult": "m", "J": [], "integral": 0.81}, {"shift": 0.0, "range": [-0.1, 0.05], "mult": "s", "J": [], "integral": 0.61}]}
```