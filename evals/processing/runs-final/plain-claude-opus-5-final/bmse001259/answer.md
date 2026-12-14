## 1. Processing

**Acquisition (from `acqus`)**: 500 MHz (SFO1 = 499.8424 MHz), `zgcppr`, CDCl₃, 298 K, TD = 32768 (16384 complex), SW = 8012.8 Hz (16.03 ppm), NS = 16, AQ = 2.045 s, GRPDLY = 67.98.

**Pipeline**
1. Removed the Bruker digital‑filter group delay (67.98 pts).
2. Apodization: EM, LB = 1.0 Hz for the displayed/integrated spectrum (the FID is slightly truncated → sinc wiggles at LB = 0.3 Hz); a Lorentz→Gauss resolution‑enhanced version (LB −2 Hz, GB 0.18) was computed in parallel only for reading line positions/J.
3. Zero‑fill to 128 k, FT, reverse.
4. **Phasing**: automatic entropy minimisation (ACME) → PH0 = −92.0°, PH1 = −196.6°. Cross‑checked independently by taking the phase of the complex spectrum at 11 strong peaks and fitting it linearly (gives −110°/−173°, refined by a negative‑lobe penalty to −91.9°/−196.6°) — same answer, so the phase is solid.
5. **Baseline**: median/spline baseline corrector (window 40 pts); residual baseline < 0.01 % of the tallest line, noise σ ≈ 6.5 × 10³ (CH₃ line S/N ≈ 2 × 10⁵).
6. **Referencing**: TMS line set to 0.000 ppm (shift −0.0397 ppm). This independently puts residual CHCl₃ at **7.265 ppm** ✓ (two consistent references).

Figure written to **`spectrum.png`** (full spectrum with shaded integral regions + 4 zooms, each with its resolution‑enhanced trace). Text sketch:

```
FULL  (12.6 → −0.4 ppm)                                    CH3
                                                            █
   OH/NH                              Ar-H                  █
   ██                                █    █                 █                   TMS
   ██                               ██  █ █                 █        █ █        █
  ███                            ██████████ █        ██  ██ █  █  █ ████ ████  ███
 ─────────────────────────────────────────────────────────────────────────────────────
  12.6      11.0      9.3      7.7      6.1      4.5      2.8      1.2      −0.4

AROMATIC/OH ZOOM (12.3 → 6.9)
     █                                                            █
   █ █                                                     █  ██     █   █
   █ ██                                                    █ ███     ██  █
█  ████                                                 █ ██████ ██ ███ ███ █
 ──────────────────────────────────────────────────────────────────────────────
  12.3   11.6    11.0    10.3    9.6     8.9     8.2     7.6     6.9
```

Peak picking was done at ~20σ; the weak satellite families were identified and **excluded** from the table because they are ¹³C satellites of the main lines (CH₃ at 2.457: satellites ±63.9 Hz → ¹J_CH = 127.7 Hz, 0.55 % each; 7.079: ±80 Hz → ¹J_CH = 160 Hz), as are the symmetric low‑level wiggles around the sharp lines (FID truncation).

## 2. Peak table

Integrals normalised to the 7.802 doublet = 1.00 H.

| # | δ (ppm) | range (ppm) | mult | J (Hz) | integral | H (inferred) | note |
|---|---------|-------------|------|--------|----------|--------------|------|
| 1 | 12.106 | 12.16–12.06 | s | – | 0.86 | 1 | sharp (w½ ≈ 1.5 Hz) H‑bonded OH/NH |
| 2 | 11.994 | 12.05–11.95 | s | – | 0.83 | 1 | idem |
| 3 | 7.802 | 7.85–7.76 | d | 7.4 | 1.00 | 1 | |
| 4 | 7.659 | 7.72–7.640 | t (dd) | 7.9 (8.1, 7.8) | 1.10 | 1 | tail overlaps #5 |
| 5 | 7.627 | 7.640–7.59 | d | 1.1 | 0.95 | 1 | narrow doublet (long‑range J) |
| 6 | 7.277 | 7.30–7.25 | d | 8.2 | 0.89 | 1 | CHCl₃ (7.265) removed by 3‑line Lorentzian deconvolution |
| 7 | 7.079 | 7.12–7.04 | br s | – | 0.94 | 1 | w½ ≈ 3.3 Hz, no resolved J even after resolution enhancement |
| 8 | 2.457 | 2.49–2.42 | s | – | 3.74 | 3 | CH₃ (¹J_CH = 127.7 Hz from satellites) |

**Not analyte signals** (relative to the same 1 H unit): CHCl₃ 7.265 (s, 0.30), H₂O 1.595 (br, 0.42), aliphatic impurity 1.250 (0.61) and 0.78–1.10 (0.14), silicone grease 0.073 (0.11), TMS 0.000 (0.57), trace 3.930 (0.08).

**Caveats:** with d1 = 2 s + AQ 2 s the recovery is incomplete, so the integrals carry a ±5–10 % T₁ bias — that is why the two sharp downfield singlets read 0.85 and the fast‑relaxing CH₃ reads 3.74 rather than exactly 1/1/3. Peaks 4 and 5 overlap, so their 1.10/0.95 split depends on where the boundary (7.640 ppm, the valley) is drawn; the combined 7.59–7.72 region integrates to 2.05 (2 H).

```json
{"peaks": [{"shift": 12.106, "range": [12.06, 12.16], "mult": "s", "J": [], "integral": 0.86}, {"shift": 11.994, "range": [11.95, 12.05], "mult": "s", "J": [], "integral": 0.83}, {"shift": 7.802, "range": [7.76, 7.85], "mult": "d", "J": [7.4], "integral": 1.0}, {"shift": 7.659, "range": [7.64, 7.72], "mult": "t", "J": [7.9], "integral": 1.1}, {"shift": 7.627, "range": [7.59, 7.64], "mult": "d", "J": [1.1], "integral": 0.95}, {"shift": 7.277, "range": [7.25, 7.3], "mult": "d", "J": [8.2], "integral": 0.89}, {"shift": 7.079, "range": [7.04, 7.12], "mult": "br s", "J": [], "integral": 0.94}, {"shift": 2.457, "range": [2.42, 2.49], "mult": "s", "J": [], "integral": 3.74}]}
```