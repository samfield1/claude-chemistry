## Processing

| step | what I did |
|---|---|
| read | Bruker `fid` + `acqus`: 16384 complex pts, SW = 8012.8 Hz, SFO1 = 499.8424 MHz, `zgcppr` (presat @ 4.75 ppm), NS = 8, CDCl₃ (from the header path `cq_HA_quinone.CDCl3`) |
| digital filter | `remove_digital_filter` (GRPDLY = 67.98) |
| window / ZF / FT | EM lb = 0.3 Hz → zero-fill to 64 k → FT → reverse (0.12 Hz/pt; FWHM ≈ 1.5 Hz) |
| phase | ACME alone ran away on p1; instead I fitted the dispersion phase of 4 isolated lines vs. frequency → **p0 = −79.8°, p1 = −178.1°**. Residual dispersive lobes < 1 % of peak height at both ends of the sweep |
| baseline | asymmetric least-squares (λ = 1e9, p = 1e-3); residual offset ≤ 0.1 % of the tallest line |
| referencing | TMS set to 0.000 ppm → residual CHCl₃ falls at 7.265, silicone grease at 0.077, H₂O at 1.63 — all self-consistent |

Spectrum (full trace + integral regions + zooms of every multiplet) saved as **`spectrum.png`**.

The data is **1‑hydroxy‑9,10‑anthraquinone** (C₁₄H₈O₃, 7 aromatic CH + 1 OH) — integrals normalised so the four aromatic regions sum to 7 H.

## Peak table

| δ (ppm) | region (ppm) | mult. | J (Hz) | integral (H) | assignment |
|---|---|---|---|---|---|
| 12.600 | 12.685–12.505 | s | – | 0.63 | 1‑OH (see note) |
| 8.296 | 8.405–8.205 | m (AA′BB′) | – | 1.87 → 2 H | H5 + H8 |
| 7.816 | 7.945–7.745 | m | – | 3.12 → 3 H | H4 + H6 + H7 |
| 7.673 | 7.745–7.610 | t (app.) | 7.9 (dd 8.1/7.8) | 1.09 → 1 H | H3 |
| 7.301 | 7.400–7.277 | dd | 8.4, 1.0 | 0.93 → 1 H | H2 |
| 7.265 | 7.277–7.205 | s | – | 0.21 | CHCl₃ (solvent) |
| 1.628 | 1.665–1.575 | s (br) | – | 0.27 | H₂O |
| 0.077 | 0.110–0.050 | s | – | 0.28 | silicone grease |
| 0.000 | 0.025–(−0.025) | s | – | 0.14 | TMS (reference) |

Notes
- The OH integrates to only 0.63 H instead of 1 H: the presaturation pulse sits at 4.75 ppm and saturation is transferred to the exchangeable OH. Multiplicity/shift are unaffected.
- 8.30 and 7.82 are second‑order/overlapped envelopes (H5/H8 are a near‑degenerate AA′BB′ pair; H4 sits on top of H6/H7), so individual J's are not cleanly extractable — 11 and 8 partially resolved lines respectively, dominant ortho spacing ≈ 7.6–7.8 Hz.
- Small lines at 8.45, 7.98 and 7.51 (≈0.5 % each) are the ¹³C satellites (¹J_CH ≈ 163 Hz) of the 8.30, 7.82 and 7.67 signals; they were left out of the integral regions.

```json
{"peaks": [{"shift": 12.600, "range": [12.505, 12.685], "mult": "s", "J": [], "integral": 0.63}, {"shift": 8.296, "range": [8.205, 8.405], "mult": "m", "J": [], "integral": 1.87}, {"shift": 7.816, "range": [7.745, 7.945], "mult": "m", "J": [], "integral": 3.12}, {"shift": 7.673, "range": [7.610, 7.745], "mult": "t", "J": [7.9], "integral": 1.09}, {"shift": 7.301, "range": [7.277, 7.400], "mult": "dd", "J": [8.4, 1.0], "integral": 0.93}, {"shift": 7.265, "range": [7.205, 7.277], "mult": "s", "J": [], "integral": 0.21}, {"shift": 1.628, "range": [1.575, 1.665], "mult": "s", "J": [], "integral": 0.27}, {"shift": 0.077, "range": [0.050, 0.110], "mult": "s", "J": [], "integral": 0.28}, {"shift": 0.000, "range": [-0.025, 0.025], "mult": "s", "J": [], "integral": 0.14}]}
```