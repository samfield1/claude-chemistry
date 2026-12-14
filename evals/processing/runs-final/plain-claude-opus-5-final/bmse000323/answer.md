## Processing

| step | what I did |
|---|---|
| read | Bruker `fid` + `acqus`: TD 32768 (16 384 complex), SW 7002.8 Hz (14.01 ppm), SFO1 499.8423 MHz, O1 2349.7 Hz (presat on HDO), NS 4, D1 1 s, AQ 2.34 s, 300 K, D₂O, `zgpr` |
| DSP | group delay = 71 pts (|FID| max at pt 71) removed before FT |
| window / FT | EM 0.3 Hz (lines are only ~1.7 Hz wide), first point ×0.5, zero-fill to 64 k, complex FT |
| phase | entropy‑minimisation start, then refined with complex‑Lorentzian fits of 4 isolated peaks and finally by zeroing the **dispersive wing asymmetry** → p0 = −143.9°, p1 = +306.9° (residual < 1° everywhere; the 1 %‑level antisymmetric "feet" that survive a naive autophase are gone — wings now match a pure Lorentzian) |
| baseline | signal regions masked by local σ, cubic smoothing spline through signal‑free medians; residual offsets ≤ 0.4 σ (σ_noise = 815) |
| reference | internal DSS: TMS singlet set to 0.000 ppm (self‑check: its CH₂'s land at 0.626 / 1.763 / 2.916 vs. lit. 0.63 / 1.75 / 2.91 ✓). HDO then sits at 4.726 ppm |

**Spectrum: `spectrum.png`** (full spectrum + ×40 vertical blow‑up + 9 zoom panels with the shaded integration regions, J and integral on each). ASCII preview:

```
 |     █                                                                                                      
 |     ██                  █ █                          ██                 █                                  
 |     ██                 ██ █                   █    █ ███               ███                                 
 |     ██                 ██ █                   █   ██ ███              ████                                 
 |     ██                 ██ █               █   █   ██ ███              ████  █               ██      █      
 |█████████ ████████████████████████████████████████████████  ████████████████ ███████████████████████████████
 +------------------------------------------------------------------------------------------------------------
     8           7            6           5           4            3           2           1           0   ppm
```

The spin system (d 7.82 / d 6.04 with J = 7.6; t 6.26; 2×dd at 3.84/3.75 with Jgem 12.5; 2×ddd at 2.42/2.29 with Jgem 14.1) is **2′‑deoxycytidine**, and the J network closes perfectly (J(1′,2′) 6.4 ↔ 6.4; J(1′,2″) 6.9 ↔ 7.0; J(2′,3′) 4.1 ↔ 4.2; J(2″,3′) 6.5 ↔ 6.4; J(3′,4′) 3.8 ↔ 4.0; J(4′,5′) 3.5 ↔ 3.6; J(4′,5″) 5.2 ↔ 5.25).

## Peak table

Integrals from numerical integration of the shaded ranges, normalised so the nine deoxycytidine CH multiplets sum to 9.00 H (line fits give the same ratios within 1–3 %).

| # | δ (ppm) | range (ppm) | assign. | mult. | J (Hz) | ∫ (H) | Δν½ (Hz) |
|---|---|---|---|---|---|---|---|
| 1 | 7.8193 | 7.792–7.847 | H6 | d | 7.6 | 1.01 | 1.67 |
| 2 | 6.2605 | 6.232–6.292 | H1′ | dd (app t) | 6.9, 6.4 | 0.87 | 1.96 |
| 3 | 6.0383 | 6.015–6.065 | H5 | d | 7.5 | 0.76 | 1.71 |
| 4 | 4.4315 | 4.400–4.464 | H3′ | ddd | 6.5, 4.2, 3.8 | 0.87 | 1.96 |
| 5 | 4.0515 | 4.023–4.082 | H4′ | ddd | 5.2, 4.0, 3.5 | 0.88 | 1.93 |
| 6 | 3.8354 | 3.806–3.866 | H5′ | dd | 12.5, 3.6 | 1.13 | 1.85 |
| 7 | 3.7522 | 3.722–3.784 | H5″ | dd | 12.5, 5.3 | 1.14 | 1.82 |
| 8 | 2.4245 | 2.383–2.465 | H2′ | ddd | 14.1, 6.4, 4.1 | 1.16 | 1.87 |
| 9 | 2.2858 | 2.243–2.330 | H2″ | ddd (app dt) | 14.1, 7.0, 6.4 | 1.17 | 1.83 |
| 10 | 4.726 | 4.58–4.92 | HDO (presaturated) | br s | – | 0.24 | – |
| 11 | 2.9160 | 2.87–2.96 | DSS CH₂‑SO₃ | t | 7.9 | 0.009 | – |
| 12 | 1.9591 | 1.945–1.973 | unassigned impurity (~1 mol% H) | s | – | 0.012 | – |
| 13 | 1.7629 | 1.70–1.83 | DSS CH₂ | m | – | 0.006 | – |
| 14 | 0.6258 | 0.58–0.67 | DSS CH₂‑Si | m | – | 0.010 | – |
| 15 | 0.0003 | −0.025–0.025 | DSS Si(CH₃)₃ (9H, δ‑ref) | s | – | 0.033 | – |

Notes: (i) all nine ring/sugar signals are 1 H; the 0.76–1.17 spread is **not** stoichiometric — with D1 = 1 s + AQ 2.3 s and only 4 scans the slow‑relaxing base CH's (H5, H6) and H1′/H3′/H4′ are partly saturated relative to the CH₂ protons (plus some water‑presat/NOE transfer to H5). Use these as "1 H each", not for precise quantitation. (ii) Integration ranges deliberately exclude the ¹³C satellites (±88 Hz on H5/H6, ±73 Hz on the sugar CH's, visible in the ×40 trace at 7.64/8.00, 6.20/5.87, 4.59/4.27, 2.16, …). (iii) Lineshape has a small (~1 %) non‑Lorentzian foot from imperfect shims, symmetric after this phasing.

