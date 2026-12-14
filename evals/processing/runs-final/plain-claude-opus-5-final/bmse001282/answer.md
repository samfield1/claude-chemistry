## Processing

| step | what I did |
|---|---|
| read | Bruker 1D, `TD` 32768 (16384 complex), SW 8012.8 Hz, SFO1 499.8423 MHz, DMSO‑d6, `zgcppr` (presat), NS 32, D1 2 s, AQ 2.04 s |
| digital filter | `remove_digital_filter` (GRPDLY = 67.98) → 16315 complex points |
| window / ZF | exponential LB = 0.3 Hz, zero‑fill to 64 K, first point ×0.5 |
| FT | complex FT, reversed to Bruker ppm order |
| phase | PH0 = **−102.4°**, PH1 = **−175.9°**. Determined objectively: for 10 isolated signals I found the phase that minimises the negative lobe of that multiplet, then fit φ vs. frequency (linear, residuals ≤ 5°) |
| baseline | Friedrichs median baseline (`baseline_corrector`, wd = 40 pts). Residual offset ≤ 4 kcounts vs. 18 kcounts noise RMS, i.e. < 0.002 % of the tallest peak; integrals from the corrected spectrum are identical to flank‑linear integrals of the uncorrected one |
| reference | axis from `acqus` (O1 = 2349.25 Hz); TMS landed at +0.003 ppm, so I applied a −0.003 ppm shift → TMS = 0.000 (DMSO‑d5 then 2.503, H₂O 3.327, HOAc 1.912 ✓) |
| quality | FWHM 1.2–1.6 Hz, S/N ≈ 2×10⁴ on the tallest line |

Figure written to **`spectrum.png`** (full spectrum + aromatic and CH₃ insets, integrals labelled). Text preview:

```
  8.30 ppm ------------------------------------------------------------------- 6.00 ppm  (log I)
         ^^^                ^^               ^^^
         |||                ||               |||                                ^^
         |||       ^^^      ||               |||           ^^       ^^^         ||
         |||       |||      ||^              |||          |||       |||        ^||              ^^
         |||       |||     ||||              |||          |||       |||        ||||            ||||
         |||  ^^^  |||     ||||        ^^^   |||          ||| ^^^   |||        ||||         ^^^||||
        ||||  ||||||||     ||||       ||||  ||||^         |||||||^  |||^       ||||         |||||||
  ^^   ^||||^^|||||||||   ^||||^^  ^^^||||^ |||||^ ^^^^^ ^|||||||| ^||||^^^   ^||||^^^ ^^^^^|||||||
   8.13      7.90  7.71    7.45    7.32      7.02  6.93   6.80      6.55       6.26    6.19

  2.65 ppm ------------------------------------------------------------------- 1.80 ppm
                              ^^      ^^
                              ||      ||          (2.41 and 2.35 CH3 singlets,
                  ^^^         ||^    ^||           DMSO-d5 quintet at 2.503)
                 |||||      ^||||^ ||||||^                                                ^||  HOAc
              ||||||||||^  ^||||||||||||||||^^||^^    ||                                  |||
```

## Peak table

Integrals normalised so that **one proton of the major component = 1.00** (= mean of the four strong doublets). Regions were integrated with a linear baseline taken from ±0.008 ppm flanks.

| # | δ (ppm) | range (ppm) | mult | J (Hz) | integral | assignment / comment |
|---|---|---|---|---|---|---|
| 1 | 8.127 | 8.079–8.177 | d | 9.6 | 1.09 | major, partner of #10 |
| 2 | 7.997 | 7.970–8.027 | d | 9.5 | 0.14 | minor species **C** |
| 3 | 7.903 | 7.855–7.947 | d | 9.5 | 0.45 | minor species **B** |
| 4 | 7.705 | 7.647–7.757 | d | 8.6 | 1.12 | major, partner of #6 |
| 5 | 7.453 | 7.417–7.497 | d | 8.6 | 0.14 | **C** |
| 6 | 7.315 | 7.275–7.359 | d | 8.55 | 0.93 | major |
| 7 | 7.018 | 6.969–7.059 | d | 8.4 | 0.43 | **B** |
| 8 | 6.930 | 6.900–6.964 | d | 8.6 | 0.14 | **C** |
| 9 | 6.797 | 6.759–6.839 | d | 8.4 | 0.47 | **B** |
| 10 | 6.545 | 6.509–6.595 | d | 9.6 | 0.87 | major |
| 11 | 6.259 | 6.235–6.299 | d | 9.5 | 0.10 | **C** |
| 12 | 6.187 | 6.149–6.229 | d | 9.45 | 0.35 | **B** |
| 13 | 3.327 | 3.147–3.577 | br s | – | 0.54 | H₂O |
| 14 | 2.503 | 2.485–2.521 | quint | 1.8 | 1.00 | DMSO‑d5 |
| 15 | 2.411 | 2.394–2.427 | s | – | 2.91 | CH₃ (≈3H) |
| 16 | 2.346 | 2.330–2.362 | s | – | 2.88 | CH₃ (≈3H) |
| 17 | 1.912 | 1.900–1.924 | s | – | 0.08 | acetic acid |
| 18 | 0.000 | −0.021–0.019 | s | – | 0.28 | TMS (reference) |

