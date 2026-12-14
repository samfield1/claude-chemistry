## Processing (what I did)

Raw data: Bruker 1D `zgcppr` (presat), 499.84 MHz, D₂O, TD = 19478 (9739 complex), SW = 6493.5 Hz, NS = 16, GRPDLY = 67.99.

| step | setting |
|---|---|
| group delay | dropped the 68 digital‑filter points (residual ramp absorbed into PHC1) |
| window | exponential, LB = 0.6 Hz (lines are only 2.5–3 Hz wide) |
| zero‑fill / FT | 64 k complex (0.099 Hz/pt), first point halved |
| phase | p0 = −172°, p1 = −149° over the sweep. Fitted objectively: I Lorentzian‑fitted the isolated lines (2.69, 2.86, 7.39 ppm) to get φ(δ), then refined on a (p0,p1) grid minimising negative intensity *after* baseline correction → residual negative area above 8σ is 2×10⁻⁵ of the total |
| baseline | the raw spectrum has a −2×10⁶ rolling offset; corrected with a smoothing spline fitted only to signal‑free bins (flatness‑flagged, 400 bins, 2nd‑difference penalty), interpolated through the crowded windows |
| referencing | **important:** there is a sharp 2.3 Hz singlet at −0.150 ppm on the as‑acquired (carrier = 4.70 ppm) scale, accompanied by small multiplets exactly 0.63/1.78/2.91 ppm higher with 2H:2H:2H:9H intensities → that is **DSS**. I therefore set SR so DSS = 0.000 ppm (+0.150 ppm on everything). HOD/presat then sits at 4.845 ppm. |
| S/N | noise σ = 5.1×10³, tallest peak 4.3×10⁸ → S/N ≈ 8×10⁴ |

Spectrum (full + expansions, integral regions shaded and labelled): **`spectrum.png`**

Integrals are normalised to the clean 3‑proton singlet at 2.695 ppm = 3.00 H; on that scale the whole spectrum sums to ~23 H (a phenyl‑containing, N‑CH₃ tropane‑ester‑like pattern – not asserted, just a consistency check).

## Peak table

| δ (ppm) | region (ppm) | mult. | J (Hz) | ∫ (H) | comment |
|---|---|---|---|---|---|
| 7.41 | 7.360–7.503 | m | ~6.8–7.6 (app.) | 4.76 | 5 ArH, 2H+2H+1H overlapped |
| 5.062 | 5.010–5.120 | t | 4.9 | 0.81 | only 0.22 ppm from presat → partly bleached (true ≈1 H) |
| 4.194 | 4.160–4.303 | dd | 10.5, 7.7 | 1.10 | X part of an ABX |
| 3.97 | 3.897–4.036 | m (AB of ABX) | ≈10.5 (gem), 6.6 | 2.17 | 2nd‑order, 7 lines |
| 3.832 | 3.805–3.897 | m (br) | – | 1.11 | unresolved, lw ≈ 12 Hz |
| 3.72 | 3.601–3.805 | m (br) | – | 1.25 | |
| 2.695 | 2.620–2.739 | s | – | 3.00 | normalisation reference |
| 2.36 | 2.303–2.449 | m | – | 1.82 | |
| 2.19 | 2.129–2.303 | m | – | 2.26 | |
| 2.07 | 1.969–2.129 | m | – | 2.76 | |
| 1.93 | 1.856–1.969 | m | 16.5 (app.) | 1.40 | |
| 1.566 | 1.473–1.658 | m | – | 1.10 | |
| *2.864* | 2.845–2.880 | s | – | 0.31 | sharp impurity |
| *2.754* | 2.739–2.804 | s | – | 0.13 | sharp impurity |
| *7.331* | 7.252–7.360 | m | – | 0.16 | minor aromatic impurity |
| *1.73* | 1.658–1.765 | m | 17.0 | 0.11 | minor |
| 2.912 / 1.808 / 0.619 / 0.000 | see JSON | t / m / t / s | 7.9 / 8.4 / 8.5 / – | 0.02/0.01/0.01/0.05 | DSS reference |

Caveats: (i) 1.86–2.45 ppm is one continuous 8.2 H envelope — the four "m" entries are split at baseline minima, so individual values carry ±0.3 H; the interpolated baseline across that gap is the dominant error. (ii) 4.76–4.96 ppm (presat hole) is excluded from integration. (iii) J values flagged "app." are apparent line spacings in second‑order/overlapped multiplets.

```json
{"peaks": [{"shift": 7.41, "range": [7.36, 7.503], "mult": "m", "J": [], "integral": 4.76}, {"shift": 7.331, "range": [7.252, 7.36], "mult": "m", "J": [], "integral": 0.16}, {"shift": 5.062, "range": [5.01, 5.12], "mult": "t", "J": [4.9], "integral": 0.81}, {"shift": 4.194, "range": [4.16, 4.303], "mult": "dd", "J": [10.5, 7.7], "integral": 1.1}, {"shift": 3.971, "range": [3.897, 4.036], "mult": "m", "J": [10.5, 6.6], "integral": 2.17}, {"shift": 3.832, "range": [3.805, 3.897], "mult": "m", "J": [], "integral": 1.11}, {"shift": 3.716, "range": [3.601, 3.805], "mult": "m", "J": [], "integral": 1.25}, {"shift": 2.695, "range": [2.62, 2.739], "mult": "s", "J": [], "integral": 3.0}, {"shift": 2.864, "range": [2.845, 2.88], "mult": "s", "J": [], "integral": 0.31}, {"shift": 2.754, "range": [2.739, 2.804], "mult": "s", "J": [], "integral": 0.13}, {"shift": 2.36, "range": [2.303, 2.449], "mult": "m", "J": [], "integral": 1.82}, {"shift": 2.19, "range": [2.129, 2.303], "mult": "m", "J": [], "integral": 2.26}, {"shift": 2.07, "range": [1.969, 2.129], "mult": "m", "J": [], "integral": 2.76}, {"shift": 1.93, "range": [1.856, 1.969], "mult": "m", "J": [16.5], "integral": 1.4}, {"shift": 1.73, "range": [1.658, 1.765], "mult": "m", "J": [17.0], "integral": 0.11}, {"shift": 1.566, "range": [1.473, 1.658], "mult": "m", "J": [], "integral": 1.1}, {"shift": 2.912, "range": [2.88, 2.965], "mult": "t", "J": [7.9], "integral": 0.02}, {"shift": 1.808, "range": [1.765, 1.856], "mult": "m", "J": [8.4], "integral": 0.01}, {"shift": 0.619, "range": [0.58, 0.66], "mult": "t", "J": [8.5], "integral": 0.01}, {"shift": 0.0, "range": [-0.04, 0.04], "mult": "s", "J": [], "integral": 0.05}]}
```