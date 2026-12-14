## Processing

One pass in MestReNova (Advised Processing → FT, automatic phase ph0 −5.0 / ph1 +2.0, full‑auto Whittaker baseline, reference by solvent). Acquisition from `acqus`: 500 MHz (BF1 499.84), SW 16.03 ppm, TD 32768, NS 16, pulse program **zgcppr** (presaturation, carrier at 2374.1 Hz = 4.75 ppm).

Checks: the 7.26 line carries 13C satellites at ±104.5 Hz (1J = 209 Hz), so CDCl3 is confirmed as solvent and the referencing is sound (axis moved 7.285 → 7.260). A sharp line sits at ≈0.03 ppm (TMS); it implies a 0.03 ppm correction, which I left alone as within referencing noise.

Plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-203607/spectrum.png`
Processed document: `.../1H-mnova-203607/processed.mnova`

Two touch‑ups to the automatic table, both verified on the processed data:

1. **Mnova's auto list missed a 1H multiplet at 4.62 ppm** (S/N ≈ 250, lines 4.60–4.64). It sits 0.13 ppm from the presaturation carrier, so it is partly saturated — its integral is not quantitative.
2. Integrals are relative (no structure supplied). I normalised to the clean, isolated singlet at 0.67 ppm = 3.00 H.

The pattern — 0.67 s, 1.01 s, three methyl doublets at 0.85–0.92, a chain CH3 triplet at 0.89, a 1H olefinic multiplet at 5.37, a 1H CH–O at 4.62, a 2H triplet at 2.28 (J 7.5) and a very large 1.2–1.7 envelope — is that of a **cholesteryl ester of a long‑chain fatty acid** (cholesteryl oleate/linoleate type). That is inference from the spectrum, not an identification you gave me.

## Peak table — 1H NMR (500 MHz, CDCl3)

| δ (ppm) | range (ppm) | mult. | J (Hz) | integral (H) |
|---|---|---|---|---|
| 5.37 | 5.42–5.30 | m (br d) | ≈4.7 | 0.9 |
| 4.62 | 4.68–4.55 | m | – | ~1 (presat‑attenuated) |
| 2.29 | 2.34–2.22 | m (contains t) | 7.5 | 4.2 |
| 1.98 | 2.04–1.92 | m | – | 2.0 |
| 1.84 | 1.89–1.77 | m | – | 3.1 |
| 1.45 | 1.67–1.23 | m (envelope) | – | 43.7 |
| 1.03 | 1.23–0.83 | m (methyls + ring H) | 6.5–6.8 | 26.3 |
| 0.67 | 0.70–0.65 | s | – | 3.00 (ref) |

Resolved fine structure inside 1.23–0.83, from the line positions: 1.01 (s), 0.92 (d, J ≈ 6.5), 0.89 (t, J ≈ 6.8), 0.87 (d, J ≈ 6.5), 0.86 (d, J ≈ 6.5). I did not integrate these individually — they overlap.

Not compound peaks: CDCl3 7.26 (s, with 13C satellites), TMS ≈0.03 (s).

Uncertainty worth stating: the two broad envelopes (1.67–1.23 and 1.23–0.83) carry roughly ±10 % from where the region edges are drawn; the integral sum (≈84 H) is about 5 % above what a C45 cholesteryl ester would require (≈79 H excluding the saturated H3), which is the size of that error. The 5.37 and 4.62 integrals are both suppressed to an unknown degree by the presaturation, so do not use them quantitatively.

```json
{"peaks": [{"shift": 5.37, "range": [5.30, 5.42], "mult": "d", "J": [4.7], "integral": 0.9}, {"shift": 4.62, "range": [4.55, 4.68], "mult": "m", "J": [], "integral": 1.0}, {"shift": 2.29, "range": [2.22, 2.34], "mult": "m", "J": [7.5], "integral": 4.2}, {"shift": 1.98, "range": [1.92, 2.04], "mult": "m", "J": [], "integral": 2.0}, {"shift": 1.84, "range": [1.77, 1.89], "mult": "m", "J": [], "integral": 3.1}, {"shift": 1.45, "range": [1.23, 1.67], "mult": "m", "J": [], "integral": 43.7}, {"shift": 1.03, "range": [0.83, 1.23], "mult": "m", "J": [], "integral": 26.3}, {"shift": 0.67, "range": [0.65, 0.70], "mult": "s", "J": [], "integral": 3.0}]}
```