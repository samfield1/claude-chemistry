## Processing (what I did)

| step | setting |
|---|---|
| read | Bruker `fid`, TD=32768 (16384 complex), SW=7002.8 Hz (14.01 ppm), SFO1=499.8423 MHz, D₂O, `zgpr` (presat), NS=4 |
| digital filter | group delay removed (`remove_digital_filter`, DECIM 24 / DSPFVS 12) |
| apodization | exponential, LB = 0.3 Hz (minimal, to keep 2 Hz couplings) |
| zero-fill | 16384 → 65536 (0.107 Hz/pt) |
| FT | complex FT + reverse |
| phase | ph0 = +48.5°, ph1 = −52.4° (fit by minimizing dispersive asymmetry + negative lobes on 5 isolated peaks; ACME agreed) |
| baseline | peak-masked (6σ, dilated) piecewise-median + smoothing → residual baseline flat to <50 of 757 noise units across 11.4→−1.5 ppm |
| referencing | internal **DSS** TMS singlet set to 0.000 ppm (+0.1015 ppm shift); DSS's other multiplets then fall at 0.629/1.757/2.908 — confirms the calibration |

**Spectrum:** saved as `spectrum.png` (full spectrum + 7 zoom panels with the integral regions shaded). Text overview:

```
   δ 10.0 ---------->  -0.5   (sqrt intensity)
                                                                   |            <- 3.89 (OCH3)
                                                                   |
                                                                   |
                                                                   |
                                                                   |
                                                                   |                                       |
        |                  |   |   |                               |                                       |
        |                  |   ||  | ||                  |         |                                       |  <- DSS 0.00
        |                  |   ||  | ||                  ||       ||                                       |
        |                  |   ||  | ||                  ||       ||
        |                  |   ||  | ||                  |||      ||         |          |            |     |
        ||                 |   || || |||                ||||     ||||        |          ||           |    ||
   --------------------------------------------------------------------------------------------------------
   10        9         8          7         6          5         4          3         2          1         0
            CHO           aromatic/vinyl              HDO (presat)  OCH3        DSS CH2's
```
The 4.60–4.95 ppm block is residual HDO/presaturation artefact and was excluded from integration (a small 12 Hz-split artefact pair at 4.63 sits on its wing).

## Peak table

Integrals normalized so that the **total analyte signal = 9 H** (6 CH + OCH₃).

| # | δ (ppm) | range (ppm) | mult | J (Hz) | integral | assignment (tentative) |
|---|---|---|---|---|---|---|
| 1 | 9.457 | 9.395–9.515 | d | 8.2 | 0.90 (1H) | CHO |
| 2 | 7.669 | 7.605–7.735 | d | 15.6 | 1.06 (1H) | ArCH= (trans) |
| 3 | 7.296 | 7.272–7.332 | d | 1.9 | 1.04 (1H) | H-2 (meta only) |
| 4 | 7.241 | 7.196–7.272 | dd | 8.3, 2.0 | 1.03 (1H) | H-6 |
| 5 | 6.928 | 6.880–6.975 | d | 8.2 | 0.81 (1H) | H-5 |
| 6 | 6.677 | 6.615–6.740 | dd | 15.6, 8.2 | 0.97 (1H) | =CH–CHO |
| 7 | 3.886 | 3.810–3.962 | s | – | 3.19 (3H) | OCH₃ |
| R1 | 2.908 | 2.860–2.960 | m | – | 0.17 | DSS (reference) |
| R2 | 1.757 | 1.690–1.830 | m | – | 0.19 | DSS |
| R3 | 0.629 | 0.580–0.680 | m | – | 0.17 | DSS |
| R4 | 0.000 | −0.060–0.060 | s | – | 0.63 (9H) | DSS Si(CH₃)₃ |

Notes
- J's are self-consistent across partners: 15.64/15.62 Hz (trans alkene), 8.16/8.18 Hz (CHO↔Hα), 8.22/8.25 and 1.94/1.97 Hz (ring 1,2,4-pattern). Line positions parabola-interpolated; J uncertainty ≈ ±0.15 Hz.
- Integral accuracy is ~±10%: recycle time is only AQ 2.34 s + D1 1 s, so the slow-relaxing aromatic/aldehyde CH's are slightly saturated relative to OCH₃ (hence 0.81–1.06 instead of exactly 1.00, and 3.19 for 3H). ¹³C satellites of OCH₃ (±72 Hz, at 4.03/3.74) were kept out of its integral.
- The pattern (CHO d 8.2 / alkene d 15.6 + dd 15.6, 8.2 / guaiacyl ABX 8.2, 2.0 / 3H OCH₃ singlet) is that of a **coniferaldehyde-type (4-hydroxy-3-methoxycinnamaldehyde)** molecule — ID is inference from the spectrum, not from the metadata.

```json
{"peaks": [{"shift": 9.457, "range": [9.395, 9.515], "mult": "d", "J": [8.2], "integral": 0.90}, {"shift": 7.669, "range": [7.605, 7.735], "mult": "d", "J": [15.6], "integral": 1.06}, {"shift": 7.296, "range": [7.272, 7.332], "mult": "d", "J": [1.9], "integral": 1.04}, {"shift": 7.241, "range": [7.196, 7.272], "mult": "dd", "J": [8.3, 2.0], "integral": 1.03}, {"shift": 6.928, "range": [6.880, 6.975], "mult": "d", "J": [8.2], "integral": 0.81}, {"shift": 6.677, "range": [6.615, 6.740], "mult": "dd", "J": [15.6, 8.2], "integral": 0.97}, {"shift": 3.886, "range": [3.810, 3.962], "mult": "s", "J": [], "integral": 3.19}, {"shift": 2.908, "range": [2.860, 2.960], "mult": "m", "J": [], "integral": 0.17}, {"shift": 1.757, "range": [1.690, 1.830], "mult": "m", "J": [], "integral": 0.19}, {"shift": 0.629, "range": [0.580, 0.680], "mult": "m", "J": [], "integral": 0.17}, {"shift": 0.000, "range": [-0.060, 0.060], "mult": "s", "J": [], "integral": 0.63}]}
```