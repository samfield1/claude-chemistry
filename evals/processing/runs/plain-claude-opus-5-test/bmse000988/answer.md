## Processing

**Acquisition** (from `acqus`): Bruker, `zgcppr`, BF1 = 499.84 MHz (SFO1 499.8424), SW = 8012.82 Hz (16.03 ppm), TD = 32768 (16 384 complex), NS = 8, DMSO‑*d*₆, 298 K, GRPDLY = 67.98 (digital filter).

**Pipeline**
1. Read FID, removed the digital‑filter group delay (exact fractional shift applied as a linear phase in the frequency domain).
2. Apodisation: 0.3 Hz exponential (lines are ~0.8–1.5 Hz wide, so almost no broadening), zero‑fill 16 k → 64 k, first point ×0.5, FT.
3. **Phasing**: ACME auto‑phase, then refined by fitting absorption/dispersion‑mixed Lorentzians to 6 isolated lines spread over 0–12.3 ppm and nulling the fitted dispersion angle. Residual phase error is now **≤ 1°** everywhere (checked at 0.00, 1.06, 2.67, 3.41, 10.26, 12.25 ppm).
4. **Baseline**: asymmetric‑least‑squares (airPLS, λ = 10⁹). Signal‑free windows now sit at ≤0.02 % of the tallest peak.
5. **Referencing**: internal TMS set to 0.000 ppm (the DMSO‑*d*₅ quintet then falls at 2.511, i.e. within 0.011 ppm of the 2.50 literature value).

Resolution check: fitted FWHM = 0.77 Hz on TMS, 1.1–1.5 Hz on the aromatic lines — fully resolved multiplets.

Saved: **`spectrum.png`** (full spectrum + ×33 vertical blow‑up + 7 multiplet insets).

```
#
                                                                   #      #
                                                                   #      #
                                                                   #      #
                                                                   #      #
                                                                   #      #
                                                                   #      #
                                     #                             #  #   #
      #                #             #     #                     #  #  #   #
      #                #             #     ##                     #  #  #   #
      #                #             #     ##                    ##  #  #   ##
      #                #             #     ##                    ##  ## #  ###        #
      ##               ##            #     ##                    ##  ## #  ###   #    #
  ##  ###              ##       ##  ##   ####                    ## ###### ###  #     #
----------------------------------------------------------------------------------------
13      12       11       10      9       8       7      6      5      4      3      2      1      0  ppm
```
(√‑intensity sketch; the two tallest lines at 3.41 and 2.67 are H₂O and the CH₃ singlet.)

## Peak table

Integrals normalised so that each of the three aromatic CH multiplets = 1.00 H. *J* values from Lorentzian deconvolution of each multiplet (line spacings in Hz).

| δ (ppm) | integrated range (ppm) | mult. | *J* (Hz) | integral | → H |
|---|---|---|---|---|---|
| 12.247 | 12.18 – 12.31 | s (br, exch.) | – | 0.93 | 1 |
| 10.261 | 10.20 – 10.32 | s (exch.) | – | 0.87 | 1 |
| 7.581 | 7.540 – 7.612 | d | 8.8 | 0.98 | 1 |
| 6.868 | 6.838 – 6.892 | d | 2.0 | 1.01 | 1 |
| 6.763 | 6.720 – 6.800 | dd | 8.8, 2.1 | 1.01 | 1 |
| 3.812 | 3.765 – 3.845 | t | 8.8 | 2.21 | 2 |
| 3.127 | 3.085 – 3.165 | t | 8.8 | 2.21 | 2 |
| 2.667 | 2.635 – 2.690 | s | – | 3.13 | 3 |

**Total ≈ 11 H.**

Notes
- The 8.85/2.05 Hz ortho/meta pattern (d / dd / d) is a clean **1,2,4‑trisubstituted benzene**; the two mutually coupled triplets (*J* = 8.8 Hz, A₂X₂) are a **–CH₂CH₂–** unit, the large vicinal *J* being typical of a five‑membered ring. Plus one CH₃ singlet and two exchangeable protons.
- The two exchangeable singlets integrate slightly low (0.87–0.93) — normal for OH/NH (exchange + saturation transfer); they are 1 H each.
- **Not from the analyte** (excluded from the table): H₂O 3.414 (br s, ≈9.3 rel. — the `zgcppr` presaturation sat at 4.75 ppm and missed it), DMSO‑*d*₅ 2.511 (quint, *J*(H,D) = 1.74, 0.51), TMS 0.000 (s), 1.057 (t, *J* = 7.0, ~0.05 — ethanol CH₃).
- A minor congener/rotamer at ~4–7 % gives satellite sets at 7.674 (d, 8.8), 6.916 (d, 2.1), 6.846/6.838 (dd), 3.931, 3.012/2.983, 2.712, plus broad exchangeables at 12.11/12.15 and 12.56–12.78.

```json
{"peaks": [{"shift": 12.247, "range": [12.18, 12.31], "mult": "s", "J": [], "integral": 0.93}, {"shift": 10.261, "range": [10.20, 10.32], "mult": "s", "J": [], "integral": 0.87}, {"shift": 7.581, "range": [7.540, 7.612], "mult": "d", "J": [8.8], "integral": 0.98}, {"shift": 6.868, "range": [6.838, 6.892], "mult": "d", "J": [2.0], "integral": 1.01}, {"shift": 6.763, "range": [6.720, 6.800], "mult": "dd", "J": [8.8, 2.1], "integral": 1.01}, {"shift": 3.812, "range": [3.765, 3.845], "mult": "t", "J": [8.8], "integral": 2.21}, {"shift": 3.127, "range": [3.085, 3.165], "mult": "t", "J": [8.8], "integral": 2.21}, {"shift": 2.667, "range": [2.635, 2.690], "mult": "s", "J": [], "integral": 3.13}]}
```