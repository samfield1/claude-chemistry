# Processing

**Raw data:** Bruker 1D ¹H, `TD = 32768` (16384 complex), `SW = 8012.8 Hz` (16.03 ppm), `SFO1 = 499.8423 MHz`, `BF1 = 499.84 MHz`, DMSO‑d₆, 298 K, NS = 32, `GRPDLY = 67.98`.

Pipeline (nmrglue):

1. **Digital‑filter removal** (group‑delay 68 pts) → 16315 complex pts.
2. **Apodization** EM, lb = 0.3 Hz (FID decays to ~0.1 % → no truncation wiggles).
3. **Zero‑fill** to 64 k, **FT**, reverse → 0.122 Hz/pt.
4. **Phasing**: 2‑D grid + Nelder–Mead minimisation of a negative‑lobe penalty → **p0 = −103.5°, p1 = −174.0°** (nmrglue convention, ramp over the whole window). Checked per‑peak antisymmetry — lines are pure absorption.
5. **Baseline**: robust iterative cubic LSQ‑spline (knots ≈ 0.5 ppm) fitted to signal‑free window medians (2.5 σ rejection). Residual baseline mean ≈ 0 ± 2×10⁴ over 10→−3 ppm (noise rms = 1.7×10⁴, S/N ≈ 8.6×10⁴).
6. **Referencing**: carrier (O1/BF1) axis gives TMS at 0.005 ppm and DMSO‑d₅ at 2.509 ppm — i.e. the axis is already correct to <0.005 ppm, no SR shift applied.

Figure written to **`spectrum.png`** (full spectrum + red integral trails, 7 expansions, aliphatic blow‑up). Quick in‑chat view (√‑scaled bin maxima, 7.7→−0.2 ppm):

```
|                                                      #                                                         |
|                                                     ###     #                                                  |
|                                                     ###     #            #                                     |
|                                                     ###     #            #                                     |
|                                                     ###     #            #                                     |
|                                                     ###     #            #                                     |
|                                                     ###     #            #                                     |
|                                                     ###     #            #                                     |
|                 #     ##                            ###     #            #                                     |
|                 #     ##                           ####     #            #                                     |
|     ##          #     ##                           ####     #           ##                                     |
|     ##          #   ####     #                 ##  ####     #           ##                                  #  |
|     ##          #   ####     #                 ##  ####     #          ### #                                #  |
|     ##          #   ####     #                 ##  ####     #          ######    #                          #  |
|     ##          #   ####     #                 ##########   #          ######   ###                        ##  |
++-------+-------+-------+-------+-------+-------+-------+-------+-------+-------+-------+-------+-------+-------+
 7.7     7.1     6.6     6.0     5.4     4.9     4.3     3.8     3.2     2.6     2.1     1.5     0.9     0.4
      ArH  ArH  OCH2O  CH    CH              3×OCH3  HDO   NCH3+CH2  CH2         CH2          TMS
```

Peak picking: `find_peaks` on the real spectrum, then every satellite group was checked — the weak lines at ±(72–82) Hz from each strong line (0.4–0.6 % intensity) are **¹³C satellites**, not signals. Integrals were taken over windows widened until convergence (±20–25 Hz; the lines sit on a ~2 Hz‑wide pedestal), and normalised to **1 H = 8.50×10⁹** (median of six isolated 1 H multiplets, spread 0.98–1.05).

# Peak table

| # | δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) | assignment hint |
|---|---------|-------------|------|--------|--------------|-----------------|
| 1 | 7.273 | 7.224–7.323 | d | 8.3 | 1.02 | ArH (ortho pair) |
| 2 | 6.478 | 6.427–6.527 | s | – | 0.91 | isolated ArH |
| 3 | 6.157 | 6.107–6.207 | d | 8.3 | 0.99 | ArH (ortho pair, shielded) |
| 4 | 6.013 | 5.964–6.010 | d | 1.0 | 1.00 | O–CH**H**–O (AB) |
| 5 | 6.006 | 6.010–6.057 | d | 1.0 | 1.10 | O–C**H**H–O (AB) |
| 6 | 5.539 | 5.489–5.589 | d | 4.2 | 1.00 | O–CH (lactone) |
| 7 | 4.240 | 4.190–4.290 | d | 4.2 | 0.98 | N–CH (coupled to #6) |
| 8 | 3.959 | 3.916–3.999 | s | – | 2.82 (≈3) | OCH₃ |
| 9 | 3.872 | 3.839–3.916 | s | – | 2.67 (≈3) | OCH₃ |
| 10 | 3.806 | 3.766–3.839 | s | – | 3.06 (≈3) | OCH₃ |
| 11 | 2.433 | 2.395–2.485 | s (+ overlapping m) | – | 4.16 (≈3 H s + ≈1 H m) | N–CH₃ + one CH₂ H |
| 12 | 2.552 | 2.525–2.605 | m | ~5–6 (app.) | 1.16 | CH₂ |
| 13 | 2.287 | 2.245–2.335 | m | ~4 (app.) | 1.05 | CH₂ |
| 14 | 1.878 | 1.836–1.912 | m | ~4.2 (app.) | 1.00 | CH₂ |

**Σ = 22.9 H ≈ 23 H.**

Not analyte (excluded): DMSO‑d₅ **2.509** (quintet, J ≈ 1.8 Hz), HDO **3.35** (br s, ≈2.7 H‑equiv), TMS **0.005** (s). A very broad, shallow hump at 12.1–12.45 ppm integrates to only 0.006 H — baseline/artefact, not a signal.

**Caveats:** (i) D1 = 2 s only (`zgcppr`, 32 scans), so integrals are semi‑quantitative — the isolated aromatic singlet (#2, 0.91 H) is likely slightly saturated; (ii) 2.39–2.61 ppm is a congested region sitting next to residual DMSO, so the split of #11 into 3 H (s) + 1 H (m) comes from lineshape deconvolution, not clean integration; (iii) the three OCH₃ windows are limited by their 33 Hz spacing, so each reads 2.7–3.1 H although the block 3.77–4.00 totals 8.6 H (≈9 H).

The pattern (3 × OCH₃ s, N‑CH₃ s, O–CH₂–O AB with J ≈ 1 Hz, one ArH s, an ortho ArH pair J = 8.3 Hz, a CH–CH pair with J = 4.2 Hz, 4 aliphatic CH₂ protons; C₂₂H₂₃NO₇ = 23 H) is exactly that of **noscapine (narcotine)** — consistent with the `NSC_5366` tag on the directory.

```json
{"peaks": [
  {"shift": 7.273, "range": [7.224, 7.323], "mult": "d", "J": [8.3], "integral": 1.02},
  {"shift": 6.478, "range": [6.427, 6.527], "mult": "s", "J": [], "integral": 0.91},
  {"shift": 6.157, "range": [6.107, 6.207], "mult": "d", "J": [8.3], "integral": 0.99},
  {"shift": 6.013, "range": [5.964, 6.010], "mult": "d", "J": [1.0], "integral": 1.00},
  {"shift": 6.006, "range": [6.010, 6.057], "mult": "d", "J": [1.0], "integral": 1.10},
  {"shift": 5.539, "range": [5.489, 5.589], "mult": "d", "J": [4.2], "integral": 1.00},
  {"shift": 4.240, "range": [4.190, 4.290], "mult": "d", "J": [4.2], "integral": 0.98},
  {"shift": 3.959, "range": [3.916, 3.999], "mult": "s", "J": [], "integral": 2.82},
  {"shift": 3.872, "range": [3.839, 3.916], "mult": "s", "J": [], "integral": 2.67},
  {"shift": 3.806, "range": [3.766, 3.839], "mult": "s", "J": [], "integral": 3.06},
  {"shift": 2.433, "range": [2.395, 2.485], "mult": "s + m (overlap)", "J": [], "integral": 4.16},
  {"shift": 2.552, "range": [2.525, 2.605], "mult": "m", "J": [], "integral": 1.16},
  {"shift": 2.287, "range": [2.245, 2.335], "mult": "m", "J": [], "integral": 1.05},
  {"shift": 1.878, "range": [1.836, 1.912], "mult": "m", "J": [], "integral": 1.00}
]}
```