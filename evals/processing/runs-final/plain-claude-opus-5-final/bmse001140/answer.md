## Processing

**Acquisition** (from `acqus`): 1D `zgcppr` (presaturation), ¹H at SFO1 = 499.8424 MHz, SW = 8012.8 Hz (16.03 ppm), TD = 32768 (16384 complex), AQ = 2.04 s, NS = 8, DMSO‑d₆, 298 K, GRPDLY = 67.98.

**Pipeline**
1. **Digital filter**: the 68‑point group delay was removed in the frequency domain (phase ramp `exp(2πi·GRPDLY·k/N)`) rather than by truncation — this leaves no residual linear phase from the filter.
2. **Apodization / FT**: exponential LB = 0.5 Hz, zero‑fill 16k → 64k, complex FT (0.122 Hz/pt).
3. **Phasing**: automatic, but not ACME‑on-everything (the residual H₂O line is ~50× the analyte and dominates any global criterion). Instead I measured the dispersive/absorptive balance (`−arg Σz`, local‑linear‑baselined) of 13 isolated multiplets across 0.8–8.9 ppm and fitted the result linearly: **φ(δ) = −7.38·δ + 204.7°** (≈ −118° first‑order over the sweep). Residual scatter 10°, all multiplets come out pure absorption.
4. **Baseline**: airPLS (λ = 1e4, 8× decimated, interpolated back) on the real spectrum — this flattens the rolling baseline and the broad foot of the water line (mean residual in signal‑free windows ≤ 1e5 vs. peak heights 1e7–1e8). Integration regions additionally get a local linear baseline from their edges (standard practice).
5. **Referencing**: residual DMSO‑d₅ set to 2.500 ppm (axis shifted −0.008 ppm). Noise (σ) = 1.3e3 → S/N ≈ 44 000 for the 0.82 line.

**Spectrum** → saved as `spectrum.png` (full spectrum + two zooms with the integrated regions shaded and integrals annotated). Inline preview (√‑intensity, max‑per‑bin):

```
  (sqrt intensity scale; x: 9.6 -> -0.3 ppm)
  |          #                  # #                              #       ##          #    #
  |          #                  # #                              #       ##          #    #
  |          #                  # #                              #      ###   #     ##    #
  |          #                  # #                              #      ###   #  #  ##    #
  |          #                  # #                              #      ####  #  #  ##    #
  |          #                  # #                              #      ####  #### ####   #
  |       # ##                  # #                              ##     #### ##### ####   ##
  |       # ##               #  # #                              ##     #### ##### ####   ##
  |       # ##               #  # #                              ##     ########## ####   ##
  |       # ##               #  # #                              ##     ###############   ##
  |       # ##               #  # #    #                      ######   #####################
  |       # ##               #  # #    ##                    #######   ######################
  |      #####               #  # ##   ##                    #######   ######################
  |      #########           # ## ##   ##                   #########  ######################
  |      #########        #  ######### ##                   #########  #######################
  |  ## ###########      #################                  #########  #######################     #
  |###################################################################################################
  +---------------------------------------------------------------------------------------------------
        9         8         7         6         5          4         3         2         1        0
```

## Peak table

Integrals normalised so that the mean of the four clean 1H singlets (8.565, 8.516, 6.620, 6.408) = 1.00 H.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) | notes |
|---|---|---|---|---|---|
| 8.894 | 8.872–8.917 | s | – | 0.16 | minor component |
| 8.675 | 8.652–8.698 | s | – | 0.14 | minor component |
| 8.565 | 8.541–8.590 | s | – | 0.95 | |
| 8.516 | 8.492–8.541 | s | – | 0.98 | Δ(8.565/8.516) = 24.5 Hz → two singlets, not a doublet |
| 6.939 | 6.914–6.964 | s | – | 0.18 | minor component |
| 6.620 | 6.590–6.650 | s | – | 1.11 | |
| 6.408 | 6.392–6.422 | s | – | 0.96 | |
| 6.426 | 6.422–6.442 | s | – | 0.04 | shoulder, minor |
| 5.908 | 5.890–5.927 | s | – | 0.11 | minor component |
| 2.647 | 2.547–2.732 | m | lines at 2.718/2.684/2.673/2.650/2.642/2.618 | 2.53 | ≥2 overlapping spin systems |
| **2.423** | 2.362–2.472 | **dd** | **19.0, 8.4** | 1.17 | clean 4‑line pattern (1228.8/1220.3/1209.8/1201.4 Hz); large Jgem → CH₂ next to sp² C |
| 2.183 | 2.137–2.242 | m | ~9, 7, 5 | 1.02 | |
| 2.065 | 1.982–2.137 | m | – | 2.62 | |
| 1.906 | 1.837–1.982 | m | – | 2.12 | |
| 1.734 | 1.640–1.787 | m | 8.4 (main splitting) | 1.16 | |
| 1.546 | 1.492–1.640 | m | – | 1.23 | |
| 1.449 | 1.394–1.492 | m | – | 2.08 | |
| 1.347 | 1.305–1.394 | m | 8.8 (main splitting) | 1.60 | |
| 1.263 | 1.192–1.305 | m | – | 0.59 | |
| 0.817 | 0.792–0.842 | s | – | 3.60 | sharp 3H singlet (CH₃ on quaternary C), FWHM 2.9 Hz |

