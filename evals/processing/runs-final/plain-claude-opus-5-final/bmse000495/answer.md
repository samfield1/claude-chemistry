I processed the data end-to-end. Here's what was in the files and what I did.

## Acquisition (from `acqus`)
| | |
|---|---|
| Nucleus / field | ¹H, SFO1 = 499.8423 MHz (11.7 T) |
| Pulse program | `zgpr` (water presaturation), NS = 4, DS = 4 |
| TD / SW | 32768 (16384 complex) / 7002.8 Hz = 14.01 ppm |
| Carrier O1 | 2349.748 Hz = 4.701 ppm (on the HDO line) |
| Solvent / T | D₂O / 300 K, 5 mm TXO Z-grad probe |
| Digital filter | DECIM 24, DSPFVS 12 → group delay 70.167 pts |

## Processing
1. **Group delay** — removed the DSP group delay as a *fractional* frequency-domain shift (70.167 pts). Doing this properly is the key step: naïve integer truncation left a ~−140° first-order phase that defeated automatic phasing.
2. **Window / FT** — DC offset correction, 0.5 Hz exponential line broadening, zero-fill to 64 k, first point ×0.5, complex FT.
3. **Phase** — instead of trusting ACME (which locked onto the baseline roll), I measured the phase of four strong, well-isolated lines spread across the whole sweep (7.30, 1.13, 1.03, 0.90 ppm). They were all ≈ −15°, i.e. **no first-order error**: applied PH0 = +14.6°, PH1 = +1.1° (negligible).
4. **Baseline** — the intense methyl region sits on a broad dispersive roll. Masked all signal (>6σ from local median, dilated), took medians of signal-free points in 0.02 ppm bins, cubic-spline interpolated, subtracted. Check: 5.6–6.9 ppm now integrates to 7 (vs. σ = 568 per point), 3.4–4.6 → 546, 1.85–2.15 → −841, i.e. empty regions are flat and zero.
5. **Referencing** — a 1.5 Hz-wide singlet sits at 0.0387 ppm on the as-acquired axis; this is the internal aqueous standard (DSS/TSP type). I set it to **0.000 ppm** (axis shifted −0.0387 ppm). *If you prefer the as-acquired scale (presat carrier = 4.701 ppm), add 0.039 to every shift below.*
6. **Peaks / integrals** — picked at >15σ with prominence filtering; linewidths 1.7–2.0 Hz (singlets) to ~6 Hz (multiplets). Integrated by trapezoidal rule over contiguous windows; normalised so the three sharp CH₃-type singlets average 3.00 H.

**Spectrum: `spectrum.png`** (full 0–8 ppm trace with a ×25 inset above 2 ppm, integrated regions shaded, plus six expansions: the three methyl singlets, the 1.33/1.43/1.64 ring envelope, the 3.262 doublet, the two dd's at 1.128 and 1.030, and the 7.265 trace line).

## Peak table

| δ (ppm) | range (ppm) | mult. | J (Hz) | integral (H) | note |
|---|---|---|---|---|---|
| 7.265 | 7.247–7.283 | s | – | 0.12 | trace impurity (1.5 Hz wide) |
| 3.262 | 3.233–3.291 | d | 1.8 | 0.74 | CH–O; 2-line fit beats 1-line 2.4× |
| 1.641 | 1.546–1.716 | m | ~2.2, 4.3, 8.8, 13.7 | 2.83 | dense 2nd-order envelope (≈3H) |
| 1.434 | 1.357–1.495 | m | ~4.1, 12.3 | 1.98 | overlapping multiplets (≈2H) |
| 1.331 | 1.311–1.355 | m | unresolved (6 Hz wide) | 0.70 | |
| 1.128 | 1.103–1.160 | dd | 10.2, 1.3 | 0.78 | clean 4-line pattern |
| 1.089 | 1.075–1.103 | s | – | 2.76 | CH₃ (1.7 Hz) |
| 1.069 | 1.057–1.075 | m | unresolved | 0.27 | partly buried under 1.089 s |
| 1.027 | 1.007–1.057 | dd | 9.6, 1.8 | 0.80 | intensities skewed by overlap |
| 0.991 | 0.975–1.007 | s | – | 3.30 | CH₃ (1.9 Hz); ~10 % high → likely a buried proton underneath |
| 0.965 | 0.879–0.975 | m | unresolved | 0.58 | broad, partly buried between the two CH₃ singlets |
| 0.863 | 0.847–0.878 | s | – | 2.94 | CH₃ (2.0 Hz) |
| 0.000 | −0.019–0.021 | s | – | 0.12 | internal reference |

**Notes / caveats**
- ¹³C satellites are clearly visible at ±62 Hz (¹J_CH ≈ 124 Hz, 0.55 % each) on all three methyls — e.g. 1.212/0.964, 1.116/0.866, 0.988/0.735 ppm. They fall inside the 0.965 and 1.027 windows, but contribute only ~0.015 H each.
- Also present at <0.5 % height (not tabulated): 3.41, 3.12, 2.98, 1.254 ppm.
- The two dense envelopes at 1.36–1.50 and 1.55–1.72 are genuinely second-order/overlapped; the spacings listed are *apparent* splittings, not clean J's.
- Residual baseline roll under the very intense methyl region gives ~±8 % uncertainty on the broad multiplet integrals; the 0.27 H and 0.58 H entries sit on the flanks of 10⁷-intensity singlets and should be treated as lower limits.
- Pattern-wise this looks like a bicyclic terpenoid-type alcohol: 3 quaternary CH₃ singlets (9H), one CH–O at 3.26 with only a small (1.8 Hz) W-type coupling, an essentially isolated CH₂ appearing as two dd with J_gem ≈ 10 Hz, plus ~5–6 further ring CH/CH₂ protons (total ≈ 9 + 8 H). I'm not asserting an ID from one 1D.

```json
{"peaks": [{"shift": 7.265, "range": [7.247, 7.283], "mult": "s", "J": [], "integral": 0.12}, {"shift": 3.262, "range": [3.233, 3.291], "mult": "d", "J": [1.8], "integral": 0.74}, {"shift": 1.641, "range": [1.546, 1.716], "mult": "m", "J": [], "integral": 2.83}, {"shift": 1.434, "range": [1.357, 1.495], "mult": "m", "J": [], "integral": 1.98}, {"shift": 1.331, "range": [1.311, 1.355], "mult": "m", "J": [], "integral": 0.7}, {"shift": 1.128, "range": [1.103, 1.16], "mult": "dd", "J": [10.2, 1.3], "integral": 0.78}, {"shift": 1.089, "range": [1.075, 1.103], "mult": "s", "J": [], "integral": 2.76}, {"shift": 1.069, "range": [1.057, 1.075], "mult": "m", "J": [], "integral": 0.27}, {"shift": 1.027, "range": [1.007, 1.057], "mult": "dd", "J": [9.6, 1.8], "integral": 0.8}, {"shift": 0.991, "range": [0.975, 1.007], "mult": "s", "J": [], "integral": 3.3}, {"shift": 0.965, "range": [0.879, 0.975], "mult": "m", "J": [], "integral": 0.58}, {"shift": 0.863, "range": [0.847, 0.878], "mult": "s", "J": [], "integral": 2.94}, {"shift": 0.0, "range": [-0.019, 0.021], "mult": "s", "J": [], "integral": 0.12}]}
```