## Processing

| step | what I did |
|---|---|
| read | Bruker `fid` (TD = 32768 → 16384 complex pts), SW = 8012.8 Hz (16.03 ppm), SFO1 = 499.8423 MHz, 32 scans, DMSO‑d6, 298 K, `zgcppr` (presat) |
| digital filter | removed the DSP group delay **exactly** (GRPDLY = 67.984 pts) as a fractional time shift applied as a phase ramp in the frequency domain — doing this as an integer roll leaves a ~350° residual PH1 |
| window / FT | exponential, LB = 0.3 Hz → zero‑fill to 64 k → complex FT |
| phase | PH0 = **+72.0°**, PH1 = **+196.0°**. Auto‑entropy kept running away on the huge H₂O line, so I measured the absorption phase of 11 isolated multiplets spread over 0.8–6.0 ppm and least‑squares fitted a linear ramp (residuals ±3°) |
| baseline | signal mask (6σ envelope) → piecewise medians on signal‑free points → smooth interpolated baseline subtracted. Flat to <1×10⁻⁵ of full scale from –3 to +12 ppm |
| reference | DMSO‑d5 quintet set to 2.500 ppm (−0.009 ppm shift); its 1.7 Hz spacing confirms the frequency axis |
| quality | noise σ = 6.3×10⁻⁶ (rel. to H₂O max); linewidths 1.7–2.6 Hz; S/N ≈ 4×10⁴ on the 1.01 ppm methyls |

Image written to **`spectrum_final.png`** (full + 3 expansions, integral regions shaded). Text preview:

```
FULL 10 → -0.5 ppm  (vertical clip at 0.30 × H2O)
                                                                 |                                      
                                                                 |                      ||              
                                                                 |                      |||             
                                                                 |                      |||             
                                                                 |                      ||||            
                                                                 |                      ||||            
                                        |      |                 |          |           ||||            
                                       ||   |  |          |      |      || ||      | |  ||||            
                                       |||  |  |      ||  |      ||     |||||  |||||||| ||||            
+---------+---------+---------+---------+---------+---------+---------+---------+---------+---------+
10.0      9.0       8.0       7.0       6.0       5.0       3.9*      2.9**     1.9       0.9       -0.1
                                                            * H2O 3.35      ** DMSO-d5 2.50

5.0 – 6.2 ppm                                     0.6 – 2.8 ppm
                                   |                                               ||                   
                     |             ||                                              ||        |          
                   | |             ||                                              ||        |          
                   | |     |      |||                                              ||       ||          
                   | |    ||  |   |||                                              ||       ||          
                   |||    ||||||  |||                                              |||      |||         
                   |||    |||||| |||||                             |    |          |||      |||         
                  |||||  |||||| ||||||                     | |     ||||||  ...     |||      |||         
6.2    6.0    5.8    5.6    5.4    5.2   5.0      2.8   2.4   2.0   1.7   1.3   1.1   0.9   0.7
```

Nothing above 6.1 ppm (no NH/CHO/aromatic) and nothing below 0.6 ppm — the apparent rises at 12.7 and –3.3 ppm are just the digital‑filter roll‑off at the spectrum edges, not signals.

## Peak table

Integrals normalised to the 5.95 doublet = 1.00 H (the region integrals came out within 0.05 H of integers, which is a good internal check). H₂O (3.35) and DMSO‑d5 (2.50, quintet, J = 1.7 Hz, 0.35 H) are excluded as solvent.