Σ (excluding minor peaks) ≈ 23.7 H.

**Things you should know before using this table**
- **Solvent/water**: DMSO‑d₅ at 2.500 (unresolved quintet, FWHM 5.9 Hz, ≈2.9 H‑equiv) and a very large residual H₂O at 3.370 (≈48 H‑equiv, 0.4 ppm wide base). They are excluded from the table.
- Two genuine analyte signals sit **on the water wings**: 3.484 (t, J ≈ 7.8 Hz) and 3.262 (m, lines 3.281/3.268/3.258). Their shifts/multiplicities are solid, but the integrals are not quantifiable (local baseline choice flips the sign), so they are omitted from the table/JSON.
- The whole aliphatic region sits on a **broad unresolved hump** (0.6–2.8 ppm, ~1–3e6 intensity, several H‑equivalents). The tabulated integrals use local linear baselines, i.e. they report the *sharp* multiplet areas only; raw (global‑baseline) integrals are 1.3–4× larger in 1.2–2.2 ppm.
- The very intense water line produces ~0.1 % ripple artefacts across the spectrum (visible as pseudo‑peaks at 1e5–3e5 between 9–10 ppm); everything below ~1e6 intensity was treated as artefact and not picked.
- 8.894 / 8.675 / 6.939 / 5.908 (0.1–0.2 H each) are a minor second component/impurity, kept in the list for completeness.

```json
{"peaks": [{"shift": 8.894, "range": [8.872, 8.917], "mult": "s", "J": [], "integral": 0.16}, {"shift": 8.675, "range": [8.652, 8.698], "mult": "s", "J": [], "integral": 0.14}, {"shift": 8.565, "range": [8.541, 8.59], "mult": "s", "J": [], "integral": 0.95}, {"shift": 8.516, "range": [8.492, 8.541], "mult": "s", "J": [], "integral": 0.98}, {"shift": 6.939, "range": [6.914, 6.964], "mult": "s", "J": [], "integral": 0.18}, {"shift": 6.62, "range": [6.59, 6.65], "mult": "s", "J": [], "integral": 1.11}, {"shift": 6.408, "range": [6.392, 6.422], "mult": "s", "J": [], "integral": 0.96}, {"shift": 6.426, "range": [6.422, 6.442], "mult": "s", "J": [], "integral": 0.04}, {"shift": 5.908, "range": [5.89, 5.927], "mult": "s", "J": [], "integral": 0.11}, {"shift": 2.647, "range": [2.547, 2.732], "mult": "m", "J": [], "integral": 2.53}, {"shift": 2.423, "range": [2.362, 2.472], "mult": "dd", "J": [19.0, 8.4], "integral": 1.17}, {"shift": 2.183, "range": [2.137, 2.242], "mult": "m", "J": [], "integral": 1.02}, {"shift": 2.065, "range": [1.982, 2.137], "mult": "m", "J": [], "integral": 2.62}, {"shift": 1.906, "range": [1.837, 1.982], "mult": "m", "J": [], "integral": 2.12}, {"shift": 1.734, "range": [1.64, 1.787], "mult": "m", "J": [], "integral": 1.16}, {"shift": 1.546, "range": [1.492, 1.64], "mult": "m", "J": [], "integral": 1.23}, {"shift": 1.449, "range": [1.394, 1.492], "mult": "m", "J": [], "integral": 2.08}, {"shift": 1.347, "range": [1.305, 1.394], "mult": "m", "J": [], "integral": 1.6}, {"shift": 1.263, "range": [1.192, 1.305], "mult": "m", "J": [], "integral": 0.59}, {"shift": 0.817, "range": [0.792, 0.842], "mult": "s", "J": [], "integral": 3.6}]}
```