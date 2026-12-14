## Processing

Everything below was done with nmrglue on the raw `fid` + `acqus` (no `procs`/`pdata` existed, so all processing parameters were derived from the data).

**Acquisition:** `zg`, 400.131880611 MHz, D₂O, 306 K, TD = 32768 (16 k complex), SW = 12.015 ppm (4807.7 Hz), NS = 1, carrier O1 = 1880.6 Hz (= 4.700 ppm, i.e. sitting on the water line).

| step | what I did |
|---|---|
| digital filter | removed Bruker group delay (DSPFVS 12 / DECIM 32 → GRPDLY 72.125) |
| solvent | HDO is exactly on resonance and ~3.8·10⁶ tall (≈1800× the next line); a time‑domain Gaussian convolution filter (w = 32) removes it and, importantly, its dispersive wings that otherwise swamp the baseline |
| window | exponential, LB = 0.3 Hz (FWHM of sharpest line = 1.25 Hz, so negligible broadening) |
| zero-fill / FT | 16 k → 64 k, complex FT |
| phase | automatic: PHC0 = −35.4°, PHC1 = −22.9°, obtained by minimising the antisymmetric (dispersive) component of the two isolated lines (7.6 and 0.0 ppm) |
| baseline | rolling-median (0.22 ppm) + Gaussian smoothing, subtracted; removes the DC offset and the broad residual-water/modulation humps. Residual rms noise = 140 (S/N of the main line = 1800) |
| referencing | the 0‑ppm standard line is at −0.1264 ppm on the carrier-based axis → SR = +0.1264 ppm. Proof it really is **DSS**: after that shift its three CH₂ multiplets fall at 0.602 / 1.740 / 2.939 ppm (lit. 0.63 / 1.76 / 2.91). HDO then sits at 4.84 ppm. |

**Figures written to the working directory:** `spectrum.png` (full spectrum + ×100 and ×1000 insets) and `processing.png` (FID → phased spectrum with fitted baseline → baseline-corrected).

## What's in the spectrum

Only **one** analyte resonance: a sharp singlet at 7.599 ppm (FWHM 1.25 Hz). Its ¹³C satellites are clearly visible at 7.8414 / 7.3504 ppm → **¹J(CH) = 196.5 Hz**, 0.55 %/0.6 % of the parent line, symmetric about it. So the analyte contributes a single non-exchangeable C–H (a formyl- or azole-type CH, judging by that very large ¹J); everything else it carries must be exchangeable in D₂O. I checked the whole 1–11 ppm range (and modelled/subtracted the water line in an unsuppressed transform to look under 4.0–5.5 ppm): there is nothing else above ~3σ. The analyte : DSS per-proton integral ratio is 221, consistent with a ~100 mM compound + 0.5 mM DSS (the usual BMRB metabolomics standard recipe).

## Peak table

| δ (ppm) | integrated region (ppm) | mult | J (Hz) | integral (CH = 1.00) | = H, with DSS CH₃ ≡ 9H | assignment |
|---|---|---|---|---|---|---|
| **7.599** | 7.525 – 7.675 | s | – | **1.000** | 221 | analyte C–H (1H) |
| 2.939 | 2.880 – 3.000 | m (t, ≈8) | – | 0.0150 | 3.3 ± 0.2 | DSS CH₂–SO₃⁻ (2H) |
| 1.740 | 1.690 – 1.830 | m | – | 0.0100 | 2.2 ± 0.2 | DSS CH₂ (2H) |
| 0.602 | 0.560 – 0.700 | m | – | 0.0067 | 1.5 ± 0.2 | DSS CH₂–Si (2H) |
| 0.000 | −0.060 – 0.062 | s | – | 0.0408 | 9.00 (ref) | DSS Si(CH₃)₃ (9H) |

Notes / caveats
- The three DSS CH₂ multiplets are only S/N 3–5, so their multiplicities are unresolvable (reported as `m`) and their integrals (nominally 2H each) carry a systematic baseline error of ±0.5–1 H; no J values are quotable for them.
- Not integrated, hence excluded from the table/JSON: **HDO** at ~4.84 ppm (suppressed; 4.45–5.15 ppm is a blanked notch), and the analyte's **¹³C satellites** at 7.8414 and 7.3504 ppm (d, ¹J = 196.5 Hz, 0.0066 and 0.0011 of the parent — part of the 7.599 isotopomer, not separate resonances).

```json
{"peaks": [{"shift": 7.599, "range": [7.525, 7.675], "mult": "s", "J": [], "integral": 1.0}, {"shift": 2.939, "range": [2.880, 3.000], "mult": "m", "J": [], "integral": 0.015}, {"shift": 1.740, "range": [1.690, 1.830], "mult": "m", "J": [], "integral": 0.010}, {"shift": 0.602, "range": [0.560, 0.700], "mult": "m", "J": [], "integral": 0.0067}, {"shift": 0.000, "range": [-0.060, 0.062], "mult": "s", "J": [], "integral": 0.0408}]}
```