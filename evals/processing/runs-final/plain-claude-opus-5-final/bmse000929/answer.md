## Processing

**File/acquisition:** Bruker 1D zgcppr (water presat), BF1 = 499.84 MHz, SW = 8012.8 Hz (16.03 ppm), TD = 32768 (16384 complex), NS = 8, D2O, 298 K, GRPDLY = 67.98.

**Pipeline**
1. **Digital-filter / group delay:** removed the 67.98-point DSP delay as a *fractional* FFT time-shift (not integer truncation), so almost no artificial first-order phase is left.
2. **Apodization + zero-fill:** exponential, LB = 0.5 Hz (singlet FWHM ≈ 1.6–2 Hz afterwards), zero-filled to 64 k → 0.12 Hz/pt.
3. **FT**, reversed to Bruker frequency order.
4. **Phasing:** PH0/PH1 optimised by minimising the negative-lobe area over the signal regions (Nelder–Mead), result **PH0 = –274.0°, PH1 = +101.3°**; checked by lineshape (DSS singlet and aromatic lines are symmetric Lorentzians, no dispersive wings). ACME auto-phase gave a dispersive solution and was rejected.
5. **Baseline:** asymmetric-least-squares (airPLS-type, λ = 1e7) over the whole spectrum; residual baseline ≈ 1.5 × noise. Each integral additionally got a local linear baseline from its window edges.
6. **Referencing:** sharp 9H singlet at –0.1834 ppm (raw axis) = **DSS → 0.000 ppm** (confirmed: its CH2 multiplets then fall at 0.61, 1.76 and ~2.92 ppm, exactly the DSS pattern). All shifts below are on this scale.

**Plot:** `spectrum_1H.png` — full spectrum (7.6 → –0.6 ppm) with expansions of the aromatic region, the two CH2 triplets and the OCH3 singlet.

The spectrum is a single clean compound + DSS: a 1,2,4-trisubstituted (4-OH/3-OMe) ring (d 1.9, d 8.1, dd 8.1/1.9), an OCH3 singlet and an Ar–CH2–CH2–N spin pair (J ≈ 7.3 Hz) → **3-methoxytyramine** (consistent with BMRB bmse000929). The HDO residual (presat-distorted, ~4.88 ppm) was excluded.

## Peak table

Integrals normalised to OCH3 = 3.00 H. Multiplet centres and J values from Lorentzian deconvolution of each multiplet (line positions good to ±0.1 Hz).

| # | δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) | assignment |
|---|---------|-------------|------|--------|--------------|------------|
| 1 | 6.971 | 6.950–6.993 | d | 1.9 | 0.97 | H-2 (ring) |
| 2 | 6.907 | 6.886–6.930 | d | 8.1 | 0.82 | H-5 |
| 3 | 6.817 | 6.793–6.841 | dd | 8.1, 1.9 | 0.93 | H-6 |
| 4 | 3.870 | 3.850–3.890 | s | – | 3.00 | OCH3 |
| 5 | 3.249 | 3.222–3.277 | t | 7.3 | 1.97 | CH2–NH2 |
| 6 | 2.930 | 2.903–2.958 | t | 7.3 | 1.87 | Ar–CH2 |
| 7 | 1.756 | 1.700–1.800 | m | – | 0.10 | DSS CH2 (ref.) |
| 8 | 0.607 | 0.575–0.640 | m | – | 0.09 | DSS CH2 (ref.) |
| 9 | 0.000 | –0.030–0.030 | s | – | 0.37 (=9H of DSS) | DSS Si(CH3)3 |

Notes
- H-5/H-6 show clear AB roofing (line-intensity ratio 1.47, predicted 1.42 for Δν = 45 Hz, J = 8.05 Hz) — the "doublet" at 6.907 therefore looks lop-sided; it is not an impurity.
- The aromatic integrals run ~10 % low relative to OCH3/CH2 (0.82–0.97 instead of 1.00). Expected here: recycle time is only ~4 s (D1 = 2 s + AQ = 2.04 s) so the longer-T1 aromatic CH's are partially saturated; 13C satellites (±79 Hz, ~1.1 %) also lie outside the windows.
- The 2.930 triplet contains the DSS –CH2–SO3 triplet (~2.92, ≈0.1 H on this scale), which is why it is slightly broader than its partner.
- Trace impurities (each ≤0.08 H): 3.83, 3.72, 3.67, 3.64, 3.10 (t), 1.10, 1.01 ppm; not included in the table.
- DSS is ~26× more dilute than the analyte per proton (its 9H singlet = 0.37 H on the analyte scale).

```json
{"peaks": [{"shift": 6.971, "range": [6.950, 6.993], "mult": "d", "J": [1.9], "integral": 0.97}, {"shift": 6.907, "range": [6.886, 6.930], "mult": "d", "J": [8.05], "integral": 0.82}, {"shift": 6.817, "range": [6.793, 6.841], "mult": "dd", "J": [8.05, 1.9], "integral": 0.93}, {"shift": 3.870, "range": [3.850, 3.890], "mult": "s", "J": [], "integral": 3.00}, {"shift": 3.249, "range": [3.222, 3.277], "mult": "t", "J": [7.3], "integral": 1.97}, {"shift": 2.930, "range": [2.903, 2.958], "mult": "t", "J": [7.3], "integral": 1.87}, {"shift": 1.756, "range": [1.700, 1.800], "mult": "m", "J": [], "integral": 0.10}, {"shift": 0.607, "range": [0.575, 0.640], "mult": "m", "J": [], "integral": 0.09}, {"shift": 0.000, "range": [-0.030, 0.030], "mult": "s", "J": [], "integral": 0.37}]}
```