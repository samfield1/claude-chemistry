## Processing

| step | what I did |
|---|---|
| read | `fid` + `acqus`: TD 32768 (16 384 complex), SW 7002.8 Hz, SF 499.8423 MHz, `zgpr` (water presat), D₂O, NS 4, 300 K |
| digital filter | removed Bruker group delay (DECIM 24 / DSPFVS 12) |
| window / FT | exponential LB = 0.5 Hz, zero-fill 16k → 64k, complex FT, first point ×0.5 |
| phase | PH0 = **+53.6°**, PH1 = **−54.7°** — obtained from the first‑moment (lineshape symmetry) condition on three isolated lines (7.58, 4.34, 0.00 ppm) and a linear fit vs. frequency; residual phase error < 2° everywhere. Peak heights are 99–100 % of the magnitude spectrum ⇒ essentially pure absorption |
| baseline | 5th‑order polynomial fitted (3σ‑trimmed) to the signal‑free regions; residual baseline offset ±500 vs. noise σ ≈ 560 ⇒ flat to within the noise |
| referencing | DSS Si(CH₃)₃ set to 0.000 ppm (axis shifted +0.111 ppm). The DSS CH₂ pattern (2.913 / 1.759 / 0.626) confirms the calibration |

**Spectrum:** saved as `spectrum.png` (full plot, ×60 vertical zoom, and three expansions: the 7.58 line, the 4.34 line, the DSS multiplets).

Things I identified but **excluded** from integration (artefacts, not independent signals):
* ¹³C satellites: ±91 Hz on the 7.577 line (¹J_CH = 182 Hz) and ±73 Hz on the 4.343 line (¹J_CH = 146 Hz);
* spinning sidebands at ±25 Hz on both strong lines (rotor 20–25 Hz);
* broad "feet" on every line (~0.2–0.5 % of height at 20–100 Hz off-resonance) — instrumental lineshape of this ¹³C‑detect TXO probe, not real signal.

## Peak table

| δ (ppm) | range (ppm) | mult | J (Hz) | integral | assignment |
|---|---|---|---|---|---|
| 8.450 | 8.47–8.43 | s | – | 0.004 | formate (impurity) |
| 7.817 | 7.830–7.805 | s | – | 0.006 | impurity |
| 7.710 | 7.722–7.697 | s | – | 0.009 | impurity |
| 7.646 | 7.660–7.637 | s | – | 0.018 | impurity |
| **7.577** | 7.637–7.517 | **s** | – | **1.00** | analyte (≡1 H, reference) |
| 5.407 | 5.422–5.392 | s | – | 0.012 | impurity |
| 5.231 | 5.246–5.216 | s | – | 0.012 | impurity |
| 5.124 | 5.140–5.108 | s | – | 0.005 | impurity |
| 4.704 | 4.790–4.620 | br s | – | (0.38) | HDO, presaturated → not quantitative |
| **4.343** | 4.403–4.283 | **s** | – | **3.40** | analyte (≈3 H) |
| 2.913 | 2.945–2.880 | t | 7.95 | 0.026 | DSS CH₂ (2 H) |
| 1.759 | 1.805–1.715 | p (quintet) | 8.3 | 0.025 | DSS CH₂ (2 H) |
| 0.626 | 0.670–0.583 | t | 8.5 | 0.027 | DSS CH₂ (2 H) |
| 0.000 | 0.045–(−0.045) | s | – | 0.093 | DSS Si(CH₃)₃ (9 H) |

Notes on the numbers:
* The analyte gives only **two singlets, 7.577 and 4.343 ppm, ratio 1 : 3.40** (stable at 3.39–3.40 for integration half‑widths of 0.04–0.075 ppm), i.e. almost certainly **1 H : 3 H**.
* Integrals are *not* T₁‑corrected: with D1 = 1 s + AQ 2.3 s the DSS 9H:2H ratio comes out 3.5 instead of 4.5, so slowly relaxing singlets (the aromatic CH) are somewhat under‑integrated — which is consistent with the 3.40 instead of 3.00.
* Everything between 0.004 and 0.02 relative is a genuine 0.5–2 % impurity line (checked against the strong lines' satellite/sideband/foot pattern), all unresolved singlets at this S/N.

```json
{"peaks": [{"shift": 8.450, "range": [8.43, 8.47], "mult": "s", "J": [], "integral": 0.004}, {"shift": 7.817, "range": [7.805, 7.830], "mult": "s", "J": [], "integral": 0.006}, {"shift": 7.710, "range": [7.697, 7.722], "mult": "s", "J": [], "integral": 0.009}, {"shift": 7.646, "range": [7.637, 7.660], "mult": "s", "J": [], "integral": 0.018}, {"shift": 7.577, "range": [7.517, 7.637], "mult": "s", "J": [], "integral": 1.00}, {"shift": 5.407, "range": [5.392, 5.422], "mult": "s", "J": [], "integral": 0.012}, {"shift": 5.231, "range": [5.216, 5.246], "mult": "s", "J": [], "integral": 0.012}, {"shift": 5.124, "range": [5.108, 5.140], "mult": "s", "J": [], "integral": 0.005}, {"shift": 4.704, "range": [4.620, 4.790], "mult": "br s", "J": [], "integral": 0.378}, {"shift": 4.343, "range": [4.283, 4.403], "mult": "s", "J": [], "integral": 3.40}, {"shift": 2.913, "range": [2.880, 2.945], "mult": "t", "J": [7.95], "integral": 0.026}, {"shift": 1.759, "range": [1.715, 1.805], "mult": "p", "J": [8.3], "integral": 0.025}, {"shift": 0.626, "range": [0.583, 0.670], "mult": "t", "J": [8.5], "integral": 0.027}, {"shift": 0.000, "range": [-0.045, 0.045], "mult": "s", "J": [], "integral": 0.093}]}
```