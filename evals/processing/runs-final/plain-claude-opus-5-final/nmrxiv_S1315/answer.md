## Processing

**Acquisition (from `acqus`):** `zg`, 700.15 MHz ¹H, CDCl₃, 298 K, NS 8, TD 16384 (8192 complex), SW = 1750.70 Hz = **2.50 ppm** only, O1 = 805.17 Hz → window centred at 1.15 ppm. So this is a *narrow‑band* (zoomed) acquisition covering ≈ –0.1 → 2.4 ppm; nothing outside that band is in the data.

**What I did**

| step | detail |
|---|---|
| digital filter | group delay 70.667 pts (DSPFVS 12 / DECIM 96) removed by a *fractional* Fourier shift (not integer roll), 72 wrapped points discarded → leaves almost no first‑order phase |
| apodisation | EM, LB = 0.3 Hz (lines are ~2.5 Hz wide, so almost no loss) |
| FT | zero‑fill to 64 k, complex FT, Bruker reverse |
| phase | automatic entropy minimisation (ACME) restricted to the in‑band region → **PHC0 = –37.8°, PHC1 = +12.5°**; check: half‑width asymmetry of isolated lines ≤ 0.3 Hz, negative lobes < 0.02 % of peak height |
| baseline | airPLS (λ = 10⁹) over –0.05…2.35 ppm (removes the large filter‑edge roll); flat to ±530 (σ) vs 2.4 × 10⁷ tallest peak |
| referencing | the sharpest line in the spectrum (w½ = 2.1 Hz) at 12.2 Hz was taken as **TMS → 0.00 ppm** (SR = 12.2 Hz = 0.0174 ppm); all shifts below are TMS‑referenced |
| integration | trapezoidal over valley‑to‑valley regions, normalised to the 3 H methyl singlet at 0.850 ppm |

Figure written to **`spectrum_1H.png`** (full spectrum + ×5 vertical zoom + three expansions, integral regions shaded). Quick inline view (√‑intensity, max per bin):

```
                                                         #
                                               #         #
                                               #         #            0.85 (s)  1.07/1.08 (s)
                                               #         #
                                              ##         #
                                              ##         # ##
                                              ##         # ##
                                              ##         # ##
                                              ##         # ##
                            #                 ###        # ##
           #                ##           ##   ###        ####
           ###   ##        ###       ### ##   ###        ####                                   #
      ##  ####   ##        ######## #######   ####       ####                                  TMS
     ##########  ###       ################   ####       ####
     ############################################################                           ####### 
-----|----|--------|--------|--------|--------|--------|----|--------|--------|--------|--------|---
    2.0                    1.5                   1.0                    0.5                    0.0
```

## Peak table (δ in ppm, J in Hz, integrals normalised to the 0.850 ppm CH₃ = 3 H)

| # | δ (ppm) | integrated range | mult. | J (Hz) | integral |
|---|---|---|---|---|---|
| 1 | 1.969 | 1.945 – 2.005 | m (7 lines, ~3 Hz spacings) | – | 0.92 (1 H) |
| 2 | 1.856 | 1.781 – 1.928 | m (overlapped, ≥2 protons) | – | 2.10 (2 H) |
| 3 | 1.721 | 1.695 – 1.778 | **dd** (4 lines 1226.6/1220.8/1213.7/1208.1 Hz) | 12.8, 5.7 | 0.99 (1 H) |
| 4 | 1.481 | 1.421 – 1.541 | m (dense, 4 protons) | – | 4.01 (4 H) |
| 5 | 1.383 | 1.353 – 1.421 | m | – | 0.99 (1 H) |
| 6 | 1.278 | 1.228 – 1.353 | m | – | 2.11 (2 H) |
| 7 | 1.195 | 1.153 – 1.228 | br s (w½ = 9.3 Hz, exchangeable → OH) | – | 0.97 (1 H) |
| 8 | 1.084 + 1.072 | 1.021 – 1.151 | 2 × s (both w½ ≈ 3.3 Hz) on top of a 2 H m (lines 1.070, 1.051) | – | 7.97 (8 H = 2×3 H s + 2 H) |
| 9 | 0.850 | 0.839 – 0.875 | s | – | 3.00 (3 H) |
| 10 | 0.799 | 0.773 – 0.828 | **d** (0.804/0.794) | 6.7 | 3.07 (3 H) |
| – | 1.615 | 1.558 – 1.683 | m – minor impurity | – | 0.16 |
| – | 0.000 | –0.022 – 0.023 | s – TMS reference | – | 0.27 |

**Notes / interpretation**

- Compound protons (rows 1–10) sum to **26.1 H** → consistent with C₁₅H₂₆O: four methyls (**three singlets 1.084, 1.072, 0.850 + one doublet 0.799, J = 6.7 Hz**), a tertiary **OH** as a broad singlet at 1.195, and 13 ring CH/CH₂ protons between 1.02 and 2.01 ppm. This is the classic patchoulol (patchouli alcohol) pattern — matches the dataset name.
- Row 8 cannot be split reliably: the two methyl singlets sit directly on a 2 H multiplet (Lorentzian area estimates of the two singlets alone already exceed 6 H), so it is reported as one 8 H region with the component shifts given.
- Only the 1.72 ppm dd and the 0.80 ppm methyl doublet give unambiguous J values; everything between 1.23 and 2.01 ppm is second‑order/overlapped (line spacings cluster at 2.5–7 Hz), so "m" is reported rather than invented couplings. Resolution enhancement (LB –1.2 / GB 0.25) did not resolve them further.
- Trace peaks (each ≤ 0.05 H) at 2.22, 2.06, 1.60, 0.98, 0.94, 0.89, 0.76, 0.71 and ~0.07 ppm (grease) were not tabulated.
- Caveat: the 2.5 ppm spectral window means any signals outside –0.1…2.4 ppm (e.g. CHCl₃, olefinic/carbinol H) are simply absent, filtered out by the digital filter.

```json
{"peaks": [{"shift": 1.969, "range": [1.945, 2.005], "mult": "m", "J": [], "integral": 0.92}, {"shift": 1.856, "range": [1.781, 1.928], "mult": "m", "J": [], "integral": 2.10}, {"shift": 1.721, "range": [1.695, 1.778], "mult": "dd", "J": [12.8, 5.7], "integral": 0.99}, {"shift": 1.481, "range": [1.421, 1.541], "mult": "m", "J": [], "integral": 4.01}, {"shift": 1.383, "range": [1.353, 1.421], "mult": "m", "J": [], "integral": 0.99}, {"shift": 1.278, "range": [1.228, 1.353], "mult": "m", "J": [], "integral": 2.11}, {"shift": 1.195, "range": [1.153, 1.228], "mult": "br s", "J": [], "integral": 0.97}, {"shift": 1.078, "range": [1.021, 1.151], "mult": "2s + m", "J": [], "integral": 7.97}, {"shift": 0.850, "range": [0.839, 0.875], "mult": "s", "J": [], "integral": 3.00}, {"shift": 0.799, "range": [0.773, 0.828], "mult": "d", "J": [6.7], "integral": 3.07}, {"shift": 1.615, "range": [1.558, 1.683], "mult": "m", "J": [], "integral": 0.16}, {"shift": 0.000, "range": [-0.022, 0.023], "mult": "s", "J": [], "integral": 0.27}]}
```