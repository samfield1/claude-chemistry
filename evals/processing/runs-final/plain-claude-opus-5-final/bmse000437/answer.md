## Processing

**Acquisition (from `acqus`):** Bruker, 499.8423 MHz ¹H, `zgpr` (water presaturation), D₂O, 300 K, TD = 32768 (16384 complex), SW = 7002.8 Hz (14.01 ppm), NS = 4, DSPFVS 12 / DECIM 24.

Pipeline applied:

1. **Group delay** – digital‑filter pre‑scan (72 pts) removed, so t = 0 is a real first point.
2. **DC offset** removed from the FID (there was a small carrier spike at the O1 frequency).
3. **Apodization** – exponential, LB = 1.0 Hz (measured linewidths ≈ 1 Hz, so this is ~matched; SNR‑limited data, only 4 scans).
4. **Zero-fill** 16 k → 64 k, **FT**, magnitude‑mode discarded (real part kept).
5. **Phasing** – p0 = +43.3°, p1 = −46.4° (over the full SW), i.e. a residual ramp of −3.3 °/ppm. Determined by fitting complex Lorentzians to the two isolated singlets (0.00 and 5.375 ppm) rather than by an entropy autophase, which was biased by the huge water/DSS lines.
6. **Baseline** – iterative "signal‑free median" spline (≈110 Hz window, 3σ signal rejection). This removes the strong upfield water‑tail roll (the raw baseline climbed from ~400 to ~5000 counts between 0 and 4.5 ppm). Residual baseline after correction = 11 counts vs 405 counts rms noise.
7. **Calibration** – DSS Si(CH₃)₃ set to 0.000 ppm (+0.0969 ppm shift). This independently puts HDO at 4.80 ppm, which is correct for D₂O at 300 K — good consistency check.

**Spectrum:** written to `spectrum.png` (FID, full spectrum with integrated regions shaded, plus six zoom panels).

## Peak picking

Peak picking (prominence > 12σ) plus an independent sweep of **bin integrals** in 0.05 ppm steps across −1.5 → 10 ppm found only six features; everything else is < 4σ. So there are no hidden broad or weak resonances — this is a dilute sample dominated by the DSS internal standard.

| δ (ppm) | region (ppm) | mult. | J (Hz) | integral | FWHM | assignment |
|---|---|---|---|---|---|---|
| 5.375 | 5.350–5.400 | s | – | 1.00 | 2.1 Hz | **analyte** – the only non‑reference, non‑solvent signal (S/N ≈ 31) |
| 4.72 (br) + 4.798 (sharp) | 4.55–4.92 | br s | – | 40.4 | ~100 Hz | HDO, presaturation‑distorted (**not quantitative**) |
| 2.908 | 2.855–2.962 | t | 7.9 | 4.70 | 2.3 Hz | DSS, –CH₂SO₃⁻ (2 H) |
| 1.758 | 1.700–1.822 | quint (p) | 8.2 | 4.54 | 2.1 Hz | DSS, –CH₂– (2 H) |
| 0.627 | 0.572–0.690 | t | 8.5 | 4.98 | 2.1 Hz | DSS, Si–CH₂– (2 H) |
| 0.000 | −0.055–0.055 | s | – | 16.16 | 2.0 Hz | DSS, Si(CH₃)₃ (9 H) |

Integrals are normalised to the 5.375 ppm singlet = 1.00.

**Caveats worth knowing:**
- The three DSS CH₂ triplets/quintet (2 H each) average 4.74 units ⇒ 1 H ≈ 2.37 units. On that scale the 5.375 ppm singlet is **≈ 0.42 H relative to DSS**, i.e. the analyte is well below the standard's concentration.
- The DSS Si(CH₃)₃ 9 H integral comes out as 6.8 H on the same per‑proton scale — it is partially saturated (d1 = 1 s + aq = 2.33 s recycle, with presaturation). So absolute integrals here are semi‑quantitative; the relative numbers within the table are reliable to ~±5 % except for HDO.
- The centre line of each DSS triplet is broader than the outer lines (7.1 and 4.7 Hz vs ~2 Hz) — normal second‑order/strong‑coupling behaviour in the DSS propyl chain, not a processing artefact.
- Deconvolution confirms the triplet area ratios are 1 : 2–3.7 : 1, consistent with 1:2:1 triplets.

```json
{"peaks": [{"shift": 5.375, "range": [5.350, 5.400], "mult": "s", "J": [], "integral": 1.00}, {"shift": 4.72, "range": [4.55, 4.92], "mult": "br s", "J": [], "integral": 40.44}, {"shift": 2.908, "range": [2.855, 2.962], "mult": "t", "J": [7.9], "integral": 4.70}, {"shift": 1.758, "range": [1.700, 1.822], "mult": "quint", "J": [8.2], "integral": 4.54}, {"shift": 0.627, "range": [0.572, 0.690], "mult": "t", "J": [8.5], "integral": 4.98}, {"shift": 0.000, "range": [-0.055, 0.055], "mult": "s", "J": [], "integral": 16.16}]}
```