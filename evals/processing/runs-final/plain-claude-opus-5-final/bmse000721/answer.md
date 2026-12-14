## Processing

**Acquisition (from `acqus`):** 1H at 499.84 MHz (SFO1 = 499.842349), CDCl₃, 298 K, `zg`, NS = 16, TD = 19478 (9739 complex pts), SW = 6493.5 Hz (12.99 ppm), AQ = 1.49 s, DIGMOD digital, GRPDLY = 67.99.

**Pipeline** (nmrglue, script reproducible):

1. Read FID, truncate to TD/2, **remove DSP group delay** (`remove_digital_filter`).
2. Apodize EM **lb = 0.5 Hz** (lines are 1.4–1.9 Hz wide, so this is gentle), zero‑fill to 64 k, first point ×0.5, FT, reverse to Bruker axis order.
3. **Phase**: p0 = −201.7°, p1 = +307.3°. (p1 is large because of the residual *fractional* group delay, 0.986 dwell ≈ 355°.) Phases were optimised by minimising negative intensity **and** forcing the two wings of the strong peaks to be symmetric (checked at 7.3 ppm and at the TMS line: wings 0.183 vs 0.187 ‰ and 0.109 vs 0.109 ‰ of peak height → no dispersive residue).
4. **Baseline**: 5th‑order polynomial fitted through signal‑free windows (−1.7…−0.5, 0.6…4.6, 5.4…6.0, 8.3…10.8 ppm). Residual baseline noise σ = 1.7 kU, S/N(7.32) ≈ 2.5·10⁴.
5. **Referencing**: no `procs`/SR available, so the raw axis (carrier O1/BF1 = 4.70 ppm) was shifted by −0.042 ppm to put the sharp singlet at raw 0.0424 ppm to **0.00 ppm = TMS**. That line is confirmed as TMS by its ¹³C satellites at ±59.1 Hz (¹J_CH = 118.2 Hz, diagnostic for Si–CH₃).

Figure written to **`spectrum.png`** (full spectrum with shaded integral regions + zooms of the aromatic multiplet, the 5.05 singlet and TMS). Text preview:

```
FULL SPECTRUM                         AROMATIC ZOOM (7.40 → 7.17)
            ^                                          ^^
            |                                          ||
            |                                          ||
            |                          ^            ^  ||
            |                          |            |  ||
            |                          |            |^ ||
            |         ^                |           ^|| ||^
            |         |                |          ^|||||||^
  ^^^^^^^^^^|^^^^^^^^^|^^^^^^^^^^^^^^^^|^^^^^     ^|||||||||^  ^^ ^^
  --+----+----+----+----+----+----+----+----     ||||||||||||||||||^^^
   10   8    6    5    4    2    1    0           7.35   7.30   7.25
   (7.32)   (5.05)                (TMS 0.00)
```

Only three signals exist above 3σ over the whole −1.8 → 11.2 ppm window (no OH/NH, nothing aliphatic).

## Peak table

| # | δ (ppm) | range integrated (ppm) | mult. | J (Hz) | integral (H) |
|---|---------|------------------------|-------|--------|--------------|
| 1 | 7.32 (centroid 7.317; strongest lines 7.3317, 7.3230) | 7.19 – 7.36 | m (2nd‑order AA′BB′C) | not first‑order; apparent line spacings 4.0–4.5 (strong pair Δ = 4.33) | **10.02** |
| 2 | 5.047 | 5.00 – 5.09 | s | – | **1.00** |
| 3 | 0.000 | −0.06 – 0.06 | s | – | 2.90 (TMS internal std., not analyte) |

Notes
- Integrals normalised to the 5.047 singlet = 1.00 H; the ratio is stable to ±1 % against region limits (9.92–10.15 for the aromatics). ¹³C satellites (7.53 / 7.21 ppm, ¹J = 161 Hz; 0.16 / −0.08 ppm, ¹J = 118 Hz) were deliberately **excluded** from the integral regions.
- The 12 resolved aromatic lines (7.3317 s, 7.3230 vs, 7.3076, 7.3057, 7.2976, 7.2895, 7.2815, 7.2726, 7.2638, 7.2552, 7.2488, 7.2427) are **not** a doublet: a full 5‑spin density‑matrix simulation of a mono‑substituted phenyl with δ(ortho/meta) ≈ 7.330, δ(para) ≈ 7.27, J_o = 7.8, J_m = 1.4, J_p = 0.6 Hz reproduces the two tall lines (Δ 4.4 Hz, 1.00/0.79) and the whole upfield comb — i.e. a strongly coupled, near‑degenerate phenyl. So quoting a "J = 4.3 Hz doublet" would be wrong; it is a second‑order **m**.
- 10 : 1 ArH : CH with nothing else is consistent with a Ph₂CH–X compound (δ 5.05 s fits e.g. diphenylacetonitrile). Residual CHCl₃ is not resolvable — it lies inside the aromatic envelope (expected 7.26), which is also why TMS, not CHCl₃, was used for referencing.

```json
{"peaks": [{"shift": 7.317, "range": [7.19, 7.36], "mult": "m", "J": [], "integral": 10.02}, {"shift": 5.047, "range": [5.00, 5.09], "mult": "s", "J": [], "integral": 1.00}, {"shift": 0.000, "range": [-0.06, 0.06], "mult": "s", "J": [], "integral": 2.90}]}
```