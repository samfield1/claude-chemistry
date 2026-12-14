## Processing

| step | what I did |
|---|---|
| read | `nmrglue.bruker.read` → TD = 32768 (16384 complex), SW = 8012.8 Hz, SFO1 = 499.8424 MHz, DMSO‑*d6*, `zgcppr` (water presat), NS = 8, D1 = 2 s |
| digital filter | `remove_digital_filter` (GRPDLY = 67.98) |
| window | exponential, LB = 0.3 Hz (lines are 1–2 Hz wide, so almost no broadening) |
| zero‑fill / FT | 16 k → 64 k points, first point ×0.5, complex FT + reverse |
| phase | I picked the 8 strongest lines, measured the phase of each complex integral and fitted it linearly vs. index → **p0 = −95.8°, p1 = −194.5°** (residuals ≤ 7°). After correction every line is ≥ 99.3 % absorptive, so no manual touch‑up needed. |
| baseline | peak regions masked (3σ + 200‑pt dilation), cubic smoothing spline through the remaining 90 % of points, subtracted. Residual baseline offset ≈ 0, rms ≈ 1.2×10⁵ (peak max 5.9×10⁸, S/N ≈ 10⁴). |
| reference | TMS lands at 0.0005 ppm – axis already correct, no shifting applied |

**Spectrum:** `./spectrum.png` (full 10 → −0.6 ppm trace plus zooms on the five analyte multiplets)

```
                    #                                                         <- 4.29
                    #                                      #                      ^8.04
         #          #                #                     #                     9.10 / 6.34
         #          #                ##     #              #        #        #    5.69 / 3.37 / 2.50 / 0.00
  10 ppm ──────────────────────────────────────────────────────────── -0.6 ppm
```

## Peaks, multiplicities, J and integrals

Peak picking: `find_peaks` at >8σ, line positions refined by parabolic interpolation; integration by summation over the stated windows (windows widened until the running integral plateaued, <0.3 % change). Integrals normalised to the 9.10 ppm singlet = 1.00.

| δ (ppm) | integration range (ppm) | mult. | J (Hz) | integral (rel.) | nominal H | note |
|---|---|---|---|---|---|---|
| 9.1026 | 9.06 – 9.15 | s | – | 1.00 | 1 | FWHM 1.7 Hz |
| 8.0410 | 7.99 – 8.09 | s | – | 0.67 | 1 | FWHM 1.1 Hz |
| 6.3387 | 6.29 – 6.39 | s | – | 0.91 | 1 | FWHM 2.2 Hz |
| 5.6921 | 5.645 – 5.740 | t (1 : 2 : 1) | 6.13 | 1.06 | 1 | X–H coupled to the 4.29 CH₂ |
| 4.2926 | 4.245 – 4.340 | d | 5.98 | 2.62 | 2 | CH₂ of a –CH₂–XH (X = O/N) group |
| 3.3722 | 3.30 – 3.45 | s | – | 0.37 | – | residual H₂O (presaturated) |
| 2.5077 | 2.44 – 2.56 | quintet | 1.71 (²J₍H,D₎) | 0.29 | – | DMSO‑*d₅* |
| 0.0005 | −0.06 – 0.06 | s | – | 0.11 | – | TMS reference |

Notes worth flagging:

- The 6.13 Hz triplet at 5.69 and the 5.98 Hz doublet at 4.29 are mutually coupled → an isolated **–CH₂–XH** fragment (X = OH or NH) attached to a carbon bearing no protons. The other three signals are sharp singlets.
- **The integrals are not strictly quantitative.** No integer scaling fits all five lines better than ~25 %. That is expected here: the pulse program is `zgcppr` (continuous water presaturation) with only D1 = 2 s + AQ = 2.05 s, so (i) exchangeable OH/NH protons lose intensity by saturation transfer from the presaturated water and (ii) slowly relaxing CH protons are partly saturated. The pattern observed (the single C–H₂ group at full intensity, the four candidate NH/OH signals at 0.5–0.8 H) is consistent with 9.10, 8.04, 6.34 and 5.69 all being exchangeable. For true integrals you'd want a `zg30` with D1 ≥ 5·T₁ and no presaturation.
- Small (0.3–1.4 % height) symmetric satellites flank each of the strong lines (e.g. 8.24/7.84 about 8.04, 6.50/6.17 about 6.34) — modulation/presat sidebands, not real resonances; excluded from the table. Trace impurities at 2.37, 2.09 and 0.90 ppm are <0.15 % each.
- Nothing above noise beyond 9.5 ppm (checked for broad NH humps with an 800‑pt smoother), so no further exchangeable signals were missed.

```json
{"peaks": [{"shift": 9.103, "range": [9.06, 9.15], "mult": "s", "J": [], "integral": 1.00, "assignment": "CH/NH (1H)"}, {"shift": 8.041, "range": [7.99, 8.09], "mult": "s", "J": [], "integral": 0.67, "assignment": "CH/NH (1H)"}, {"shift": 6.339, "range": [6.29, 6.39], "mult": "s", "J": [], "integral": 0.91, "assignment": "CH/NH (1H)"}, {"shift": 5.692, "range": [5.645, 5.740], "mult": "t", "J": [6.13], "integral": 1.06, "assignment": "XH of CH2-XH (1H)"}, {"shift": 4.293, "range": [4.245, 4.340], "mult": "d", "J": [5.98], "integral": 2.62, "assignment": "CH2 (2H)"}, {"shift": 3.372, "range": [3.30, 3.45], "mult": "s", "J": [], "integral": 0.37, "assignment": "residual H2O"}, {"shift": 2.508, "range": [2.44, 2.56], "mult": "quint", "J": [1.71], "integral": 0.29, "assignment": "DMSO-d5"}, {"shift": 0.000, "range": [-0.06, 0.06], "mult": "s", "J": [], "integral": 0.11, "assignment": "TMS"}]}
```