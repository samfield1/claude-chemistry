## Processing

From `acqus`: 1H, 500 MHz (SFO1 = 499.8423 MHz), SW = 7002.8 Hz, TD = 32768 (16384 complex), `zgpr` (water presat), D2O, NS = 4, D1 = 1 s.

Pipeline (nmrglue):
1. Read FID, **remove Bruker digital-filter group delay** (DECIM 24 / DSPFVS 12).
2. Apodize: exponential, LB = 0.3 Hz (minimal, to keep resolution).
3. Zero-fill to 64 k, complex FT, reverse.
4. **Phase**: phase of the complex integral of 4 strong, well-separated peaks → linear fit → **p0 = +66.3°, p1 = −90.0°** (auto "acme" gave a similar but slightly worse result, so I used the peak-phase fit).
5. **Baseline**: node-based polynomial corrector (window 25 pts) — baseline is flat to ±750 (= noise σ) over 0–10 ppm.
6. **Referencing**: no `procs`/SR available, so referenced on the internal **DSS Si(CH₃)₃ singlet = 0.000 ppm** (it sat at −0.1115 ppm on the raw carrier axis; the DSS CH₂ multiplets at 0.62/1.76/2.91 confirm it). Residual HDO then falls at 4.74 ppm, as expected.

**Spectrum: `spectrum.png`** (full view with the integrated regions shaded, plus insets of the two aromatic multiplets, the 3.81 singlet and the suppressed HDO).

## Peaks

Analyte = 3 signals: an AA′BB′ pair (each half: strong outer lines 8.7 Hz apart plus the 2.1/3.0 Hz second-order inner lines — a classic *para*-disubstituted ring) and one sharp singlet (FWHM 1.9 Hz). ¹³C satellites confirm the assignments: 7.266 (¹J_CH = 159 Hz), 6.907 (164 Hz), 3.814 (137 Hz, an O/N-CH₃), each 0.55 % of the parent line.

| δ (ppm) | region (ppm) | mult | J (Hz) | integral | nominal | assignment |
|---|---|---|---|---|---|---|
| 7.266 | 7.36–7.19 | d (AA′BB′) | 8.75 | 2.11 | 2H | Ar-H |
| 6.907 | 6.99–6.83 | d (AA′BB′) | 8.65 | 1.89 | 2H | Ar-H |
| 4.736 | 4.95–4.55 | br s | – | 0.19 | – | residual HDO (presaturated) |
| 3.814 | 3.90–3.74 | s | – | 2.83 | 3H | O-CH₃ |
| 2.913 | 2.96–2.85 | m | – | 0.03 | 2H* | DSS |
| 1.757 | 1.84–1.69 | m | – | 0.03 | 2H* | DSS |
| 0.617 | 0.70–0.54 | m | – | 0.02 | 2H* | DSS |
| 0.000 | 0.08–−0.08 | s | – | 0.11 | 9H* | DSS (reference) |

Integrals are normalized so the two aromatic multiplets sum to 4.00 H. *DSS rows are on the same absolute scale, hence small (DSS is ~80× more dilute than the analyte); within DSS itself they integrate correctly 2:2:2:9.

Notes: the analyte is 2H : 2H : 3H (measured 2.11 : 1.89 : 2.83). The ~10 % imbalance between the two aromatic halves is a relaxation artifact — D1 = 1 s with presaturation, so the data are only semi-quantitative. Nothing else is above 6σ anywhere else in the spectrum (everything at 7.43/7.11/7.07/6.75 is a ¹³C satellite). The pattern (4 ring H as AA′BB′ + one OCH₃, no other CH) is that of a 4-substituted anisole/methoxyphenol-type metabolite.

```json
{"peaks": [{"shift": 7.266, "range": [7.36, 7.19], "mult": "d (AA'BB')", "J": [8.75], "integral": 2.11}, {"shift": 6.907, "range": [6.99, 6.83], "mult": "d (AA'BB')", "J": [8.65], "integral": 1.89}, {"shift": 4.736, "range": [4.95, 4.55], "mult": "br s", "J": [], "integral": 0.19}, {"shift": 3.814, "range": [3.90, 3.74], "mult": "s", "J": [], "integral": 2.83}, {"shift": 2.913, "range": [2.96, 2.85], "mult": "m", "J": [], "integral": 0.03}, {"shift": 1.757, "range": [1.84, 1.69], "mult": "m", "J": [], "integral": 0.03}, {"shift": 0.617, "range": [0.70, 0.54], "mult": "m", "J": [], "integral": 0.02}, {"shift": 0.0, "range": [0.08, -0.08], "mult": "s", "J": [], "integral": 0.11}]}
```