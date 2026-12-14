## Processing

Read from `acqus`: `TD` 19478 (→ 9739 complex pts), `SW_h` 6493.5 Hz, `SFO1` 499.8423 MHz, `O1` 2349.25 Hz (carrier at 4.70 ppm), `GRPDLY` 67.986, `NS` 16, CDCl₃, 298 K.

| step | what I did |
|---|---|
| group delay | fractional circular left‑shift of the FID by 67.9856 pts (DSP group delay), wrapped pre‑echo zeroed |
| apodisation | exponential, LB = 0.3 Hz (AQ = 1.49 s) |
| zero fill / FT | 9671 → 65536 complex, complex FT, first point × 0.5 |
| phase | p0 = **+49.7°**, p1 = **+155.0°**. Determined by zeroing the dispersive (antisymmetric) component of 6 isolated lines across the whole width (19 724 → 56 395 pts); the fit is linear to ±4°, and it agrees with a global negative‑lobe‑minimisation scan |
| baseline | asymmetric‑least‑squares (p = 5·10⁻⁴, λ = 10⁵ on 8× decimated data), interpolated back. Residual offsets in blank windows ≤ 3·10⁴ vs peak heights 10⁷–10⁸ |
| referencing | TMS singlet set to 0.000 ppm (CDCl₃ then falls at 7.269 — good) |

Quality: TMS FWHM **1.68 Hz**, noise σ ≈ 4.5·10³ → S/N > 8000 on the strongest lines.

**Spectrum: `spectrum.png`** — full −0.4…8 ppm trace (top) plus expansions of 3.6–5.3 and 0.7–2.7 ppm, with the integrated regions shaded.

Line positions were refined by parabolic interpolation of each maximum; J's are the mean of the within‑multiplet spacings.

## Peak table

Integrals are relative, normalised to the 4.008 quartet ≡ 1.00.

| δ (ppm) | region (ppm) | mult. | J (Hz) | integral | note |
|---|---|---|---|---|---|
| 7.269 | 7.305–7.235 | s | – | 0.14 | CHCl₃ (solvent) |
| 4.964 | 5.040–4.862 | sext | 6.2 | 0.78 | 6 lines, ≈1:5:10:10:5:1 |
| 4.008 | 4.060–3.955 | q | 7.2 | 1.00 | pairs with the 1.081 d |
| 3.845 | 3.900–3.792 | quint | 6.6 | 1.03 | dq with J_d ≈ J_q |
| 2.497 | 2.565–2.445 | quint | 7.2 | 1.03 | |
| 2.33 | 2.400–2.270 | m | ~7.3 | 0.28 | |
| 1.95 | 2.050–1.855 | m | – | 2.18 | |
| 1.75 | 1.830–1.682 | m | – | 2.05 | |
| 1.61 | 1.682–1.552 | m | – | 1.31 | |
| 1.49 | 1.552–1.425 | m | – | 1.03 | |
| 1.31 | 1.395–1.248 | m | – | 1.43 | broad CH₂ envelope |
| 1.224 | 1.248–1.196 | d | 6.2 | 3.17 | CH₃; sits on the 1.31 envelope |
| 1.081 | 1.150–1.030 | d | 7.0 | 3.20 | CH₃ |
| 0.874 | 0.980–0.815 | m | – | 0.46 | |
| 0.000 | 0.140–−0.060 | s | – | 2.46 | TMS + its ¹³C satellites (±60 Hz) |

Notes worth flagging:
- The two methyl doublets integrate to **3.17 and 3.20** independently — i.e. both are clean 3H CH₃ doublets, which makes the 4.008 q ≈ 0.94 H. On a "CH₃ = 3.00" scale the other entries become 0.73 / 0.94 / 0.97 / 0.96 / 0.26 / 2.04 / 1.92 / 1.23 / 0.97 / 1.34 / 0.43.
- J(1.081 d) = 7.0 Hz matches J(4.008 q) = 7.2 Hz → a CH₃–CH< with no other coupling partner; J(1.224 d) = 6.2 Hz matches the 4.964 sextet (6.2 Hz) → CH₃–CH(O)–CH₂.
- The 1.224 d overlaps the 1.25–1.40 envelope; splitting the block at 1.248 (as tabulated) reproduces the total block integral 4.62. A local linear baseline under the doublet instead gives 2.58 / 1.31 m → 2.05, so treat these two rows as ±0.3 each.
- Non‑integral values at 2.33, 1.61 and 0.87 plus weak signals at 2.6–3.7, 4.1–4.8, 5.2–5.6, 6.0–6.4 and 7.4–8.2 ppm (all ≤ 3 % of the main peaks) indicate minor impurities — so this is not a single pure component and the fractional integrals shouldn't be forced to whole numbers.

```json
{"peaks": [{"shift": 7.269, "range": [7.235, 7.305], "mult": "s", "J": null, "integral": 0.14}, {"shift": 4.964, "range": [4.862, 5.04], "mult": "sext", "J": [6.2], "integral": 0.78}, {"shift": 4.008, "range": [3.955, 4.06], "mult": "q", "J": [7.2], "integral": 1.0}, {"shift": 3.845, "range": [3.792, 3.9], "mult": "quint", "J": [6.6], "integral": 1.03}, {"shift": 2.497, "range": [2.445, 2.565], "mult": "quint", "J": [7.2], "integral": 1.03}, {"shift": 2.33, "range": [2.27, 2.4], "mult": "m", "J": null, "integral": 0.28}, {"shift": 1.95, "range": [1.855, 2.05], "mult": "m", "J": null, "integral": 2.18}, {"shift": 1.75, "range": [1.682, 1.83], "mult": "m", "J": null, "integral": 2.05}, {"shift": 1.61, "range": [1.552, 1.682], "mult": "m", "J": null, "integral": 1.31}, {"shift": 1.49, "range": [1.425, 1.552], "mult": "m", "J": null, "integral": 1.03}, {"shift": 1.31, "range": [1.248, 1.395], "mult": "m", "J": null, "integral": 1.43}, {"shift": 1.224, "range": [1.196, 1.248], "mult": "d", "J": [6.2], "integral": 3.17}, {"shift": 1.081, "range": [1.03, 1.15], "mult": "d", "J": [7.0], "integral": 3.2}, {"shift": 0.874, "range": [0.815, 0.98], "mult": "m", "J": null, "integral": 0.46}, {"shift": 0.0, "range": [-0.06, 0.14], "mult": "s", "J": null, "integral": 2.46}]}
```