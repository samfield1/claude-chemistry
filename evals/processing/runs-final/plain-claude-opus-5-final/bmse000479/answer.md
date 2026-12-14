## Processing

| step | what I did |
|---|---|
| read | Bruker `fid`, TD = 32768 → 16384 complex pts; SW = 7002.80 Hz (14.01 ppm), SFO1 = 499.84235 MHz, D2O, `zgpr` (presat), NS = 4, RG = 32 |
| digital filter | removed DSP group delay (DECIM 24 / DSPFVS 12 → grpdly = 70.17 pts) |
| apodize / ZF / FT | EM, LB = 0.5 Hz; zero‑fill to 64 k (0.107 Hz/pt); complex FT |
| phase | **p0 = +46°, p1 = −48°** — found by minimising the negative‑lobe area of the complex, baseline‑free spectrum; verified multiplet‑by‑multiplet (each needs ≤ 2° extra, so the linear phase is genuinely global) |
| baseline | peak‑masked penalised‑least‑squares (Whittaker) baseline on the real part, water hole excluded. Residual σ = 5.5×10², tallest line S/N ≈ 3.4×10⁴ |

*(A gotcha worth flagging: applying the fractional group‑delay as a frequency‑domain ramp **after** zero‑filling puts a spurious 60° phase step right at the carrier — it made the aromatics look ~55° out of phase relative to the aliphatics. Doing the shift correctly removes it and one single p0/p1 phases the whole spectrum.)*

Plots written: **`spectrum.png`** (full + 16× zoom + multiplet insets). ASCII preview:

```
=== 1H 499.84 MHz, D2O — FT / phased / baseline-corrected (12.5x vertical zoom) ===
                 ^^                                               ^ ^^          ^
                 ||                                               | ||          |
                 ||                                ^             || ||          |
                 ||                            ^   |             || ||          |
                 ||                            |   |             || ||          |
                 ||                            |   |             || ||          |^
                 |||                           |^  |             || ||         ^|| |              |
^^^^^^^^^^^^^^^^^|||^^^^^^^^^^^^^^^^^^^^^^^^^^^|||^|^^^^^^^^^^^^^||^||^^^^^^^^^|||||^^^|^^^^^^^^^^^|^
---------------------------------------------------------------------------------------------------
         8           7          6          5           4          3           2          1       -0  ppm
                   Ph-H                   HDO(sup) aCH          bCH2         CH3(s)
```
All multiplets are symmetric with flat, non‑negative baseline (see insets) — phasing/baseline check out.

## Peak table

Integrals normalised to the 1.803 singlet ≡ 3.00 H.

| # | δ (ppm) | range (ppm) | mult. | J (Hz) | integral (H) | assignment |
|---|---|---|---|---|---|---|
| 1 | 7.258 | 7.228 – 7.295 | ~t (m) | 7.3 | 1.90 | Ph **meta**‑H (2H) |
| 2 | 7.185 | 7.140 – 7.228 | m (overlapping d + t) | ~7.5 | 2.98 | Ph **ortho + para**‑H (3H) |
| 3 | 4.333 | 4.300 – 4.367 | dd | 8.9, 4.8 | 0.83 | α‑CH |
| 4 | 3.082 | 3.045 – 3.120 | dd | 13.9, 4.9 | 1.29 | β‑CH (pro‑R) |
| 5 | 2.807 | 2.763 – 2.850 | dd | 13.9, 8.9 | 1.29 | β‑CH (pro‑S) |
| 6 | 1.803 | 1.788 – 1.820 | s | – | 3.00 | CH₃ (acetyl), lw 1.5 Hz |

**J consistency check:** geminal 13.9 Hz appears in both β‑dd's; the vicinal 8.9 and 4.8/4.9 Hz appear in both the α‑CH and the corresponding β‑H — a clean ‑CH(‑CH₂‑)‑ spin system. Aromatic envelope is 2H + 3H = 4.89 H total (second‑order AA′BB′C, so J's there are apparent only).

**Not in the table (artefacts / minor):** residual HDO 4.702 (0.49 H, presaturated — not quantitative); ¹³C satellites of the CH₃ at 1.931/1.673 (Δ = 129 Hz = ¹J_CH, 0.04/0.02 H) and of the ring at ~7.42/7.01; small sidebands at 1.831/1.766 (0.05 H each); impurities at 1.564 (0.05 H), 1.193 (0.03 H), 0.52 (0.01 H).

**Caveats.** (i) The ppm axis is the parameter‑derived one (BF1 ≡ 0 ppm); residual HDO falls at 4.702. If you instead reference HDO to 4.79, add +0.09 ppm to every shift → 7.35/7.27, 4.42, 3.17, 2.90, 1.89 ppm, which matches **N‑acetyl‑L‑phenylalanine** — the data (5 ArH, αCH dd, two βH dd, 3H singlet) fit that structure. (ii) Integrals sum to 11.3 vs 11 expected; α‑CH reads ~0.83 and the β‑H's ~1.29 instead of 1.00. With D1 = 1 s + presaturation this acquisition is not T1‑quantitative, so treat the 1H‑level numbers as ±25%; aromatic (4.89 ≈ 5 H) and CH₃ (3 H) are mutually consistent.

```json
{"peaks": [{"shift": 7.258, "range": [7.228, 7.295], "mult": "t", "J": [7.3], "integral": 1.9}, {"shift": 7.185, "range": [7.14, 7.228], "mult": "m", "J": [], "integral": 2.98}, {"shift": 4.333, "range": [4.3, 4.367], "mult": "dd", "J": [8.9, 4.8], "integral": 0.83}, {"shift": 3.082, "range": [3.045, 3.12], "mult": "dd", "J": [13.9, 4.9], "integral": 1.29}, {"shift": 2.807, "range": [2.763, 2.85], "mult": "dd", "J": [13.9, 8.9], "integral": 1.29}, {"shift": 1.803, "range": [1.788, 1.82], "mult": "s", "J": [], "integral": 3.0}]}
```