**Interpretation / caveats**

* The eight strong doublets pair up unambiguously by their J values into four two‑spin systems: (8.127/6.545, J = 9.6), (7.705/7.315, J = 8.6) — **major**; (7.903/6.187, J = 9.5), (7.018/6.797, J = 8.4) — species **B** (~42 % of major); and (7.997/6.259, 7.453/6.930) — species **C** (~13 %). So the sample is a major component (4 aromatic H as two ortho/3,4‑coupled pairs + two 3H methyl singlets at 2.41/2.35) plus two closely related minor components; B and C are also slightly broader (3–5 Hz), suggesting an exchanging/isomeric set.
* Weak lines at 8.30, 7.96, 7.54, 6.38, 6.02 and at 2.54/2.28 and 2.48/2.22 ppm are ¹³C satellites (±~82 Hz, ~0.5 % each) of the strong doublets and of the two methyls — they are inside the quoted ranges where relevant and not listed separately.
* `zgcppr` with D1 = 2 s + AQ = 2.0 s (4 s recycle) means **partial saturation**: coupled partners that must be exactly 1:1 (e.g. 8.127 vs 6.545) differ by ~25 %. Treat the integrals as ±10–25 %, not as exact proton counts; relative numbers within a narrow δ range are more reliable.

```json
{"peaks": [
 {"shift": 8.127, "range": [8.079, 8.177], "mult": "d", "J": [9.6], "integral": 1.09},
 {"shift": 7.997, "range": [7.970, 8.027], "mult": "d", "J": [9.5], "integral": 0.14},
 {"shift": 7.903, "range": [7.855, 7.947], "mult": "d", "J": [9.5], "integral": 0.45},
 {"shift": 7.705, "range": [7.647, 7.757], "mult": "d", "J": [8.6], "integral": 1.12},
 {"shift": 7.453, "range": [7.417, 7.497], "mult": "d", "J": [8.6], "integral": 0.14},
 {"shift": 7.315, "range": [7.275, 7.359], "mult": "d", "J": [8.55], "integral": 0.93},
 {"shift": 7.018, "range": [6.969, 7.059], "mult": "d", "J": [8.4], "integral": 0.43},
 {"shift": 6.930, "range": [6.900, 6.964], "mult": "d", "J": [8.6], "integral": 0.14},
 {"shift": 6.797, "range": [6.759, 6.839], "mult": "d", "J": [8.4], "integral": 0.47},
 {"shift": 6.545, "range": [6.509, 6.595], "mult": "d", "J": [9.6], "integral": 0.87},
 {"shift": 6.259, "range": [6.235, 6.299], "mult": "d", "J": [9.5], "integral": 0.10},
 {"shift": 6.187, "range": [6.149, 6.229], "mult": "d", "J": [9.45], "integral": 0.35},
 {"shift": 3.327, "range": [3.147, 3.577], "mult": "br s", "J": [], "integral": 0.54},
 {"shift": 2.503, "range": [2.485, 2.521], "mult": "quint", "J": [1.8], "integral": 1.00},
 {"shift": 2.411, "range": [2.394, 2.427], "mult": "s", "J": [], "integral": 2.91},
 {"shift": 2.346, "range": [2.330, 2.362], "mult": "s", "J": [], "integral": 2.88},
 {"shift": 1.912, "range": [1.900, 1.924], "mult": "s", "J": [], "integral": 0.08},
 {"shift": 0.000, "range": [-0.021, 0.019], "mult": "s", "J": [], "integral": 0.28}
]}
```