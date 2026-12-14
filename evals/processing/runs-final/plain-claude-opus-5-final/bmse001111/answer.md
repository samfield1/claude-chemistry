## Processing

**Acquisition (from `acqus`)** — `zgcppr` (1D with weak presaturation, PLW9 = 0.17 mW at O1 = 4.750 ppm), 1H at SFO1 = 499.8424 MHz, SW = 8012.8 Hz (16.03 ppm), TD = 32768 (16384 complex, AQ = 2.04 s), NS = 8, 298 K, solvent CDCl₃, DSPFVS 20 / GRPDLY 67.984.

**Pipeline**
1. **Group delay** — the Bruker digital-filter delay (67.984 pts, non‑integer) was removed *exactly* as a frequency‑domain ramp `exp(2πi·GRPDLY·m/N)` rather than by integer truncation (that left a ~350° residual first-order phase).
2. **Apodisation / ZF** — first point ×0.5, 0.3 Hz exponential, zero-fill 16k → 64k.
3. **FT** → complex spectrum, reversed to Bruker order.
4. **Phase** — p0 = +136.9°, p1 = +30.6°, fitted by minimising the negative-lobe + wing-asymmetry penalty on isolated lines (TMS, 4.68, 0.95, 1.71, 5.34). Residual absorption purity ≥ 0.98 on all analyte lines (the CHCl₃ line alone stays ~0.84 — it has a local phase anomaly).
5. **Baseline** — signal-masked Whittaker smoother (2nd-difference penalty, λ = 5×10⁹, signal mask dilated ±150 pts). Residual baseline in blank windows ≤ 3×10³ vs. rms noise 3.4×10³, i.e. flat to within the noise.
6. **Referencing** — TMS set to 0.000 ppm. Sanity check: the residual solvent line then falls at **7.2623 ppm** (CHCl₃ = 7.26) ✔

Line widths: TMS 2.1 Hz, 0.949 singlet 1.8 Hz, so J < 2 Hz is not resolvable. I also made a Lorentz→Gauss resolution-enhanced copy (FWHM 1.2 Hz) purely for reading splittings. SNR of the tallest line ≈ 7×10⁴.

**Spectrum:** `spectrum.png` (full 7.8 → −0.6 ppm trace with integral regions shaded + 6 zoom panels: 5.45–5.22, 2.45–1.60, 1.60–1.05, 1.05–0.70, 4.80–4.55, 7.35–7.18 ppm).

## Peak table

Integrals normalised so the non-solvent, non-reference signals sum to 24 H — this is self-consistent: the three deconvoluted sharp methyl singlets (1.7135, 0.9491, and the 0.88/0.87 group) then all come out at 3.0 H each (equal Lorentzian areas 702 / 696 / 607 M·Hz).

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) | note |
|---|---|---|---|---|---|
| 7.262 | 7.236–7.292 | s | – | 0.14 | CHCl₃, solvent (not in normalisation) |
| 5.339 | 5.260–5.430 | m | – | 0.68 | olefinic CH, W½ = 9.5 Hz, apparent 2.6 Hz spacings |
| 4.682 | 4.655–4.712 | s (br) | – | 0.22 | W½ = 3.8 Hz; sits 23 Hz from the presat carrier → **integral unreliable (saturated)** |
| 2.276 | 2.170–2.400 | m | – | 1.86 | dense ~2–3 Hz line comb |
| 1.984 | 1.820–2.170 | m | – | 4.41 | allylic envelope |
| 1.713 | 1.655–1.820 | s + m | – | 4.24 | sharp 3H singlet at 1.7135 (W½ 3.1 Hz, allylic CH₃) on ~1.2 H of m |
| 1.600 | 1.500–1.655 | m | – | 0.91 | |
| 1.411 | 1.335–1.500 | m | – | 2.80 | |
| 1.230 | 1.085–1.335 | m | – | 1.78 | |
| 0.949 | 0.898–1.030 | s + m | – | 3.70 | sharp 3H singlet at 0.9491 (W½ 1.8 Hz) + 0.7 H m (0.973, 0.998) |
| 0.874 | 0.727–0.898 | m (d + s) | 6.2 | 3.35 | CH₃ **d** 0.8806/0.8681 (J = 6.2) overlapping a line at 0.8738 |
| 0.725 | 0.560–0.727 | m | – | 0.03 | trace impurity |
| 0.000 | −0.025–0.025 | s | – | 0.33 | TMS reference (not in normalisation) |

**Caveats worth knowing:** (i) nothing at all appears between 2.45 and 5.26 ppm except the 4.68 line, so there is no CH–O/CH–N; the ~24 H total, one olefinic CH, one allylic CH₃ singlet, one quaternary CH₃ singlet and a CH₃ doublet are consistent with a C₁₅ terpenoid hydrocarbon, but I would not assign it from a 1D alone. (ii) The 1.82–2.40 and 1.09–1.50 envelopes are continuous — the boundaries I used are the local minima, so individual multiplets there cannot be integrated separately. (iii) Broad multiplets (notably 5.339) lose ~10–15 % of their Lorentzian wings to the baseline mask, which is why that integral reads 0.68 rather than 1.0.

```json
{"peaks": [{"shift": 7.262, "range": [7.236, 7.292], "mult": "s", "J": [], "integral": 0.14}, {"shift": 5.339, "range": [5.26, 5.43], "mult": "m", "J": [], "integral": 0.68}, {"shift": 4.682, "range": [4.655, 4.712], "mult": "s(br)", "J": [], "integral": 0.22}, {"shift": 2.276, "range": [2.17, 2.4], "mult": "m", "J": [], "integral": 1.86}, {"shift": 1.984, "range": [1.82, 2.17], "mult": "m", "J": [], "integral": 4.41}, {"shift": 1.713, "range": [1.655, 1.82], "mult": "s+m", "J": [], "integral": 4.24}, {"shift": 1.6, "range": [1.5, 1.655], "mult": "m", "J": [], "integral": 0.91}, {"shift": 1.411, "range": [1.335, 1.5], "mult": "m", "J": [], "integral": 2.8}, {"shift": 1.23, "range": [1.085, 1.335], "mult": "m", "J": [], "integral": 1.78}, {"shift": 0.949, "range": [0.898, 1.03], "mult": "s+m", "J": [], "integral": 3.7}, {"shift": 0.874, "range": [0.727, 0.898], "mult": "m(d+s)", "J": [6.2], "integral": 3.35}, {"shift": 0.725, "range": [0.56, 0.727], "mult": "m", "J": [], "integral": 0.03}, {"shift": 0.0, "range": [-0.025, 0.025], "mult": "s", "J": [], "integral": 0.33}]}
```