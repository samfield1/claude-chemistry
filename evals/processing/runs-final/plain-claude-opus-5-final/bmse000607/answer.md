## Processing

**From `acqus`:** 499.84 MHz (BF1), SW = 7002.8 Hz (14.01 ppm), O1 = 2349.75 Hz → centre 4.701 ppm, TD = 32768 (16384 complex), NS = 4, `zgpr` (water presaturation), D2O, 300 K, DIGMOD digital/oversampled (DSPFVS 12, DECIM 24 → group delay 70.17).

Steps actually applied:

1. **Group delay / digital filter** – removed as an exact first‑order phase ramp *after* the FT (`post_proc`, non‑truncated grpdly). This is what makes p1 ≈ 0 instead of ~ –100°.
2. **Apodisation / zero-fill / FT** – 0.3 Hz exponential, zero-filled 16 k → 64 k (0.107 Hz/pt), complex FT, reversed to Bruker (descending ppm) order.
3. **Phasing** – p0 = **–153.5°**, p1 = **0°**. Obtained by fitting complex Lorentzians to three isolated singlets spanning the spectrum (9.21, 7.21, 3.81 ppm); their phases agreed to ±1.5°, confirming no first‑order term. Cross-checked by forcing the dispersive wings on both sides of each strong line to balance.
4. **Baseline** – peak regions masked (4σ + dilation), then a Whittaker/penalised‑smoothness baseline interpolated through the signal-free points and subtracted (plain ALS/airPLS overshoots badly next to the 3.81 ppm line). Signal‑free windows are now flat to < 1σ.
5. **Referencing** – BF1-based axis puts the sharp 9 H singlet at **0.000 ppm** (DSS internal reference) → axis accepted as-is. Residual HDO is at 4.70 ppm (presaturated, no peak).

Noise σ ≈ 660 (a.u.); tallest line S/N ≈ 5 × 10⁴; linewidths 1.8–2.9 Hz FWHM.

**Spectrum:** `spectrum.png` (full spectrum + ×200 vertical zoom with integral regions shaded) and `zooms.png` (per-multiplet expansions).

## Peak table

Integrals normalised to the 7.209 ppm singlet = 1.00; integration limits set at the local minima between neighbours.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral | note |
|---|---|---|---|---|---|
| 9.2091 | 9.160 – 9.258 | s (broad, 2.9 Hz) | – | 0.37 | no ¹³C satellites → exchangeable H (NH/OH); intensity lost by saturation transfer from presaturated H₂O |
| 7.2377 | 7.232 – 7.256 | s | – | 0.02 | minor (~2 %) companion of the 7.209 line |
| 7.2092 | 7.180 – 7.232 | s | – | 1.00 | ¹³C satellites at 7.368/7.047, **¹J(CH) = 161 Hz** → sp² (benzenoid) CH |
| 3.8279 | 3.824 – 3.845 | s | – | 0.07 | minor (~2 %) companion of the 3.807 line |
| 3.8066 | 3.780 – 3.824 | s | – | 3.50 | ¹³C satellites at 3.949/3.660, **¹J(CH) = 144.6 Hz** → Ar–OCH₃ / N–CH₃ |
| 3.7305 | 3.715 – 3.745 | s | – | 0.05 | impurity |
| 3.3548 | 3.335 – 3.375 | s | – | 0.10 | impurity (methanol-like) |
| 2.5068 | 2.490 – 2.522 | s | – | 0.05 | impurity |
| 1.2303 | 1.218 – 1.243 | s | – | 0.01 | impurity |
| −0.0017 | −0.015 – 0.012 | s | – | 0.003 | DSS reference (9 H) |

**Multiplicity/J:** every signal is a clean **singlet** – no J values can be quoted. I verified this with a resolution‑enhanced transform (−1.2 Hz Lorentzian / 2 Hz Gaussian, 128 k): all lines stay single, so any unresolved coupling is < ~0.5 Hz. The only splittings in the spectrum are the ¹³C satellite doublets listed above (161 and 144.6 Hz, each ~0.55 % of its parent).

**Caveats:** with D1 = 1 s (recycle ≈ 3.3 s) and only 4 scans the integrals are not strictly quantitative (±~10 %), and the 9.21 ppm exchangeable proton is strongly attenuated by the water presaturation. Taking 7.209 = 1 H, the 3.807 ppm line integrates as 3.5 H, i.e. consistent with an ArH : OCH₃ ratio of 1 : 3 (or 2 : 6) within the saturation error — the data look like an aromatic methoxy compound plus a slowly exchanging NH/OH and a few percent of small-molecule impurities.

```json
{"peaks": [{"shift": 9.2091, "range": [9.160, 9.258], "mult": "s", "J": [], "integral": 0.37}, {"shift": 7.2377, "range": [7.232, 7.256], "mult": "s", "J": [], "integral": 0.02}, {"shift": 7.2092, "range": [7.180, 7.232], "mult": "s", "J": [], "integral": 1.00}, {"shift": 3.8279, "range": [3.824, 3.845], "mult": "s", "J": [], "integral": 0.07}, {"shift": 3.8066, "range": [3.780, 3.824], "mult": "s", "J": [], "integral": 3.50}, {"shift": 3.7305, "range": [3.715, 3.745], "mult": "s", "J": [], "integral": 0.05}, {"shift": 3.3548, "range": [3.335, 3.375], "mult": "s", "J": [], "integral": 0.10}, {"shift": 2.5068, "range": [2.490, 2.522], "mult": "s", "J": [], "integral": 0.05}, {"shift": 1.2303, "range": [1.218, 1.243], "mult": "s", "J": [], "integral": 0.01}, {"shift": -0.0017, "range": [-0.015, 0.012], "mult": "s", "J": [], "integral": 0.003}]}
```