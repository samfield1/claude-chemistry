**Spectrum: `spectrum.png`** (full spectrum + zooms + a ×100 trace of the aromatic region)

## What I did

| step | details |
|---|---|
| read | Bruker `fid`, TD 32768 (16384 complex), SW_h 4807.7 Hz (12.02 ppm), SFO1 400.1319 MHz, 1 scan, D₂O, `zg` |
| digital filter | removed group delay (DECIM 32 / DSPFVS 12, 74 pts) |
| apodization / ZF | exponential LB = 0.3 Hz, zero-fill to 64 k (0.073 Hz/pt) |
| FT + phase | **p0 = −60.8°, p1 = +33.6°**. Auto-phasing (ACME) failed — the huge HDO line dominates the objective. Instead I fit complex Lorentzians to three isolated lines and found the phase is exactly linear in frequency (57.5°, 43.4°, 35.9° at 0.097/0.500/0.740 of the sweep), giving the p0/p1 above. Result: symmetric wings (8.7 % vs 10.9 % at ±2 Hz). |
| baseline | median-binned signal-free points + smoothing spline (removes the broad HDO foot that rolls the 0–4.6 ppm region); residual baseline 0.2 σ |
| referencing | **the sharp 1.1 Hz singlet near 0 ppm = DSS/TSP internal standard → set to 0.000** (SR = +0.137 ppm). `BF1` is a round 400.13 MHz, i.e. uncalibrated, and `procs`/SR isn't in the dataset. On the raw carrier axis the lines sit at 7.579 / 4.701 / −0.137; DSS referencing puts HDO at 4.84, which is normal. If you prefer HDO = 4.70, subtract 0.137 from every shift. |

## Peak table

| δ (ppm) | region (ppm) | mult | J (Hz) | integral | FWHM | assignment |
|---|---|---|---|---|---|---|
| 7.716 | 7.66 – 7.78 | s | – | **1.00** (1 H) | 1.32 Hz | analyte CH, S/N ≈ 1570 |
| 4.837 | 4.60 – 5.07 | s (br) | – | 44.0 | 1.39 Hz | HDO — solvent, not quantitative |
| 0.000 | −0.06 – 0.06 | s | – | 0.027 | 1.10 Hz | DSS CH₃ (reference) |

Notes:
- **This spectrum contains only one analyte resonance.** I scanned the whole 12 ppm at 6 σ prominence after baseline correction; nothing else is above noise (blank integrals of equal width scatter at ±0.006 of the analyte integral). So the analyte has a single non-exchangeable proton environment — everything else is NH/OH exchanged in D₂O.
- The 7.716 line is a clean singlet: no splitting, and its width (1.32 Hz) matches DSS (1.10) and HDO (1.39), so there's no unresolved J. No J values can be quoted anywhere in this spectrum.
- Weak lines at **7.451 and 7.976 ppm**, symmetric about the singlet with Δ = **210 Hz**, are its ¹³C satellites (¹J_CH ≈ 210 Hz, typical of an N=CH–N heteroaromatic CH). They integrate to 0.005 each ±0.006, i.e. consistent with the expected 1.1 % but at the detection limit — I left them out of the main integral.
- Caveat: anything resonating under the enormous HDO line (≈4.75–4.95) would be undetectable here, and with NS = 1 the sensitivity floor is ~0.5 % of the analyte peak.

```json
{"peaks": [{"shift": 7.716, "range": [7.66, 7.78], "mult": "s", "J": [], "integral": 1.0}, {"shift": 4.837, "range": [4.60, 5.07], "mult": "s", "J": [], "integral": 44.03}, {"shift": 0.0, "range": [-0.06, 0.06], "mult": "s", "J": [], "integral": 0.027}]}
```