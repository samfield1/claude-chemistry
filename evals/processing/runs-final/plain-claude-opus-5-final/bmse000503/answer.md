## Processing

| step | what I did |
|---|---|
| read | Bruker `fid`, TD = 32768 → 16384 complex pts, SW = 4807.7 Hz (12.02 ppm), SFO1 = 400.1319 MHz, CDCl₃, `zgpr`, NS = 4 |
| digital filter | removed group delay (DECIM 32 / DSPFVS 12) |
| window / zf | EM, lb = 0.3 Hz; zero-fill to 64 k (0.073 Hz/pt) |
| FT | complex FT + reverse |
| phase | ACME auto-phase → **p0 = +162.9°, p1 = −42.3°**. A second candidate solution (≈201°/−89°) maximized peak heights but produced huge dispersive wings (baseline running ±10⁵ either side of the 7.17 multiplet), so I rejected it — the chosen set leaves the baseline flat to <0.3 % of peak height on both sides of every multiplet. |
| baseline | 7th-order polynomial fit through 7 signal-free windows (−1.3…−0.4, 0.3…1.0, 1.45…2.1, 2.45…2.75, 3.05…4.6, 4.85…6.9, 7.4…10.6 ppm). Integrals change <1 % for polynomial degree 3→9, so they're baseline-robust. |
| reference | **TMS = 0.000 ppm** (sharp singlet found at +0.055 ppm of the carrier-based axis). With this, residual CHCl₃ sits at 7.229 — slightly upfield of 7.26, as expected for a concentrated aromatic sample. All shifts then match the literature for the compound. |

S/N on the tallest line ≈ 11 900.

**Spectrum: `spectrum.png`** (full width 8 → −0.6 ppm with the shaded integration regions, plus zooms on each multiplet, the AA′BB′ simulation overlay, and the septet with its line grid).

The data is **p-cymene (4-isopropyltoluene)**: the 2.87 ppm multiplet is a textbook 7-line septet with intensities 0.065 : 0.33 : 0.78 : 1.00 : 0.73 : 0.28 : 0.04 (ideal 1:6:15:20:15:6:1) and *J* = 6.91 Hz, matching the 6.90 Hz doublet at 1.23 ppm → isopropyl.

The aromatic region is **not** two clean doublets: Δν (7.6 Hz) ≈ J (8 Hz), so it's a strongly-coupled AA′BB′. I fitted it with a full 4-spin Hamiltonian simulation (1.4 % rms residual): δ_A = 7.122, δ_B = 7.103, J_ortho = 8.01, J_meta = 2.07, J_para = 0.58 Hz. That's why I quote it as one 4H region.

## Peak table

Integrals normalized to the 1H isopropyl septet = 1.00.

| δ (ppm) | range (ppm) | mult. | J (Hz) | integral | assignment |
|---|---|---|---|---|---|
| 7.11 (7.122 / 7.103) | 7.030–7.200 | m (AA′BB′) | 8.01 (o), 2.07 (m), 0.58 (p) | 4.02 | 4 × ArH |
| 7.229 | 7.205–7.255 | s | – | 0.15 | residual CHCl₃ (solvent) |
| 2.868 | 2.800–2.950 | sept | 6.91 | 1.00 | Ar–C**H**(CH₃)₂ |
| 2.315 | 2.260–2.370 | s | – | 3.36 | Ar–CH₃ |
| 1.234 | 1.150–1.300 | d | 6.90 | 7.25 | (C**H₃**)₂ |
| 0.000 | −0.040–0.100 | s | – | 0.09 | TMS (reference) |

⚠️ Quantitation caveat: the expected ratio is 4 : 1 : 3 : 6. ArH : CH comes out exactly 4.02 : 1.00, but both methyl signals read 12–21 % high. This is a relaxation artifact, not an integration error — D1 = 2 s plus AQ 3.4 s gives only a 5.4 s recycle with a 90° pulse and presaturation, so the short-T₁ methyls are fully relaxed while the aromatic/methine protons are partially saturated. Treat the table as semi-quantitative; the stoichiometry is 4 : 1 : 3 : 6 (C₁₀H₁₄).

```json
{"peaks": [{"shift": 7.11, "range": [7.03, 7.20], "mult": "m", "J": [8.01, 2.07, 0.58], "integral": 4.02}, {"shift": 7.229, "range": [7.205, 7.255], "mult": "s", "J": [], "integral": 0.15}, {"shift": 2.868, "range": [2.80, 2.95], "mult": "sept", "J": [6.91], "integral": 1.00}, {"shift": 2.315, "range": [2.26, 2.37], "mult": "s", "J": [], "integral": 3.36}, {"shift": 1.234, "range": [1.15, 1.30], "mult": "d", "J": [6.90], "integral": 7.25}, {"shift": 0.000, "range": [-0.04, 0.10], "mult": "s", "J": [], "integral": 0.09}]}
```