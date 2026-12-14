Done — here's what came out, and one important thing I had to fix along the way.

## Processing

**Acquisition** (from `acqus`): DRX‑500, `zg30`, 1H at 500.13 MHz, SW = 7002.8 Hz (14.00 ppm), TD = 36450 (18225 complex), AQ = 2.6 s, NS = 24, CDCl₃, DECIM 24/DSPFVS 12 (GRPDLY ≈ 70–71 pts).

**Pipeline**
1. Read `fid`, removed the digital-filter group delay (71 pts), EM apodization, zero-fill (128 k), FT.
2. **Lineshape problem:** the raw spectrum has ~7 Hz, strongly asymmetric lines with satellite humps at +17/+28/+47 Hz. I checked the profile of the 7.63 and 3.48 lines in magnitude mode — they are *identical to <2 %*, so this is an instrumental kernel (bad shim + a ~0.3 Hz field drift during acquisition), not structure. So I did a **reference deconvolution (FIDDLE)** on the isolated 3.479 singlet, target = 1.5 Hz Lorentzian. Lines went from **7.0 → 1.5 Hz FWHM**, symmetric.
3. **Phasing:** zero-order is fixed exactly by the deconvolution; a residual first-order term of **21.6°/ppm** was fitted from the peak-top phases (independently reproduced as 21.8°/ppm on the conventionally-processed data; residuals <3°).
4. **Baseline:** signal-masked robust spline (flat to <1 noise σ across the whole range). Final S/N ≈ 2700.

![spectrum](spectrum.png) — `spectrum.png`: (a) standard processing, (b) lineshape-corrected, plus zooms of every peak.

## Peak table

Integrals from the lineshape-corrected spectrum (stable to ±1 % over windows of ±20…±200 Hz; the ratio 3.479/7.633 = **1.46** is reproduced to 0.3 % by a phase-independent complex-integral measurement on the raw data). Normalised to 7.633 ≡ 2.00 H.

| δ (ppm) | range (ppm) | mult. | J (Hz) | integral | FWHM |
|---|---|---|---|---|---|
| 7.633 | 7.560–7.700 | s | – | 2.00 | 1.5 Hz |
| 6.795 | 6.760–6.830 | s | – | 0.13 | 1.4 Hz |
| 4.226 | 4.205–4.250 | m (unresolved) | – | 0.06 | 5.3 Hz |
| 3.479 | 3.400–3.560 | s | – | 2.92 | 1.6 Hz |
| 1.147 | 1.060–1.250 | m, br | – | 0.25 | ~20 Hz |
| 0.783 | 0.720–0.860 | m, br | – | 0.07 | ~8 Hz |
| 0.369 | 0.320–0.430 | m, br | – | 0.05 | ~45 Hz |

**Notes / caveats**
- **No J couplings are resolvable anywhere.** The three strong lines are true singlets (1.4–1.6 Hz wide after lineshape correction, i.e. J < ~0.5 Hz); the weak features at 1.15/0.78/0.37 are genuinely broad humps (grease/aliphatic-type impurity), so no J can be quoted. The 4.226 signal shows hints of ~4 Hz structure but at S/N ≈ 16 I won't call it.
- The two main singlets integrate **2.00 : 2.92**, i.e. a clean **2 H : 3 H** (e.g. sp²‑CH ×2 + CH₃). Supporting evidence from the ¹³C satellites in the raw data: **¹J = 158 Hz** for the 7.633 line (sp²/aromatic CH) and **¹J = 147 Hz** for the 3.479 line (sp³ CH₃).
- **Shifts are uncalibrated.** There is no `procs`/SR in the dataset and no sharp residual CHCl₃ line to anchor on (the 7.633 line is *not* CHCl₃ — its ¹J is 158 Hz, not 209 Hz). The axis uses the Bruker default (0 ppm ≡ BF1), so a constant offset of up to a few tenths of a ppm is possible.
- Features I deliberately **excluded as artifacts**: the humps at 3.05/3.92 and 7.21/8.07 ppm are deconvolution mask-edge ghosts (they sit at ±210–250 Hz from each strong peak, scale with its intensity, and are absent in the raw spectrum). Likewise the "peaks" at 7.54–7.60 and 3.39–3.45 in the raw data are just the instrumental lineshape satellites of the two big singlets.

```json
{"peaks": [{"shift": 7.633, "range": [7.56, 7.7], "mult": "s", "J": [], "integral": 2.0}, {"shift": 6.795, "range": [6.76, 6.83], "mult": "s", "J": [], "integral": 0.13}, {"shift": 4.226, "range": [4.205, 4.25], "mult": "m", "J": [], "integral": 0.06}, {"shift": 3.479, "range": [3.4, 3.56], "mult": "s", "J": [], "integral": 2.92}, {"shift": 1.147, "range": [1.06, 1.25], "mult": "m", "J": [], "integral": 0.25}, {"shift": 0.783, "range": [0.72, 0.86], "mult": "m", "J": [], "integral": 0.07}, {"shift": 0.369, "range": [0.32, 0.43], "mult": "m", "J": [], "integral": 0.05}]}
```