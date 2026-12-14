## 1. What's in the file

| | |
|---|---|
| Nucleus / field | ¹H, SFO1 = 499.8424 MHz (500 MHz, BF1 = 499.84) |
| Pulse program | `zgcppr` (presat), NS = 8, DS = 4, RG = 36, T = 298.2 K |
| Solvent | CDCl₃ |
| TD / SW | 32768 (= 16384 complex pts), SW = 8012.82 Hz = 16.03 ppm |
| Digital filter | DSP, GRPDLY = 67.984 pts, DIGMOD = 1, BYTORDA = 0, NC = –6 |

## 2. Processing applied

1. **Read** the 32-bit int FID (16384 complex points), scaled by NC.
2. **Group delay**: kept all points and removed the DSP group delay as a first‑order phase ramp (–360 × 67.984 = –24474.3°) rather than truncating – this avoids the ~360°/spectrum residual tilt.
3. **Apodisation**: exponential, LB = 0.3 Hz; **zero-fill** 16 K → 64 K (0.122 Hz/pt); first point × 0.5; **FT**; reverse (Bruker order).
4. **Phasing**: phases measured by fitting complex Voigt lines to 6 isolated peaks spread over the whole spectrum, then a linear fit → **PH0 = +39.8°, PH1 = +178.5°** (on top of the group-delay ramp). Residual phase error at every test peak < 0.2°.
5. **Baseline**: arPLS (asymmetric re-weighted penalised least squares, λ = 1e9) over the whole spectrum – removes the broad digital-filter roll without touching the peaks. Residual baseline ≈ 0.1 × noise.
6. **Referencing**: sharp singlet at raw 0.0278 ppm = **TMS → 0.000 ppm** (axis shifted –0.0278 ppm). Residual CHCl₃ then falls at 7.277 (lock-based referencing had it at 7.306).
7. Quality: noise σ = 3.8 kU, tallest peak 313 MU → S/N ≈ 8×10⁴; linewidths 1.9–3.0 Hz (TMS 1.6 Hz, OH-type line at 3.26 is 4.4 Hz).

## 3. The spectrum

Saved as **`spectrum.png`** (full spectrum + three expansions, integral regions shaded and labelled). Text rendering (intensity^0.45 so small peaks show):

```
   7.6 ppm                                                                                       -0.3 ppm
                                                                         ^                                 
                                                                         |             ^                   
                                                                         |             |      ^            
                                                                         |             |      |            
                                                                         |             |      |            
                                                                         |             |      |            
                                                                         |             |      |            
                                                                         |     ^       |      |            
                                                                         |  ^  |       |^     |            
                                                            ^     ^   ^  |  |  |  ^    ||     |        ^   
                                                            |    ^|   |  |  |  |^ | ^^ ||     |        |   
       ^                                               ^    |    ||^ ^|^ |  |^^||^| || ||^    |        |   
       |                                              ^|    |    ||| ||| |  |||||||^||||||^   |        |   
       |                                              ||   ^|    ||| ||| |  |||||||||||||||   |       ^|   
       |                                              ||   ||    ||| |||^| ^||||||||||||||| ^^| ^     ||   
    ^  |  ^                                          ^||^^ ||^  ^|||^|||||^||||||||||||||||^|||^|    ^||^  
   ^|^^|^^|^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^|||||^|||^^|||||||||||||||||||||||||||||||||^^^^||||^^
          +             +            +            +            +            +            +             +   
          7             6            5            4            3            2            1             0   
         CHCl3                                                                                       TMS
```

All analyte signals lie between 0.6 and 3.7 ppm (no olefinic/aromatic/exchange-broad signals apart from CHCl₃).

## 4. Peaks, multiplicities, couplings, integrals

Multiplicities/J were obtained by least-squares fitting of spin-multiplet models (binomial line patterns, pseudo-Voigt lines) to each region and choosing the model with the lowest residual (all accepted fits: rms ≤ 3 % of peak height). Integrals are region sums of the baseline-corrected spectrum, normalised so that the total analyte integral (0.2–6.5 ppm) = 32 H – this scaling makes every resolved one-proton signal come out at 0.95–1.01 and the three methyl singlets at 2.8–2.9, i.e. the proton count is self-consistent.

