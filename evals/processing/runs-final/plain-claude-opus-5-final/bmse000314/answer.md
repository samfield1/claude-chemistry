## Processing

| step | what I did |
|---|---|
| read | Bruker `fid` + `acqus`: TD 32768 (16384 complex), SW 7002.8 Hz (14.01 ppm), SFO1 499.8423 MHz, zgpr (presat), D₂O, NS 4 |
| digital filter | group delay from DSPFVS 12 / DECIM 24 → 70.167 pts, removed as an exact linear phase ramp in the frequency domain (no points thrown away) |
| window / ZF | exponential, LB = 0.5 Hz; zero-fill 16 k → 64 k (0.107 Hz/pt) |
| FT | complex FT, Bruker ordering (high ppm left) |
| phase | automatic entropy/negative-area minimisation → **PH0 = −37.6°, PH1 = −19.9°** (residual after the group-delay ramp). Check: all multiplet centres come out with ~0° dispersive component |
| baseline | signal regions auto-masked (+ water 4.35–5.10 excluded), smooth Whittaker (λ-penalised) baseline fitted through the signal-free points and subtracted → signal-free regions now mean ≈ 0, rms 574 (SNR ≈ 14 000 on the tallest line) |
| referencing | internal **DSS**: its 9H singlet set to 0.000 ppm (shift of +0.097 ppm applied). Self-consistency check: DSS CH₂'s then fall at 0.643/0.626/0.609, 1.756, 2.907 ppm = literature 0.63 / 1.76 / 2.91 ✔ |
| line width | 1.07 Hz FWHM on the DSS singlet (good resolution, multiplets first-order-resolvable) |

**Plots written to the work dir:** `spectrum.png` (full spectrum + 0.95–1.70, 2.08–2.26, 3.70–3.96 and DSS zooms, integrated regions shaded with integral values) and `multiplets.png` (the three resolved multiplets at expanded scale).

What you see: a huge CH₃ doublet at 1.10, two dense 4H envelopes at 1.18–1.44 and 1.44–1.63, a clean 1:2:1 triplet at 2.17, and two 1H multiplets at 3.78/3.89; nothing between 2.25–3.70 or above 3.95 except the presaturated HDO (4.70, excluded) and the DSS lines. Weak satellites flanking the big peaks at ±~63 Hz are ¹³C satellites (~0.5 %).

## Peak table

Integrals are region integrals normalised to the 1.10 ppm CH₃ doublet = 3.00 (analyte scale). Accuracy ±5 %; the 3.78/3.89 values read ~0.88 instead of 1.00 because their Lorentzian tails are clipped by the narrow windows (water foot nearby).

| # | δ (ppm) | region (ppm) | mult | J (Hz) | integral | note |
|---|---|---|---|---|---|---|
| 1 | 0.000 | −0.05 – 0.05 | s | – | 0.038 (≡ 9H DSS) | DSS reference |
| 2 | 0.643 | 0.565 – 0.695 | m (≈t, 2nd order) | ~8.7 | 0.009 | DSS CH₂ |
| 3 | **1.100** | 1.025 – 1.175 | **d** | 6.5 | **3.00** | CH₃–CH |
| 4 | **1.327** | 1.175 – 1.440 | **m** (complex, ~7 Hz spacings) | – | **4.14** | CH₂ envelope |
| 5 | **1.531** | 1.440 – 1.635 | **m** (complex, ~7 Hz spacings) | – | **4.04** | CH₂ envelope |
| 6 | 1.756 | 1.700 – 1.810 | quint | 8.2 | 0.014 | DSS CH₂ |
| 7 | 1.946 | 1.928 – 1.962 | s | – | 0.020 | trace impurity (acetate-like) |
| 8 | **2.169** | 2.095 – 2.245 | **t** | 7.4 | **1.96** | CH₂ next to C=O |
| 9 | 2.907 | 2.835 – 2.985 | t | 7.9 | 0.012 | DSS CH₂ |
| 10 | **3.781** | 3.725 – 3.828 | **q** (1:3:3:1, roofed) | 7.2 | **0.89** | CH–O/N |
| 11 | **3.892** | 3.835 – 3.950 | **quint** (1:4:6:4:1) | 6.9 | **0.87** | CH–O/N |

(HDO at ~4.70 ppm is presaturated and phase/baseline-distorted – masked, not integrated.)

The analyte stoichiometry is clearly **3 : 4 : 4 : 2 : 1 : 1 = 15 H** (CH₃ d, two 4H envelopes, a 2H triplet α to a carbonyl, and two 1H methines at 3.78/3.89); the analyte is ~235× more concentrated than the DSS standard. I'd not assign a structure from this 1D alone — a COSY/HSQC would be needed to connect the 1.2–1.6 envelopes.

```json
{"peaks": [
  {"shift": 0.000, "range": [-0.05, 0.05], "mult": "s", "J": [], "integral": 0.038},
  {"shift": 0.643, "range": [0.565, 0.695], "mult": "m", "J": [], "integral": 0.009},
  {"shift": 1.100, "range": [1.025, 1.175], "mult": "d", "J": [6.5], "integral": 3.00},
  {"shift": 1.327, "range": [1.175, 1.440], "mult": "m", "J": [], "integral": 4.14},
  {"shift": 1.531, "range": [1.440, 1.635], "mult": "m", "J": [], "integral": 4.04},
  {"shift": 1.756, "range": [1.700, 1.810], "mult": "quint", "J": [8.2], "integral": 0.014},
  {"shift": 1.946, "range": [1.928, 1.962], "mult": "s", "J": [], "integral": 0.020},
  {"shift": 2.169, "range": [2.095, 2.245], "mult": "t", "J": [7.4], "integral": 1.96},
  {"shift": 2.907, "range": [2.835, 2.985], "mult": "t", "J": [7.9], "integral": 0.012},
  {"shift": 3.781, "range": [3.725, 3.828], "mult": "q", "J": [7.2], "integral": 0.89},
  {"shift": 3.892, "range": [3.835, 3.950], "mult": "quint", "J": [6.9], "integral": 0.87}
]}
```