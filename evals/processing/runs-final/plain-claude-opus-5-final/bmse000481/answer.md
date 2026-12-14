## Processing

**Acquisition (from `acqus`):** 500 MHz (BF1 = 499.84 MHz), `zgpr` (1D with water presaturation), D₂O, TD = 32768, SW = 14.01 ppm (7002.8 Hz), NS = 4, D1 = 1 s.

**Pipeline**
1. Read FID, **removed the Bruker digital-filter group delay** (DECIM 24 / DSPFVS 12 → 16384 → 16312 complex points).
2. Exponential apodization, LB = 0.3 Hz (lines are only ~1.9 Hz wide, so minimal broadening), zero-fill to 64k → FT → reverse (Bruker convention). Digital resolution 0.107 Hz/pt.
3. **Phase:** ACME auto-phase for a start, then refined by minimizing the wing-asymmetry of the 5 strongest lines → **p0 = +44.9°, p1 = −46.0°**. No negative or dispersive lobes remain on any line.
4. **Baseline:** signal mask by 5σ clipping + dilation (water presat region 4.4–5.0 ppm forced out), piecewise-median knots, smoothed → subtracted. Residual noise σ ≈ 7.3 × 10².
5. **Referencing:** sharp singlet at 0.0555 ppm (raw axis) = internal **DSS** → axis shifted so DSS = 0.000 ppm. (Only the 9H singlet is visible; the DSS CH₂'s are ≈0.9 % of the analyte, i.e. below/at noise — consistent.) After this correction the shifts match phenyl acetate exactly.

**Spectrum:** `spectrum.png` (full spectrum with shaded integral regions, plus zooms of the aromatic, phenol, CH₃ and acetate regions).

The compound is **phenyl acetate** (PhO‑C(O)CH₃): a 3H singlet at 2.294 and a monosubstituted-benzene A₂B₂C pattern, d (ortho, 2H) upfield of t (meta, 2H) — the signature of an O-acyl phenyl. Trace hydrolysis products (phenol + acetate, ~2 %) and the DSS reference are also present.

## Peak table

Integrals normalized to the CH₃ singlet = 3.00 (cleanest, unambiguous 3H). Lines were also Lorentzian-deconvoluted to confirm spacings.

| # | δ (ppm) | range (ppm) | mult | J (Hz) | integral | nominal | assignment |
|---|---------|-------------|------|--------|----------|---------|------------|
| 1 | 7.375 | 7.330–7.420 | t | 7.8 | 1.72 | 2H | H3/H5 (meta) |
| 2 | 7.224 | 7.190–7.265 | t | 7.4 | 0.98 | 1H | H4 (para) |
| 3 | 7.091 | 7.045–7.125 | d | 7.9 | 1.63 | 2H | H2/H6 (ortho)* |
| 4 | 2.294 | 2.255–2.335 | s | – | 3.00 | 3H | OC(O)**CH₃** |
| 5 | 6.903 | 6.870–6.940 | t | 7.3 | 0.034 | – | phenol H4 (trace) |
| 6 | 6.794 | 6.755–6.815 | d | 7.9 | 0.051 | – | phenol H2/H6 (trace) |
| 7 | 2.075 | 2.055–2.095 | s | – | 0.063 | – | acetate/acetic acid (trace) |
| 8 | 1.256 | 1.240–1.272 | s | – | 0.030 | – | unassigned trace |
| 9 | 0.000 | −0.030–0.030 | s | – | 0.080 | – | DSS reference (9H) |

\* apparent doublet; fitted linewidth 2.8–2.9 Hz vs 1.9 Hz for the CH₃ singlet, and the fit resolves a ~1.3 Hz fine splitting → really a dd (J ≈ 7.9, ~1.3 meta). The aromatic t's are likewise broadened by unresolved meta/para couplings (~1 Hz).

**Caveats worth knowing:** the aromatic integrals sum to 4.34H instead of 5H relative to the CH₃ = 3H. That is *not* a processing error — D1 = 1 s (total recycle ≈ 3.3 s) is far from 5·T₁, so the fast-relaxing CH₃ is over-represented relative to the slowly relaxing ring protons. Within the aromatic multiplets themselves the ratio is 1.72 : 0.98 : 1.63 ≈ 2 : 1 : 2 (~±8 %, limited by the broad "skirts" of the very intense lines). Phenol's H3/H5 triplet (~7.16 ppm) sits under the skirt of peak 3 and was not integrated separately. Nothing is observable between 2.5 and 6.7 ppm (water region suppressed by presaturation).

```json
{"peaks": [{"shift": 7.375, "range": [7.330, 7.420], "mult": "t", "J": [7.8], "integral": 1.72}, {"shift": 7.224, "range": [7.190, 7.265], "mult": "t", "J": [7.4], "integral": 0.98}, {"shift": 7.091, "range": [7.045, 7.125], "mult": "d", "J": [7.9], "integral": 1.63}, {"shift": 2.294, "range": [2.255, 2.335], "mult": "s", "J": [], "integral": 3.00}, {"shift": 6.903, "range": [6.870, 6.940], "mult": "t", "J": [7.3], "integral": 0.034}, {"shift": 6.794, "range": [6.755, 6.815], "mult": "d", "J": [7.9], "integral": 0.051}, {"shift": 2.075, "range": [2.055, 2.095], "mult": "s", "J": [], "integral": 0.063}, {"shift": 1.256, "range": [1.240, 1.272], "mult": "s", "J": [], "integral": 0.030}, {"shift": 0.000, "range": [-0.030, 0.030], "mult": "s", "J": [], "integral": 0.080}]}
```