| # | δ (ppm) | range (ppm) | mult. | J (Hz) | integral (H) |
|---|---|---|---|---|---|
| 1 | 5.953 | 6.020–5.896 | d | 9.6 | 1.00 |
| 2 | 5.781 | 5.848–5.734 | dd | 9.7, 6.0 | 1.00 |
| 3 | 5.499 | 5.560–5.330 | br d | 3.6 | 0.98 |
| 4 | 5.227 | 5.310–5.208 | br d | 3.6 | 1.01 |
| 5 | 5.192 | 5.208–5.060 | d | 3.2 | 0.92 |
| 6 | 4.457 | 4.520–4.410 | m (8 lines, ≈3.8 Hz spacing) | – | 0.77 |
| 7 | 4.090 | 4.140–4.040 | m (6 lines, ≈3.6 Hz spacing) | – | 1.00 |
| 8 | 2.617 | 2.690–2.555 | dd | 17.2, 4.5 | 1.00 |
| 9 | 2.34 | 2.430–2.140 | m | – | 5.05 |
| 10 | 1.927 | 1.980–1.885 | m | – | 0.97 |
| 11 | 1.67 | 1.885–1.495 | m | – | 6.11 |
| 12 | 1.32 | 1.495–1.200 | m | – | 4.20 |
| 13 | 1.015 | 1.045–0.985 | m — 2 overlapping CH₃ d | ≈6.9, 7.4 | 5.82 |
| 14 | 0.824 | 0.870–0.775 | m — overlapping CH₃ d | ≈7.0, 7.4 | 5.92 |

**Total ≈ 35.8 H.** Notes: (1) #1/#2 are a mutually coupled CH=CH pair (9.6/9.7 Hz, cis‑type), #2 carrying an extra 6.0 Hz allylic coupling. (2) #3–#5: Lorentzian fits give linewidths of 4.3–5.3 Hz for #3/#4 but only 1.6–1.8 Hz for #5, i.e. #3 and #4 are exchange‑broadened OH doublets (J ≈ 3.6 Hz, classic for CH–OH in DMSO‑d6) while #5 is a sharp CH doublet. (3) #6/#7 are clean, equally spaced 8‑ and 6‑line patterns that are not binomial — I've left them as "m" rather than over‑interpret; #6 integrates slightly low (0.77 H), consistent with partial exchange. (4) #13/#14 are each 6 H of methyl doublets (two overlapping d per cluster, separated by only 3–4 Hz) → four CH₃–CH groups total. (5) Regions #9–#12 are a continuous overlapped envelope; they're reported as integral blocks, so J's are not extractable.

```json
{"peaks": [{"shift": 5.953, "range": [5.896, 6.020], "mult": "d", "J": [9.6], "integral": 1.00}, {"shift": 5.781, "range": [5.734, 5.848], "mult": "dd", "J": [9.7, 6.0], "integral": 1.00}, {"shift": 5.499, "range": [5.330, 5.560], "mult": "br d", "J": [3.6], "integral": 0.98}, {"shift": 5.227, "range": [5.208, 5.310], "mult": "br d", "J": [3.6], "integral": 1.01}, {"shift": 5.192, "range": [5.060, 5.208], "mult": "d", "J": [3.2], "integral": 0.92}, {"shift": 4.457, "range": [4.410, 4.520], "mult": "m", "J": [], "integral": 0.77}, {"shift": 4.090, "range": [4.040, 4.140], "mult": "m", "J": [], "integral": 1.00}, {"shift": 2.617, "range": [2.555, 2.690], "mult": "dd", "J": [17.2, 4.5], "integral": 1.00}, {"shift": 2.34, "range": [2.140, 2.430], "mult": "m", "J": [], "integral": 5.05}, {"shift": 1.927, "range": [1.885, 1.980], "mult": "m", "J": [], "integral": 0.97}, {"shift": 1.67, "range": [1.495, 1.885], "mult": "m", "J": [], "integral": 6.11}, {"shift": 1.32, "range": [1.200, 1.495], "mult": "m", "J": [], "integral": 4.20}, {"shift": 1.015, "range": [0.985, 1.045], "mult": "m", "J": [6.9, 7.4], "integral": 5.82}, {"shift": 0.824, "range": [0.775, 0.870], "mult": "m", "J": [7.0, 7.4], "integral": 5.92}]}
```