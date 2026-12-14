## Processing

| step | what I did |
|---|---|
| read | Bruker `fid` + `acqus`: 1H, 400.13 MHz (SFO1 = 400.131881), SW = 4807.7 Hz, TD = 32768 (16384 cplx), AQ = 3.41 s, **NS = 1**, D2O, 306 K, `zg` |
| digital filter | DSPFVS 12 / DECIM 32 → removed the 74‑point group delay (`remove_digital_filter`) |
| window | exponential, LB = 0.5 Hz (FID is fully decayed by ~14 k points, so no truncation) |
| zero‑fill / FT | 16384 → 65536 points, complex FT, reverse |
| phase | PH0 = −29.0°, PH1 = −32.6° (entropy/negative‑penalty minimisation on the solute regions only, so the enormous HDO line can't bias it) |
| baseline | asymmetric‑least‑squares (λ = 10⁸, p = 5·10⁻⁴) on the water‑clipped spectrum; residual baseline rms ≈ 130 (SNR ≈ 1200 on the 7.88 line) |
| reference | **no internal standard (no DSS/TSP) is present**, so I referenced the carrier/HDO line to 4.70 ppm (O1 = 1880.6 Hz sits exactly on the water line; 4.70 ppm is the HDO shift at 306 K). All shifts therefore carry a common ±0.02–0.03 ppm systematic uncertainty. |

**Spectrum: `./spectrum.png`** (full view + 6 expansions). Text preview, 11× vertical, water off‑scale:

```
                                                               |            <- HDO 4.70
       |                |                                      |
       |                |                                      |                            |
       |                |                                      |                            |         |
       |                |                                      |                            |        ||
       |                |                                      |      |                    ||| ||   ||||
------------------------------------------------------------------------------------------------------------
     8                 7                6                 5                 4                3          ppm
```

Everything else in the spectrum is solvent artefacts or traces: HDO spinning sidebands at 4.62–4.64 / 4.75–4.80 (RO = 20 Hz, ≈0.1 % of water), plus trace singlets at 1.78 and 3.22 ppm (< 2 % of a 1H line). Nothing is hidden under the water line at the 1 % level.

## Peaks, integrals, multiplet analysis

Integrals are region sums of the baseline‑corrected spectrum, normalised to the 7.884 line = 1.00 (total = **8.95 ≈ 9 H**, ±3 %). J values come from Lorentzian multiplet fits (intrinsic linewidth 1.7–2.1 Hz); the two aromatic lines need two components (rms 0.8 % vs 3.7 % for a single line), so the 1.2 Hz splitting is a real long‑range coupling, not a doubled species — the dd's fit fine with no extra splitting.

| # | δ (ppm) | region (ppm) | mult | J (Hz) | ∫ (H) |
|---|---|---|---|---|---|
| 1 | 7.884 | 7.840–7.930 | d | 1.2 | 1.00 |
| 2 | 6.921 | 6.885–6.955 | d | 1.2 | 0.99 |
| 3 | 4.334 | 4.285–4.375 | dd | 8.6, 4.8 | 0.98 |
| 4 | 3.07 | 2.975–3.155 | m (2 overlapping multiplets) | 15.2, 4.8 (for the dd component) | 2.99 |
| 5 | 2.883 | 2.825–2.935 | dd | 15.2, 8.7 | 1.01 |
| 6 | 2.541 | 2.455–2.615 | m (2nd order) | ≈6.1, 6.4, 9.6 (line spacings) | 1.98 |

Notes on the two "m" entries:

- **#4 (3H)** deconvolutes cleanly into a 1H **dd at 3.038, J = 15.2, 4.8 Hz** (1.04 H) plus a 2H multiplet centred at ~3.07. Peaks 3/4/5 are a textbook **ABX**: a 3‑spin simulation with δX 4.334, δA 3.038, δB 2.883, J(AB) = −15.16, J(AX) = 4.76, J(BX) = 8.71 Hz reproduces both the 4.33 and 2.88 multiplets to 1.4–1.6 % rms, including the AB roofing (observed inner/outer intensity 1.58 vs 1.49 predicted).
- **#6 (2H)** is genuinely second order — an 8‑line symmetric pattern about 2.5411 ppm at ±3.07, ±9.42, ±19.03, ±25.64 Hz with relative intensities 1.00 : 0.35 : 0.098 : 0.049 (8‑Lorentzian fit, rms 2 %). The four inner lines are a perfect AB quartet (J = 6.35 Hz, Δν = 10.8 Hz, predicted intensity ratio 0.33 vs 0.35 observed); first‑order dd/t/AA'BB' models all fail (≥7 % rms), so I'm reporting it as **m** rather than inventing a first‑order J.

Tentative structural read (not asked for, so treat as a hint): 2 aromatic H as a mutual 1.2 Hz pair = a **4‑substituted imidazole** (H2 7.884 / H5 6.921), plus a His‑type **ABX** (αCH 4.334, βCH₂ 3.038/2.883, J_gem 15.2) and two more CH₂'s (2H at ~3.07, 2H at 2.541) — i.e. a histidine‑containing dipeptide such as carnosine (9 non‑exchangeable H, which matches the integral total exactly).

```json
{"peaks": [{"shift": 7.884, "range": [7.840, 7.930], "mult": "d", "J": [1.2], "integral": 1.00},
           {"shift": 6.921, "range": [6.885, 6.955], "mult": "d", "J": [1.2], "integral": 0.99},
           {"shift": 4.334, "range": [4.285, 4.375], "mult": "dd", "J": [8.6, 4.8], "integral": 0.98},
           {"shift": 3.07,  "range": [2.975, 3.155], "mult": "m", "J": [15.2, 4.8], "integral": 2.99},
           {"shift": 2.883, "range": [2.825, 2.935], "mult": "dd", "J": [15.2, 8.7], "integral": 1.01},
           {"shift": 2.541, "range": [2.455, 2.615], "mult": "m", "J": [], "integral": 1.98}]}
```