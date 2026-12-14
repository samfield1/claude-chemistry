Processing complete. Here's what I did and what came out.

## Processing

**Acquisition** (from `acqus`): 499.84 MHz ¹H, DMSO‑d6, `zgcppr` (presat at carrier = 4.700 ppm), NS=32, TD=32768 (16384 complex), SW = 8012.8 Hz (16.03 ppm), GRPDLY = 67.984.

1. **Digital filter**: rather than truncating the FID (which leaves ~1 point of residual delay = ~360° of linear phase), I removed the group delay *exactly* as a frequency‑domain linear phase of 67.984 points.
2. **Window/FT**: EM 0.3 Hz, zero‑fill to 64k, complex FT.
3. **Phasing**: fitted complex Lorentzians (phase as a free parameter) to 6 isolated multiplets spanning 1.2–7.7 ppm, then fitted the phase vs. δ: φ = −232.88° + 12.13°·δ → **p0 = −232.9°, p1 = +194.5°** across the sweep. Re‑fitting after correction gives residual phases of −2…+1° (one 4.8°). Two independent checks (lineshape‑symmetry minimisation, complex region integrals) agreed.
4. **Baseline**: airPLS (λ=1e6). This removed a broad roll (humps near 8.0 and 9.4 ppm, ~0.5% of peak height — confirmed to be baseline, not resonances, since they have no dispersive counterpart). Signal‑free windows now have |mean| ≤ 1×10⁵ vs. 2.9×10⁸ for the tallest analyte line (≤0.04%); narrow‑line heights changed <2%.
5. **Reference**: residual DMSO lands at 2.5085 and HDO at 3.368 ppm — already correct to ≤0.01 ppm, so no shift applied.

Noise = 1.8×10⁴; SNR ≈ 16 000 on the 3.99 singlet. Spectrum (full + 10 zoom panels, integrated regions shaded, integrals annotated): **`spectrum.png`**.

The pattern identifies the sample as **daunorubicin** (NSC 82151 / CID 30323): OCH₃ s 3.99, COCH₃ s 2.28, 5′‑CH₃ d 1.16 (J 6.5) with its H5′ quartet at 4.21, and the H10 geminal AB quartet (J 18.3).

**Integral scale**: 1 H = 1.609×10⁶ area units, found by integer‑matching the 14 strongest multiplet integrals; assuming OCH₃ = 3H exactly gives the same value to 0.3%.

## Peak table

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 7.900 | 7.96–7.82 | m (H1+H2 overlapped, fwhm 13 Hz) | – | 2.16 |
| 7.654 | 7.76–7.56 | d | 7.5 | 1.08 |
| 6.145 | 6.19–6.10 | s (minor) | – | 0.09 |
| 5.549 | 5.60–5.51 | s | – | 0.98 |
| 5.480 | 5.51–5.41 | d | 6.0 | 0.92 |
| 5.294 | 5.35–5.21 | br s | – | 0.96 |
| 4.928 | 5.00–4.84 | br s | – | 0.61 |
| 4.213 | 4.29–4.14 | q | 6.6 | 0.90 |
| 3.986 | 4.06–3.92 | s | – | 3.01 |
| 3.59 + 3.53 | 3.70–3.45 | m (2 overlapping) | – | 1.98 |
| 2.931 / 2.901 | 3.00–2.83 | AB (each d), Δν 14.8 Hz | 18.3 | 2.15 |
| 2.319 | 2.345–2.300 | s (minor) | – | 0.40 |
| 2.283 | 2.300–2.221 | s | – | 2.72 |
| 2.130 | 2.22–2.00 | m | – | 1.98 |
| 1.885 | 1.97–1.81 | ddd | 12.5, 12.5, 3.7 | 0.99 |
| 1.689 | 1.78–1.63 | dd (br) | 12.4, 4.3 | 1.01 |
| 1.164 | 1.22–1.10 | d | 6.45 | 3.10 |
| 1.131 | 1.145–1.103 | d (minor) | 6.6 | 0.33 |
| 1.081 | 1.103–1.051 | d (minor) | 6.4 | 0.17 |
| 3.368 | 3.45–3.25 | s — **HDO** | – | 26.2 |
| 2.509 | 2.60–2.42 | m — **DMSO‑d5**, quintet unresolved | – | 2.72 |

Analyte total ≈ 25.5 H.

**Caveats worth knowing:**
- The two phenolic OH of daunorubicin (≈13.2/14.0 ppm) are **outside** the acquired window (12.72 → −3.32 ppm); the rising edge at 12.5–12.7 ppm is their foot, so I did not peak-pick it.
- Presaturation sits at the carrier, 4.700 ppm — the 4.93 signal is only 115 Hz away and is partly saturated, which is why it integrates 0.61 rather than 1.0.
- The 3.45–3.70 region carries ~2% of its area from the HDO tail (I fitted and checked the water wing explicitly).
- Sharp lines lose ~5–10% of their Lorentzian tails at these window edges; treat integrals as ±10%. Several broad lines (7.90, 4.93, 3.59, fwhm 8–13 Hz) are unresolved multiplets, hence "m/br s" with no J.

```json
{"peaks": [{"shift": 7.900, "range": [7.82, 7.96], "mult": "m", "J": [], "integral": 2.16}, {"shift": 7.654, "range": [7.56, 7.76], "mult": "d", "J": [7.5], "integral": 1.08}, {"shift": 6.145, "range": [6.10, 6.19], "mult": "s", "J": [], "integral": 0.09}, {"shift": 5.549, "range": [5.51, 5.60], "mult": "s", "J": [], "integral": 0.98}, {"shift": 5.480, "range": [5.41, 5.51], "mult": "d", "J": [6.0], "integral": 0.92}, {"shift": 5.294, "range": [5.21, 5.35], "mult": "br s", "J": [], "integral": 0.96}, {"shift": 4.928, "range": [4.84, 5.00], "mult": "br s", "J": [], "integral": 0.61}, {"shift": 4.213, "range": [4.14, 4.29], "mult": "q", "J": [6.6], "integral": 0.90}, {"shift": 3.986, "range": [3.92, 4.06], "mult": "s", "J": [], "integral": 3.01}, {"shift": 3.560, "range": [3.45, 3.70], "mult": "m", "J": [], "integral": 1.98}, {"shift": 2.916, "range": [2.83, 3.00], "mult": "AB", "J": [18.3], "integral": 2.15}, {"shift": 2.319, "range": [2.300, 2.345], "mult": "s", "J": [], "integral": 0.40}, {"shift": 2.283, "range": [2.221, 2.300], "mult": "s", "J": [], "integral": 2.72}, {"shift": 2.130, "range": [2.00, 2.22], "mult": "m", "J": [], "integral": 1.98}, {"shift": 1.885, "range": [1.81, 1.97], "mult": "ddd", "J": [12.5, 12.5, 3.7], "integral": 0.99}, {"shift": 1.689, "range": [1.63, 1.78], "mult": "dd", "J": [12.4, 4.3], "integral": 1.01}, {"shift": 1.164, "range": [1.10, 1.22], "mult": "d", "J": [6.45], "integral": 3.10}, {"shift": 1.131, "range": [1.103, 1.145], "mult": "d", "J": [6.6], "integral": 0.33}, {"shift": 1.081, "range": [1.051, 1.103], "mult": "d", "J": [6.4], "integral": 0.17}, {"shift": 3.368, "range": [3.25, 3.45], "mult": "s", "J": [], "integral": 26.2}, {"shift": 2.509, "range": [2.42, 2.60], "mult": "m", "J": [], "integral": 2.72}]}
```