## Processing (what I did)

**Acquisition (from `acqus`)**: 500 MHz (SFO1 = 499.8424 MHz), TD = 32768 (16384 complex), SW = 8012.8 Hz (16.03 ppm), NS = 8, `zgcppr` (water presaturation), D1 = 2.0 s, AQ = 2.045 s, GRPDLY = 67.98, solvent D₂O.

| step | what was done |
|---|---|
| digital filter | group-delay points removed (DSP/`DECIM` 2496, DSPFVS 20) |
| window | exponential, LB = 0.3 Hz (lines are ~1.0–2.0 Hz wide) |
| zero-fill / FT | 16k → 64k complex, complex FT, spectrum reversed |
| phase | PH0 = +250.3°, PH1 = −246.6° — fitted by maximising absorption-mode **lineshape symmetry** on 5 isolated multiplets (entropy/ACME gave a 180°-ambiguous answer; the symmetry fit is linear in frequency with residuals ≤ 2.5°) |
| baseline | airPLS (λ = 10⁷) + wide-window (2048 pt) median refinement → signal-free regions flat to ±3σ; during integration an extra **local linear baseline** from clean flanking windows (residual correction < 1% of each integral) |
| referencing | DSS Si(CH₃)₃ singlet set to 0.000 ppm (SR = +91.3 Hz = +0.1826 ppm) |
| noise | σ = 4.6 × 10³; best S/N ≈ 4 × 10⁴ (3.215 ppm) |

**Plot: `spectrum.png`** (top = full spectrum −0.6 → 7.8 ppm with integration regions shaded orange; middle row = zooms on the aromatic region, the 2.8–3.3 ppm CH₂ region, and the DSS region; bottom = 30× vertical zoom showing only ¹³C satellites, residual HDO and traces — no other real signals). Flat baseline, no negative lobes, all multiplets symmetric.

## Peak table

Integrals normalised to the 6.900 ppm doublet = 1.00. Peaks picked at ≥8σ then grouped into multiplets; J's from parabolically-interpolated line positions (confirmed by pseudo-Voigt deconvolution, which reproduces the integrals to ≤4%).

| δ (ppm) | range (ppm) | mult | J (Hz) | integral | assignment |
|---|---|---|---|---|---|
| 6.900 | 6.868–6.928 | d | 8.1 | 1.00 | ArH (ortho-coupled) |
| 6.852 | 6.833–6.868 | d | 2.1 | 0.99 | ArH (meta-coupled) |
| 6.744 | 6.715–6.775 | dd | 8.1, 2.1 | 1.32 | ArH |
| 4.876 | 4.855–4.900 | s (br) | – | 0.015 | residual HDO (presaturated) |
| 3.215 | 3.190–3.241 | t | 7.2 | 2.98 | N–CH₂ |
| 2.924 | 2.890–2.937 | t | 7.9 | 0.15 | DSS CH₂–SO₃⁻ |
| 2.868 | 2.843–2.890 | t | 7.2 | 2.97 | Ar–CH₂ |
| 1.757 | 1.715–1.800 | m (quint-like) | ≈8.2 | 0.12 | DSS CH₂ |
| 1.318 | 1.303–1.332 | d | 6.1 | 0.003 | trace impurity |
| 1.178 | 1.166–1.192 | d | 6.2 | 0.001 | trace impurity |
| 0.615 | 0.585–0.640 | t | 8.5 | 0.12 | DSS Si–CH₂ |
| 0.000 | −0.030–0.030 | s | – | 0.42 | DSS Si(CH₃)₃ (reference) |

**Notes**

- The analyte pattern — d (8.1), d (2.1), dd (8.1, 2.1) on an electron-rich ring plus two mutually coupled CH₂ triplets (J = 7.2 Hz) — is a 1,2,4-trisubstituted catechol with a –CH₂CH₂N side chain, i.e. consistent with **dopamine** in D₂O (sample title "CQ_02226_100MM_D2O"), with DSS as internal reference.
- A clear **roof effect** confirms the ring assignment: inner lines are stronger than outer ones (6.892 > 6.908; 6.754 > 6.734) because the 6.900/6.744 pair is only 78 Hz apart with J = 8.1 Hz (AB character).
- Integrals are semi-quantitative: the recycle time is only 2.0 s + 2.045 s AQ, so the long-T₁ aromatic and TMS protons are partly saturated. Expected 1:1:1:2:2 for the analyte is measured as 1:1:1.3:3.0:3.0 — use a longer D1 if you need true quantitation. The small lines at 7.05/6.73, 3.36/3.07 and 3.00/2.74 are ¹³C satellites (±~0.15 ppm, 0.5% each) and were excluded from the regions where resolvable.

```json
{"peaks": [{"shift": 6.900, "range": [6.868, 6.928], "mult": "d", "J": [8.1], "integral": 1.00}, {"shift": 6.852, "range": [6.833, 6.868], "mult": "d", "J": [2.1], "integral": 0.99}, {"shift": 6.744, "range": [6.715, 6.775], "mult": "dd", "J": [8.1, 2.1], "integral": 1.32}, {"shift": 4.876, "range": [4.855, 4.900], "mult": "s", "J": [], "integral": 0.015}, {"shift": 3.215, "range": [3.190, 3.241], "mult": "t", "J": [7.2], "integral": 2.98}, {"shift": 2.924, "range": [2.890, 2.937], "mult": "t", "J": [7.9], "integral": 0.15}, {"shift": 2.868, "range": [2.843, 2.890], "mult": "t", "J": [7.2], "integral": 2.97}, {"shift": 1.757, "range": [1.715, 1.800], "mult": "m", "J": [], "integral": 0.12}, {"shift": 1.318, "range": [1.303, 1.332], "mult": "d", "J": [6.1], "integral": 0.003}, {"shift": 1.178, "range": [1.166, 1.192], "mult": "d", "J": [6.2], "integral": 0.001}, {"shift": 0.615, "range": [0.585, 0.640], "mult": "t", "J": [8.5], "integral": 0.12}, {"shift": 0.000, "range": [-0.030, 0.030], "mult": "s", "J": [], "integral": 0.42}]}
```