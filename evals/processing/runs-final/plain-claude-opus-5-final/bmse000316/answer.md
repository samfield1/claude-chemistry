## Processing

| step | what I did |
|---|---|
| read | Bruker `fid`/`acqus`: 1H, SFO1 = 499.8423 MHz, SW = 7002.8 Hz (14.01 ppm), TD = 32768 (16384 complex), NS = 4, D1 = 1 s, AQ = 2.34 s, solvent D₂O, PULPROG `zgpr` (water presaturation at O1 = 4.70 ppm) |
| digital filter | removed DSP group delay (DECIM 24 / DSPFVS 12) |
| window / ZF / FT | EM lb = 0.3 Hz, zero-fill to 64 k, complex FT (+ reverse for Bruker DQD) |
| phase | PHC0 = **+7.8°**, PHC1 = **−23.2°**, fitted from the phase of isolated lines (0.00, 2.75, 6.93 ppm); residual phase at those lines < 0.5° |
| baseline | cubic LSQ-spline through signal-free points (6σ signal mask) → flat to ±800 (noise σ = 756, SNR ≈ 4400) |
| reference | internal **DSS** CH₃ set to 0.000 ppm (SR = +0.1013 ppm). Confirmed by its CH₂ multiplets at 0.632 / 1.757 / 2.892 ppm |

Figures written: **`spectrum.png`** (full + 8 zoomed insets) and **`abxfit.png`** (spin-system fit). Text rendering:

```
FULL SPECTRUM (peak-max envelope)
                                                            #   NCH3
                                                            |
                                                      #     |
                                        CH2  ------>  |     |
            #  H2/H5/H6                               |     |
            |#                                        |     |                               #  DSS
            ||                     # CH-OH            |#    |                               |
############||#####################|##################||####|###############################|###
8.00                                                                                      -0.30 ppm
```
```
AROMATIC 6.975 -> 6.830                       CH2  3.320 -> 3.180
            #            #                            #
           #| ##        #|                            |#
         ##||#||        ||                        # # ||#
         |||||||#       |||          # ##        #|#| |||#
         ||||||||       |||          |#||  ####  ||||#||||#
        #|||||||||#    #|||#        #|||||#||||# |||||||||||##
      ##|||||||||||||||||||||###  ##|||||||||||||||||||||||||||####
```

## Peak table

Compound is **epinephrine (adrenaline)**, consistent with a 3,4‑dihydroxyphenyl ring (d 2.0 / d 8.2 / dd 8.2,2.0), an ABX CH(OH)–CH₂ unit and an N‑CH₃ singlet; 9 non‑exchangeable H.

| # | δ (ppm) | range (ppm) | mult. | J (Hz) | integral (rel.) | nH | assignment |
|---|---|---|---|---|---|---|---|
| 1 | 6.9523 | 6.918–6.990 * | d | 2.0 | 0.67 | 1 | H‑2 (arom.) |
| 2 | 6.9375 | 6.918–6.990 * | d | 8.2 | 1.06 | 1 | H‑5 (arom.) |
| 3 | 6.8555 | 6.825–6.890 | dd | 8.2, 2.0 | 1.05 | 1 | H‑6 (arom.) |
| 4 | 4.9288 | 4.880–4.980 | dd | 10.0, 3.0 | 0.43 | 1 | CH–OH (X part) |
| 5 | 3.2637 | 3.180–3.330 | m (AB of ABX) | 12.8 (gem), 10.0, 3.0 | 2.17 | 2 | CH₂–NH |
| 6 | 2.7545 | 2.720–2.790 | s | – | 3.00 (ref) | 3 | N–CH₃ |
| 7 | 4.804 | 4.770–4.845 | br s | – | 0.06 | – | residual HDO (presaturated) |
| 8 | 2.892 / 1.757 / 0.632 / 0.000 | see JSON | m / m / m / s | – | 0.09 / 0.07 / 0.07 / 0.24 | 2/2/2/9 | DSS internal standard |

\* H‑2 and H‑5 interleave within one 0.07‑ppm block, so the block was integrated once (1.73 H total) and split by Lorentzian deconvolution (J, linewidth and position constrained).

**Notes on the fine structure (worth reading, the region at 3.26 is not first-order):**
- The CH₂ is a strongly second-order **AB part of an ABX** system: δ_A = 3.2588, δ_B = 3.2686 (Δν = only 4.9 Hz ≈ 0.4 × J_AB). I fitted a full 3-spin Hamiltonian simultaneously to the 3.26 and 4.93 regions (rms residual 1.1 % of peak height) and obtained **J_gem = 12.8, J_AX = 3.0, J_BX = 10.0 Hz**. First-order reading of the line spacings gives nonsense here, which is why the inner lines look so lopsided. Formally: 3.269 (dd, J = 12.8, 10.0) + 3.259 (dd, J = 12.8, 3.0).
- Consequently the CH at 4.929 is an X multiplet, not a true dd — measured outer-line spacing is ΣJ = 13.1 Hz (= 10.0 + 3.0 ✓), apparent splittings 7.5 and 5.7 Hz. The quoted J = 10.0, 3.0 Hz are the true couplings.
- Aromatic J's from a constrained 8-line Lorentzian fit: J₅,₆ = 8.2, J₂,₆ = 2.0, J₂,₅ ≈ 0.3 Hz. Linewidths 1.3–1.9 Hz.

**Why some integrals are below nominal:** D1 = 1 s + AQ = 2.34 s is not fully relaxing (≈3.3 s recycle), so slowly-relaxing protons under-integrate — H‑2 (0.67 H) is the isolated proton with no ortho neighbour and the longest T₁. The CH at 4.93 ppm (0.43 H) sits only 65 Hz from the presaturation frequency, so it is partly bleached by off-resonance saturation plus exchange/saturation transfer via HDO. Integrals here are therefore **not** quantitative; use the multiplicity/J assignment for structure and treat the n‑H column as the true proton count.

```json
{"peaks": [{"shift": 6.9523, "range": [6.918, 6.99], "mult": "d", "J": [2.0], "integral": 0.67}, {"shift": 6.9375, "range": [6.918, 6.99], "mult": "d", "J": [8.2], "integral": 1.06}, {"shift": 6.8555, "range": [6.825, 6.89], "mult": "dd", "J": [8.2, 2.0], "integral": 1.05}, {"shift": 4.9288, "range": [4.88, 4.98], "mult": "dd", "J": [10.0, 3.0], "integral": 0.43}, {"shift": 3.2637, "range": [3.18, 3.33], "mult": "m", "J": [12.8, 10.0, 3.0], "integral": 2.17}, {"shift": 2.7545, "range": [2.72, 2.79], "mult": "s", "J": [], "integral": 3.0}, {"shift": 4.804, "range": [4.77, 4.845], "mult": "br s", "J": [], "integral": 0.06}, {"shift": 2.892, "range": [2.855, 2.935], "mult": "m", "J": [], "integral": 0.09}, {"shift": 1.757, "range": [1.7, 1.825], "mult": "m", "J": [], "integral": 0.07}, {"shift": 0.632, "range": [0.58, 0.7], "mult": "m", "J": [], "integral": 0.07}, {"shift": 0.0, "range": [-0.04, 0.04], "mult": "s", "J": [], "integral": 0.24}]}
```