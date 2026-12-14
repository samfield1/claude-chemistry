## Processing

**Acquisition (from `acqus`)**: Bruker, `zg`, 400.13 MHz, D₂O, 1 scan, TD = 32768 (16384 complex), SW = 4807.7 Hz (12.015 ppm), SFO1 = 400.131881 MHz, no solvent suppression → huge HDO line.

**Pipeline**

| step | what I did |
|---|---|
| digital filter | GRPDLY = 72.125 (DSPFVS 12 / DECIM 32) removed as an *exact fractional* circular left-shift (FT→phase ramp→IFT). nmrglue's default truncating version left a large oscillating pedestal under the solvent line, so I avoided it. |
| window / zero-fill | EM, LB = 0.5 Hz; zero-filled 16 k → 64 k (0.073 Hz/pt); first point halved |
| FT | complex FT, reversed |
| phase | PHC0 = −35.9°, PHC1 = −77.7°. Found by minimising the antisymmetric component of 8 isolated multiplets (checked: residual phase of every multiplet < 7°) |
| referencing | internal TMS of the DSS standard set to 0.000 ppm (SR = −44.0 Hz = −0.110 ppm vs. default). HDO then falls at 4.81 ppm ✓ |
| baseline | residual HDO line + its broad pedestal fitted as a sum of Lorentzians and subtracted, then a penalised-spline (Whittaker/ALS) baseline through signal-free points. Blank regions are now flat to ±0.1 % of the tallest analyte peak (σ ≈ 120) |
| peaks / integrals | peak-pick > 6σ; integration over defined regions with a local linear baseline; normalised to the CH₃ signal = 3.00 H |

**Spectrum** → `spectrum.png` (full trace, ×30 vertical expansion with integral regions shaded, and a zoom strip of every multiplet).

The compound is clearly **thymidine (2′-deoxythymidine)** — 11 non-exchangeable H, and the integrals come out 1:1:1:1:1:1:2:3.

## Peak table

| δ (ppm) | region (ppm) | mult. | J (Hz) | integral (H) | assignment |
|---|---|---|---|---|---|
| 7.646 | 7.600–7.690 | d | 1.2 | 1.02 | H6 |
| 6.286 | 6.230–6.340 | t (dd) | 6.8, 6.8 | 1.01 | H1′ |
| 4.466 | 4.415–4.515 | ddd | 5.6, 5.1, 4.0 | 0.94 | H3′ |
| 4.019 | 3.973–4.063 | ddd | 5.0, 4.0, 3.5 | 0.96 | H4′ |
| 3.839 | 3.800–3.875 | dd (AB) | 12.5, 3.6 | 1.03 | H5′ |
| 3.760 | 3.715–3.800 | dd (AB) | 12.5, 5.1 | 0.84 | H5″ |
| 2.369 | 2.326–2.412 | m | – | 1.99 | H2′ + H2″ |
| 1.888 | 1.858–1.918 | d | 1.2 | 3.00 | 5‑CH₃ |
| 0.000 | −0.025–0.025 | s | – | 0.06 | DSS/TMS reference |

Notes: the 3.84/3.76 pair is the AB part of an ABX system (Δν = 31 Hz vs J_gem = 12.5 Hz), so it shows strong roofing and the 3.800 ppm split between them is somewhat arbitrary — together they integrate to 1.87 ≈ 2 H. H2′/H2″ are almost isochronous, so no first-order J is extractable (a 2H "m"/pseudo-quintet). Small lines at 2.047 and 1.728 ppm are the ¹³C satellites of the CH₃ group (¹J_CH = 129.6 Hz, 0.55 % each) and are excluded. H3′/H4′ integrals are ~5 % low because they sit on the residual HDO tail (single scan, no water suppression).

```json
{"peaks": [{"shift": 7.646, "range": [7.600, 7.690], "mult": "d", "J": [1.2], "integral": 1.02}, {"shift": 6.286, "range": [6.230, 6.340], "mult": "t", "J": [6.8], "integral": 1.01}, {"shift": 4.466, "range": [4.415, 4.515], "mult": "ddd", "J": [5.6, 5.1, 4.0], "integral": 0.94}, {"shift": 4.019, "range": [3.973, 4.063], "mult": "ddd", "J": [5.0, 4.0, 3.5], "integral": 0.96}, {"shift": 3.839, "range": [3.800, 3.875], "mult": "dd", "J": [12.5, 3.6], "integral": 1.03}, {"shift": 3.760, "range": [3.715, 3.800], "mult": "dd", "J": [12.5, 5.1], "integral": 0.84}, {"shift": 2.369, "range": [2.326, 2.412], "mult": "m", "J": [], "integral": 1.99}, {"shift": 1.888, "range": [1.858, 1.918], "mult": "d", "J": [1.2], "integral": 3.00}, {"shift": 0.000, "range": [-0.025, 0.025], "mult": "s", "J": [], "integral": 0.06}]}
```