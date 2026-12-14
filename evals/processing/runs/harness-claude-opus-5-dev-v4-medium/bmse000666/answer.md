## Processing

Bruker 1H, 500 MHz, acetone‑d6. Pipeline run in MestReNova: Advised Processing (apodization → FT → first‑point/DC correction), automatic phase (ph0 −1.1°, ph1 +0.5°), full‑auto Whittaker baseline, then referencing on the residual acetone CH3 (2.067 → 2.050 ppm). A sharp singlet sits at −0.002 ppm, i.e. TMS is independently consistent with that referencing to ~0.002 ppm, so no re‑referencing was applied.

![spectrum](/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-171652/spectrum.png)

Plot and processed document: `.../1H-mnova-171652/spectrum.png`, `processed.mnova`.

## Peak table

No structure was supplied, so integrals are normalized to the aromatic multiplets = 1 H each (they are equal within 1%).

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 10.38 | 10.44–10.31 | br s (exchangeable, NH/OH) | – | 0.4 |
| 8.11 | 8.15–8.09 | d | 7.8 | 1.0 |
| 7.51 | 7.54–7.48 | m (likely d, ~8) | – | 1.0 |
| 7.38 | 7.43–7.34 | m (likely t, ~7.5) | – | 1.0 |
| 7.17 | 7.22–7.13 | m (likely t, ~7.5) | – | 1.0 |
| 2.96 | 2.99–2.91 | s (narrow, unresolved) | – | 1.9 |

Not compound peaks, excluded: 2.05 (residual acetone‑d6 CH3, quintet), 2.48 (trace DMSO), −0.00 (TMS), 8.53 and 8.06 (very weak, <2% — trace impurity or 13C satellite of the 8.11 doublet).

Notes you should weigh:
- The 10.38 signal integrates low (≈0.4 H relative to the aromatics). That is the normal behaviour of an exchangeable NH/OH in acetone‑d6 with partial exchange and broadening, not evidence of a fractional proton.
- The three aromatic multiplets at 7.51/7.38/7.17 are first‑order in appearance but Mnova did not fit J; with an ortho‑disubstituted ring (8.11 d, 7.8 Hz) the expected pattern is d/t/t with ortho J ≈ 7.5–8.0 and meta J ≈ 1.0–1.5. I report them as "m" because the J values were not extracted from these data; a resolution‑enhanced or expanded plot would settle them.
- 2.96 is a single narrow 2 H envelope (2.99–2.91). If the molecule has an ArCH2CH2 chain the partner CH2 would have to be under one of the listed regions, which it is not — so this is most consistent with an isolated CH2 or a coincidentally overlapped pair.

```json
{"peaks": [{"shift": 10.38, "range": [10.44, 10.31], "mult": "br s", "J": [], "integral": 0.4}, {"shift": 8.11, "range": [8.15, 8.09], "mult": "d", "J": [7.8], "integral": 1.0}, {"shift": 7.51, "range": [7.54, 7.48], "mult": "m", "J": [], "integral": 1.0}, {"shift": 7.38, "range": [7.43, 7.34], "mult": "m", "J": [], "integral": 1.0}, {"shift": 7.17, "range": [7.22, 7.13], "mult": "m", "J": [], "integral": 1.0}, {"shift": 2.96, "range": [2.99, 2.91], "mult": "s", "J": [], "integral": 1.9}]}
```