| δ (ppm) | range (ppm) | mult. | J (Hz) | integral | nH |
|---|---|---|---|---|---|
| 3.641 | 3.700–3.585 | tt | 10.9, 4.7 | 0.97 | 1 |
| 3.258 | 3.300–3.195 | s (broad, 4.4 Hz – OH/NH) | – | 0.86 | 1 |
| 2.814 | 2.850–2.775 | d | 12.0 | 0.99 | 1 |
| 2.728 | 2.775–2.680 | ddd | 15.0, 11.5, 3.1 | 0.99 | 1 |
| 2.530 | 2.568–2.499 | dt | 14.3, 3.3 | 1.00 | 1 |
| 2.479 | 2.499–2.440 | d | 11.2 | 0.98 | 1 |
| 2.398 | 2.440–2.342 | td | 11.6, 7.6 | 1.01 | 1 |
| 2.253 | 2.300–2.195 | s | – | 2.80 | 3 |
| 1.999 | 2.030–1.968 | d | 12.0 | 1.01 | 1 |
| ~1.90 | 1.968–1.828 | m | – | 2.00 | 2 |
| ~1.67 | 1.825–1.512 | m | – | 7.26 | 7 |
| ~1.37 | 1.480–1.250 | m | – | 4.01 | 4 |
| 1.183 | 1.245–1.159 | d (broad lines) | 13.2 | 0.95 | 1 |
| 1.148 | 1.159–1.118 | s | – | 2.94 | 3 |
| 1.019 | 1.068–0.962 | td | 14.3, 3.2 | 0.99 | 1 |
| 0.649 | 0.700–0.600 | s | – | 2.85 | 3 |
| *7.277* | *7.31–7.24* | *s* | – | *0.14* | *CHCl₃, solvent* |
| *0.000* | *0.03–(–0.03)* | *s* | – | *0.29* | *TMS, reference* |

Consistency: 10 one-proton signals + 3 CH₃ singlets (9 H) + 2 H + 7 H + 4 H = **32 H**, Σ(measured) = 31.6.

Notes / caveats
- Four mutually similar doublets (J ≈ 11–13 Hz, at 2.81, 2.48, 2.00, 1.18) are geminal halves of isolated AB (CH₂) systems; the 2.53/1.02 pair of dt/td (J = 14.3, 3.2) are ring-CH₂ ax/eq protons. 3.64 (tt, 10.9/4.7) is a classic axial CH–O(H).
- The 1.18 doublet sits on the tail of the 1.148 CH₃ singlet, so its lines are broadened (≈7 Hz) and its integral is the least reliable.
- Low-level unassigned lines (each ≤ 0.5 % of the tallest peak; δ ≈ 0.56, 0.77, 0.84, 0.92, 1.22, 2.12, 2.18, 2.6–2.7, 3.2–3.4, 3.7–3.8) total ~1–2 H-equivalents of impurity and were not integrated; they sit in the "unassigned" 0.4 H difference between Σ(regions) and the 0.2–6.5 ppm total.
- Referencing caveat: TMS = 0.000 puts residual CHCl₃ at 7.277 instead of 7.26 (no `procs`/SR was available in the dataset). If you prefer CHCl₃ = 7.260, subtract 0.017 ppm from every shift above.

```json
{"peaks": [{"shift": 3.641, "range": [3.585, 3.700], "mult": "tt", "J": [10.9, 4.7], "integral": 0.97}, {"shift": 3.258, "range": [3.195, 3.300], "mult": "s", "J": [], "integral": 0.86}, {"shift": 2.814, "range": [2.775, 2.850], "mult": "d", "J": [12.0], "integral": 0.99}, {"shift": 2.728, "range": [2.680, 2.775], "mult": "ddd", "J": [15.0, 11.5, 3.1], "integral": 0.99}, {"shift": 2.530, "range": [2.499, 2.568], "mult": "dt", "J": [14.3, 3.3], "integral": 1.00}, {"shift": 2.479, "range": [2.440, 2.499], "mult": "d", "J": [11.2], "integral": 0.98}, {"shift": 2.398, "range": [2.342, 2.440], "mult": "td", "J": [11.6, 7.6], "integral": 1.01}, {"shift": 2.253, "range": [2.195, 2.300], "mult": "s", "J": [], "integral": 2.80}, {"shift": 1.999, "range": [1.968, 2.030], "mult": "d", "J": [12.0], "integral": 1.01}, {"shift": 1.900, "range": [1.828, 1.968], "mult": "m", "J": [], "integral": 2.00}, {"shift": 1.670, "range": [1.512, 1.825], "mult": "m", "J": [], "integral": 7.26}, {"shift": 1.370, "range": [1.250, 1.480], "mult": "m", "J": [], "integral": 4.01}, {"shift": 1.183, "range": [1.159, 1.245], "mult": "d", "J": [13.2], "integral": 0.95}, {"shift": 1.148, "range": [1.118, 1.159], "mult": "s", "J": [], "integral": 2.94}, {"shift": 1.019, "range": [0.962, 1.068], "mult": "td", "J": [14.3, 3.2], "integral": 0.99}, {"shift": 0.649, "range": [0.600, 0.700], "mult": "s", "J": [], "integral": 2.85}]}
```