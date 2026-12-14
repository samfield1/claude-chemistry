## Processing (Bruker `bmse001237/1H`, 500 MHz, D₂O, 298 K)

| step | what I did |
|---|---|
| read | TD 32768 → 16384 complex pts, AQ 2.04 s, SW 8012.8 Hz (16.03 ppm), SFO1 499.8424 MHz, NS 16, `zgcppr` (water presat) |
| digital filter | removed Bruker group delay (GRPDLY 67.98) |
| window / FT | 0.5 Hz exponential (EM), zero-fill 16k → 64k, complex FT, reverse |
| phase | global PH0/PH1 optimised on signal regions (minimising negative lobes): **PH0 = −20.5°, PH1 = −227°** → every multiplet fully absorptive (min/max per region ≈ −0.4 % of peak height) |
| baseline | 9th-order polynomial fit to signal-free points, then local linear baseline inside each integral window |
| referencing | DSS CH₃ → 0.000 ppm (confirmed by the three DSS CH₂ multiplets found at 0.619 / 1.763 / 2.917 ppm = lit. 0.62/1.76/2.92). This is +0.159 ppm vs. the raw BF1 axis; residual HDO then sits at 4.86 ppm |
| quality | noise σ = 3.2 × 10⁴ → S/N ≈ 22 000 (2.60 s); FWHM 4.0–4.5 Hz (so couplings ≲ 2 Hz are not resolved) |

**Spectrum:** `spectrum.png` — full spectrum (9.2 → −0.6 ppm) with the integrated regions shaded, plus zoom panels of each multiplet.

### Peaks, multiplicities, J and integrals
Integrals normalised to the 2.60 ppm singlet = 3.00 H (1 H ≡ 1.01 × 10¹⁰ a.u.).

| δ (ppm) | region (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 8.521 | 8.495–8.548 | s | – | 0.95 |
| 8.359 | 8.325–8.392 | d | 8.2 | 0.93 |
| 7.271 | 7.240–7.305 | d | 8.2 | 1.01 |
| 4.406 | 4.368–4.446 | q (1:3:3:1) | 7.1 | 2.04 |
| 2.600 | 2.572–2.628 | s | – | 3.00 |
| 1.392 | 1.362–1.422 | t (1:2:1) | 7.1 | 2.92 |
| 0.000 | −0.025–0.025 | s | – | 0.11 (DSS, 9H ≈ 1.2 mol % of analyte) |

Notes
- Total analyte intensity = 10.85 H ⇒ **11 H** (1:1:1:2:3:3), i.e. an ethyl group (q + t, J = 7.1 Hz, O‑CH₂ at 4.41), an aryl‑CH₃ singlet (2.60) and three aromatic H (one isolated singlet + one ortho‑coupled pair, J = 8.2 Hz) — a 3,6‑disubstituted pyridine/ethyl‑ester pattern (e.g. ethyl 6‑methylnicotinate‑like); identification is tentative.
- The 8.36 d lines are ~0.5 Hz broader than true singlets, so a small (~2 Hz) meta coupling may be hidden (formally dd).
- Not in the table: residual **HDO at 4.86 ppm** (presaturated, integral meaningless), DSS CH₂ multiplets at 0.62/1.76/2.92 ppm (2 H each), and trace impurity singlets at 2.726, 2.470 and ethyl‑like signals at 1.262 (t) / 1.518 (t), each ≈ 0.014 H (<0.5 %).

```json
{"peaks": [{"shift": 8.521, "range": [8.495, 8.548], "mult": "s", "J": [], "integral": 0.95}, {"shift": 8.359, "range": [8.325, 8.392], "mult": "d", "J": [8.2], "integral": 0.93}, {"shift": 7.271, "range": [7.240, 7.305], "mult": "d", "J": [8.2], "integral": 1.01}, {"shift": 4.406, "range": [4.368, 4.446], "mult": "q", "J": [7.1], "integral": 2.04}, {"shift": 2.600, "range": [2.572, 2.628], "mult": "s", "J": [], "integral": 3.00}, {"shift": 1.392, "range": [1.362, 1.422], "mult": "t", "J": [7.1], "integral": 2.92}, {"shift": 0.000, "range": [-0.025, 0.025], "mult": "s", "J": [], "integral": 0.11}]}
```