```json
{"peaks": [{"shift": 7.8193, "range": [7.792, 7.847], "mult": "d", "J": [7.6], "integral": 1.01, "assign": "H6"}, {"shift": 6.2605, "range": [6.232, 6.292], "mult": "dd (app t)", "J": [6.9, 6.4], "integral": 0.87, "assign": "H1'"}, {"shift": 6.0383, "range": [6.015, 6.065], "mult": "d", "J": [7.5], "integral": 0.76, "assign": "H5"}, {"shift": 4.4315, "range": [4.400, 4.464], "mult": "ddd", "J": [6.5, 4.2, 3.8], "integral": 0.87, "assign": "H3'"}, {"shift": 4.0515, "range": [4.023, 4.082], "mult": "ddd", "J": [5.2, 4.0, 3.5], "integral": 0.88, "assign": "H4'"}, {"shift": 3.8354, "range": [3.806, 3.866], "mult": "dd", "J": [12.5, 3.6], "integral": 1.13, "assign": "H5'"}, {"shift": 3.7522, "range": [3.722, 3.784], "mult": "dd", "J": [12.5, 5.3], "integral": 1.14, "assign": "H5''"}, {"shift": 2.4245, "range": [2.383, 2.465], "mult": "ddd", "J": [14.1, 6.4, 4.1], "integral": 1.16, "assign": "H2'"}, {"shift": 2.2858, "range": [2.243, 2.330], "mult": "ddd (app dt)", "J": [14.1, 7.0, 6.4], "integral": 1.17, "assign": "H2''"}, {"shift": 4.726, "range": [4.58, 4.92], "mult": "br s", "J": [], "integral": 0.24, "assign": "HDO, presaturated"}, {"shift": 2.9160, "range": [2.87, 2.96], "mult": "t", "J": [7.9], "integral": 0.009, "assign": "DSS CH2SO3"}, {"shift": 1.9591, "range": [1.945, 1.973], "mult": "s", "J": [], "integral": 0.012, "assign": "impurity"}, {"shift": 1.7629, "range": [1.70, 1.83], "mult": "m", "J": [], "integral": 0.006, "assign": "DSS CH2"}, {"shift": 0.6258, "range": [0.58, 0.67], "mult": "m", "J": [], "integral": 0.010, "assign": "DSS CH2Si"}, {"shift": 0.0003, "range": [-0.025, 0.025], "mult": "s", "J": [], "integral": 0.033, "assign": "DSS Si(CH3)3, 9H, reference"}]}
```