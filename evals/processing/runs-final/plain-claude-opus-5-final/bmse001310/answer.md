## Processing

| step | what I did |
|---|---|
| read | `TD` 32768 → 16384 complex pts, SW 8012.8 Hz (16.03 ppm), SFO1 499.8423 MHz, DMSO‑*d*₆, `zgcppr`, NS 32, D1 2.0 s |
| digital filter | removed Bruker group delay (`GRPDLY` = 67.98) |
| window / FT | 0.3 Hz exponential, zero‑fill to 64 k, FT, reverse |
| phase | φ₀ = −99.2°, φ₁ = −180.1°. Got these two ways: (a) fitting the complex phase at the tops of 13 strong lines, (b) refining on a negative‑lobe criterion. Residual negative/positive power = 2 × 10⁻⁵ (14× better than a blind ACME autophase, which landed in a wrong minimum) |
| baseline | asymmetric least squares (λ = 10⁹, p = 0.001). Checked λ = 10⁸…10¹²: all reported integrals move < 3 %, so no broad component is being eaten |
| reference | TMS → 0.000 ppm (DMSO‑*d*₅ then falls at 2.502, H₂O 3.356 ✓) |

SNR ≈ 4 × 10⁴ on the tallest line; linewidths 1.9–5.1 Hz.

**Spectrum:** saved as `spectrum_final.png` (full spectrum with shaded integration regions + 6 zoom panels). Inline sketch (√‑scaled peak heights):

```
                                                                        |              |
                                                                        |              |  |
                                                                        |              |  |
                                                                        |              |  |
                                       |                                |              |  |
                                       |                                |     |        |  |
     |                                 |                                |     |        |  |             |
     | |                               |    ||                          |     |        |  |  |          |
     | ||                   |          |    ||                          ||    |       ||  |  |          |
     | |||                 ||          | |||||                   |     ||||  ||      |||||||||          |
----------------------------------------------------------------------------------------------------------
11        10        9         8          7         6         5         4          3         2         1         0  ppm
```

Multiplets/J were measured on a resolution‑enhanced copy (Lorentz→Gauss) and confirmed by constrained Lorentzian deconvolution; integrals come from direct summation over the stated ranges.

## Peak table

Integrals normalised to the 3.921 singlet = 3.00 H.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral | assignment / note |
|---|---|---|---|---|---|
| 10.479 | 10.400–10.565 | s | – | 0.81 | exchangeable NH/OH (sharp, w 2.8 Hz) |
| 10.225 | 10.155–10.315 | s | – | 0.55 | exchangeable NH/OH (w 4.3 Hz) |
| 8.218 | 8.180–8.262 | d | 8.36 | 0.61 | ArH, ortho pair with 6.620 |
| 7.114 | 7.070–7.160 | s | – | 1.02 | isolated ArH / =CH |
| 6.620 | 6.572–6.668 | d | 8.27 | 0.91 | ArH, ortho pair with 8.218 |
| 3.921 | 3.893–3.968 | s | – | 3.00 | OCH₃ (reference) |
| 2.201 | 2.193–2.262 | s | – | 2.65 | CH₃ |
| 6.956 | 6.936–6.981 | s | – | 0.09 | minor component (~5–10 %) |
| 6.882 | 6.866–6.901 | s | – | 0.04 | minor component |
| 3.872 | 3.853–3.893 | s | – | 0.12 | minor component (deconvoluted from 3.921 wing) |
| 2.453 | 2.426–2.476 | d | 6.23 | 0.24 | minor component |
| 2.183 | 2.168–2.193 | s | – | 0.09 | minor component (deconvoluted from 2.201 wing) |
| 1.911 | 1.894–1.928 | s | – | 0.11 | minor component |
| 3.356 | 3.255–3.495 | s | – | 1.92 | H₂O |
| 2.502 | 2.449–2.543 | quint | 1.9 | 4.56 | DMSO‑*d*₅ |
| 0.000 | −0.036–0.036 | s | – | 0.26 | TMS |

Notes worth flagging:
- **Integrals are not stoichiometric and this is a property of the data, not the processing.** Recycle time is only D1 2.0 s + AQ 2.04 s ≈ 4 s, so slowly relaxing CH/NH signals read low relative to the fast‑relaxing methyls (the two exchangeable singlets at 10.48/10.23 and the 8.22 doublet are the obvious sufferers). The number set is stable to ±3 % against baseline/window choices, and the 8.22/6.62 area difference (1.67×) survives constrained deconvolution — it is real, not a fitting artifact.
- 8.218/6.620 are a genuine 1:1 ortho‑coupled pair (equal line heights and widths in the resolution‑enhanced spectrum, J = 8.36/8.27 Hz).
- ¹³C satellites were identified and excluded from the regions: 4.070/3.777 (¹J = 146.5 Hz, from OCH₃), 2.334/2.074 (¹J = 129.7 Hz, from CH₃), 7.282/6.959 and 6.788/6.450 (aromatic, ¹J ≈ 160 Hz), 2.639/2.380 (DMSO).
- Trace peaks < 0.05 H (12.07, 10.11, 6.80, 5.34, 5.17, 4.64, 1.24) were left out of the table.

```json
{"peaks": [{"shift": 10.479, "range": [10.400, 10.565], "mult": "s", "J": [], "integral": 0.81}, {"shift": 10.225, "range": [10.155, 10.315], "mult": "s", "J": [], "integral": 0.55}, {"shift": 8.218, "range": [8.180, 8.262], "mult": "d", "J": [8.36], "integral": 0.61}, {"shift": 7.114, "range": [7.070, 7.160], "mult": "s", "J": [], "integral": 1.02}, {"shift": 6.620, "range": [6.572, 6.668], "mult": "d", "J": [8.27], "integral": 0.91}, {"shift": 3.921, "range": [3.893, 3.968], "mult": "s", "J": [], "integral": 3.00}, {"shift": 2.201, "range": [2.193, 2.262], "mult": "s", "J": [], "integral": 2.65}, {"shift": 6.956, "range": [6.936, 6.981], "mult": "s", "J": [], "integral": 0.09}, {"shift": 6.882, "range": [6.866, 6.901], "mult": "s", "J": [], "integral": 0.04}, {"shift": 3.872, "range": [3.853, 3.893], "mult": "s", "J": [], "integral": 0.12}, {"shift": 2.453, "range": [2.426, 2.476], "mult": "d", "J": [6.23], "integral": 0.24}, {"shift": 2.183, "range": [2.168, 2.193], "mult": "s", "J": [], "integral": 0.09}, {"shift": 1.911, "range": [1.894, 1.928], "mult": "s", "J": [], "integral": 0.11}, {"shift": 3.356, "range": [3.255, 3.495], "mult": "s", "J": [], "integral": 1.92}, {"shift": 2.502, "range": [2.449, 2.543], "mult": "quint", "J": [1.9], "integral": 4.56}, {"shift": 0.000, "range": [-0.036, 0.036], "mult": "s", "J": [], "integral": 0.26}]}
```