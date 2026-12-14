Done. Here's the whole workflow and what came out of it.

## Processing

From `acqus`: 500 MHz (SFO1 = 499.8423 MHz), SW = 6493.5 Hz (12.99 ppm), TD = 19478 (9739 complex), AQ = 1.49 s, D1 = 2 s, NS = 16, `zg`, CDCl₃, 298 K, GRPDLY = 67.99.

1. **Read + digital filter**: removed the Bruker group delay (67.99 pts) and the trailing zero block → 9672 complex points.
2. **Apodisation**: 90°-shifted sine-bell squared (cos²) — FID was still at ~1 % of max at the end, so a plain exponential either left truncation wiggles or destroyed the 0.9–2.4 Hz splittings. Resulting linewidth of a sharp singlet: **1.05 Hz**.
3. **Zero-fill to 64k → FT** (0.099 Hz/pt).
4. **Phase**: automatic entropy minimisation (ACME), converged from many starts to **p0 = +112.8°, p1 = −313.3°** (the big p1 is the residual fractional group delay). Cross-checked against phases obtained from the complex integrals of 7 isolated multiplets → same answer.
5. **Baseline**: signal-masked 5th-order polynomial; verified with an independent airPLS fit — integrals agreed to <1 %. Residual baseline offset ≈ 0.1 σ_noise; S/N of the tallest line ≈ 4×10⁴.
6. **Referencing**: TMS → 0.000 ppm (residual CHCl₃ then falls at 7.271).

**Spectrum: `spectrum_full.png`** (full spectrum with shaded integral regions + 12 zoom panels). Inline sketch (log intensity):

```
|                                              █                                            █
|    █     █    █        ██                    █                                            █
|    █     █   ███       ██                   ██                               █            █
|    █     █  ████       ██                  ████                         █    █   █       ████
|  █████ ███ ███████   █████        █        ████            █ █   █  █  ███  ██   ██   ███████
|█ █████ ███████████  ██████   █    █        ████ █ ██       █ █   █  █  █████████ ██   █████████
+      |          |         |          |          |         |          |          |         |
       8          7         6          5          4         3          2          1         0   ppm
```

Multiplicities/J came from constrained multi-Lorentzian deconvolution (shared linewidth, linear local baseline); integrals are direct sums over the listed windows with flanking local baseline.

## Peak table

δ scaled so the five aromatic/olefinic CH = 1 H on average.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral | assignment |
|---|---|---|---|---|---|
| 8.148 | 8.095–8.205 | d | 9.78 | 1.10 | H-4 |
| 7.594 | 7.555–7.635 | d | 2.41 | 0.93 | H-2′ |
| 7.271 | 7.253–7.292 | s | – | 0.17 | CHCl₃ (residual solvent) |
| 7.118 | 7.085–7.160 | d (br, barely resolved) | 0.9 | 0.83 | H-8 |
| 7.024 | 6.980–7.070 | dd | 2.40, 0.9 | 1.09 | H-3′ |
| 6.266 | 6.225–6.310 | d | 9.78 | 1.05 | H-3 |
| 4.273 | 4.215–4.335 | s | – | 3.98 | OCH₃ |
| 1.716 | 1.700–1.740 | br s | – | 0.14 | H₂O |
| 1.251 | 1.230–1.275 | br s | – | 0.13 | aliphatic impurity (grease) |
| 0.846 | 0.780–0.910 | m | – | 0.09 | aliphatic impurity |
| 0.000 | −0.045–0.045 | s | – | 3.74 | TMS (reference, 12 H) |

Notes worth knowing:
- **Identity**: the pattern (AB pair J = 9.78 Hz at 8.15/6.27, furan-type pair J = 2.4 Hz, lone ring singlet, aryl-OCH₃ at 4.27) is **bergapten (5-methoxypsoralen)**. ¹³C-satellite spacings support it: ¹J(CH) = 145 Hz for the 4.27 singlet (Ar–OCH₃) and 204 Hz for the 7.594 proton (α-furan CH); the TMS satellites give 120 Hz as a sanity check.
- **Integrals are only semi-quantitative**: `zg` with D1 = 2 s + AQ 1.5 s (3.5 s recycle) partially saturates the slowly relaxing isolated CH's, so the expected 1:1:1:1:1:3 reads as 1.10 : 0.93 : 0.83 : 1.09 : 1.05 : 3.98 — H-8 (no close neighbour, longest T₁) is lowest, the fast-relaxing OCH₃ is inflated by ~30 %. Normalising OCH₃ = 3 H would instead push all CH's to ~0.6–0.8 H.
- All peaks carry a small low-field "foot" (~2–4 % at ±0.015 ppm) from imperfect shims; integration windows were set wide enough to capture it. Trace peaks at 7.99, 7.80, 6.85, 6.45, 6.10 (~0.01 H each) are a ~1 % minor furocoumarin impurity; 4.125/2.05 are traces of ethyl acetate, 5.306 is CH₂Cl₂.

```json
{"peaks": [{"shift": 8.148, "range": [8.095, 8.205], "mult": "d", "J": [9.78], "integral": 1.1, "assignment": "H-4"}, {"shift": 7.594, "range": [7.555, 7.635], "mult": "d", "J": [2.41], "integral": 0.93, "assignment": "H-2'"}, {"shift": 7.271, "range": [7.253, 7.292], "mult": "s", "J": [], "integral": 0.17, "assignment": "CHCl3 (residual solvent)"}, {"shift": 7.118, "range": [7.085, 7.16], "mult": "d (br)", "J": [0.9], "integral": 0.83, "assignment": "H-8"}, {"shift": 7.024, "range": [6.98, 7.07], "mult": "dd", "J": [2.4, 0.9], "integral": 1.09, "assignment": "H-3'"}, {"shift": 6.266, "range": [6.225, 6.31], "mult": "d", "J": [9.78], "integral": 1.05, "assignment": "H-3"}, {"shift": 4.273, "range": [4.215, 4.335], "mult": "s", "J": [], "integral": 3.98, "assignment": "OCH3"}, {"shift": 1.716, "range": [1.7, 1.74], "mult": "br s", "J": [], "integral": 0.14, "assignment": "H2O"}, {"shift": 1.251, "range": [1.23, 1.275], "mult": "br s", "J": [], "integral": 0.13, "assignment": "aliphatic impurity"}, {"shift": 0.846, "range": [0.78, 0.91], "mult": "m", "J": [], "integral": 0.09, "assignment": "aliphatic impurity"}, {"shift": 0.0, "range": [-0.045, 0.045], "mult": "s", "J": [], "integral": 3.74, "assignment": "TMS (reference)"}]}
```