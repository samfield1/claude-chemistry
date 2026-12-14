# Processing

**Acquisition** (from `acqus`): Bruker 400 MHz (SFO1 = 400.1319 MHz), `zg`, **NS = 1**, TD = 32768, SW = 4807.7 Hz (12.02 ppm), AQ = 3.41 s, D2O, 306 K, carrier on water.

**Pipeline**
1. **Digital filter** – group delay (DSPFVS 12 / DECIM 32 → 72.1 pts) removed by frequency-shift.
2. **Apodisation / FT** – EM, LB = 0.3 Hz, zero-fill 32k → 128k (0.037 Hz/pt), FT.
3. **Phasing** – per-multiplet optimum phases measured on 10 isolated multiplets (minimum negative-lobe criterion), then fitted vs. frequency → **PH0 = −21.7°, PH1 = −79.9°** (residual per-peak phase ≤ ±10°, negative-lobe fraction ≤ 2 %).
4. **Baseline** – signal-masked, bin-median cubic spline (45 knots). Blank regions are flat to ±0.6σ (σ = 150, i.e. 0.005 % of the HDO peak).
5. **Referencing** – sharp singlet at the right-hand edge set to **0.00 ppm** (internal DSS/TSP). This self-consistently puts HDO at 4.792, acetate at 1.904 and 1-propanol at 0.881/1.535/3.546 — the water-carrier value (4.700) was 0.094 ppm off.

Figures written to the work dir: **`spectrum_overview.png`** (full + ×36 with integral regions shaded) and **`spectrum_zooms.png`** (10 expansions). Text preview (√-intensity, `*` = HDO, 8σ cut-off):

```
                                                        **                                |                                                                     
                                                        **                                |                                                                     
                                | |                     **                                |                                                                     
                                | |                     **                                |                       |                                             
                                | |                     **    *                           |                       |                                             
                                | |                     **    *                           |                       |                                             
                                | |                     ***   *                           |                       |                    |                        
                                |||                     ***   *|                  |       |                       |                   ||                        
                               ||||                    ****   *|                  |       |                       |                   ||                        
       |                       ||||                    *****  *|                 ||       |                       ||      |           ||                        
    || |                       ||||                    ****** *|                 ||       ||                      ||     ||           ||                ||      
    |||||                      |||||                   ********|||              ||      |||                      ||     |||          |||               ||      
+---------+---------+---------+---------+---------+---------+---------+---------+---------+---------+---------+---------+---------+---------+---------+---------
7.7       7.2       6.7       6.2       5.7       5.2       4.7       4.2       3.7       3.2       2.7       2.2       1.7       1.2       0.7       0.2
```

**Peak picking / J's** – lines were fitted with the *empirical* lineshape taken from the acetate singlet (the shim is poor: FWHM ≈ 1.8 Hz with a +1…+8 Hz pedestal), so multiplicities/J's come from model fits, not raw maxima. **Integrals** are straight sums over the stated ranges on the baseline-corrected spectrum (the 4.51 multiplet, which sits on the HDO skirt, used a local linear baseline). Normalised to the ring-diene = 4H. Internal check: 1-propanol gives 3.00 : 1.83 : 1.97 for its 3H:2H:2H — so integrals are good to ~±5 %.

# Peak table

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) | assignment |
|---|---|---|---|---|---|
| 7.24–7.46 (c. 7.35) | 7.22–7.47 | m | – | 0.72 | aromatic impurity (≈5H ⇒ ~14 mol %, likely phenylpyruvate) |
| 6.025 | 5.975–6.13 | dd | 10.1, 1.7 | 2.07 | prephenate H2/H6 |
| 5.923 | 5.84–5.975 | dd | 10.3, 3.1 | 1.93 | prephenate H3/H5 |
| 4.792 | 4.60–5.05 | s | – | ≈45 | **HDO (solvent)** |
| 4.511 | 4.47–4.56 | tt | 2.9, 1.7 | 0.93 | prephenate H4 (CH–OH) |
| 3.546 | 3.48–3.62 | t | 6.6 | 0.34 | 1-propanol OCH2 |
| 3.130 | 3.06–3.19 | s | – | 1.55 | prephenate CH2 (pyruvyl) |
| 1.904 | 1.84–1.975 | s | – | 0.54 | acetate (3H ⇒ ~18 mol %) |
| 1.535 | 1.44–1.63 | sext | 7.1 | 0.32 | 1-propanol CH2 |
| 0.881 | 0.80–0.96 | t | 7.4 | 0.52 | 1-propanol CH3 |
| 0.000 | −0.06–0.06 | s | – | 0.09 | DSS/TSP reference |

Notes
- The 2:2:1:2 pattern (dd 10.3 ring-cis, dd 10.1/1.7, tt 2.9/1.7 for the carbinol H) is exactly the AA′BB′X of a 4-hydroxycyclohexa-2,5-diene — i.e. **prephenate** (matches the dataset path).
- The CH2 singlet integrates **1.55 H, not 2 H**, and carries a satellite line 9.3 Hz (0.023 ppm) upfield at 3.106 (≈16 % of the main line). That is the expected isotope shift of the **CHD isotopomer**: the pyruvyl α-CH2 has partly exchanged with D2O. The two sub-integrals are 1.18 (3.115–3.19) + 0.37 (3.06–3.115).
- The two vinyl windows share a boundary at 5.975; because of the asymmetric lineshape tails their split is slightly window-dependent. A constrained two-dd lineshape fit over 5.84–6.13 gives their areas as 1.025 : 1.000, confirming 2H + 2H.
- Trace, unassigned: ~5.21 (0.03 H, 10σ) and a broad hump under the water skirt (4.55–4.65); with NS = 1 these are at the credibility limit.
- Everything else in 0–10 ppm is flat to <8σ; no exchangeable-NH/OH signals (D2O).

```json
{"peaks": [{"shift": 7.35, "range": [7.22, 7.47], "mult": "m", "J": [], "integral": 0.72}, {"shift": 6.025, "range": [5.975, 6.13], "mult": "dd", "J": [10.1, 1.7], "integral": 2.07}, {"shift": 5.923, "range": [5.84, 5.975], "mult": "dd", "J": [10.3, 3.1], "integral": 1.93}, {"shift": 4.792, "range": [4.6, 5.05], "mult": "s", "J": [], "integral": 44.89}, {"shift": 4.511, "range": [4.47, 4.56], "mult": "tt", "J": [2.9, 1.7], "integral": 0.93}, {"shift": 3.546, "range": [3.48, 3.62], "mult": "t", "J": [6.6], "integral": 0.34}, {"shift": 3.13, "range": [3.06, 3.19], "mult": "s", "J": [], "integral": 1.55}, {"shift": 1.904, "range": [1.84, 1.975], "mult": "s", "J": [], "integral": 0.54}, {"shift": 1.535, "range": [1.44, 1.63], "mult": "sext", "J": [7.1], "integral": 0.32}, {"shift": 0.881, "range": [0.8, 0.96], "mult": "t", "J": [7.4], "integral": 0.52}, {"shift": 0.0, "range": [-0.06, 0.06], "mult": "s", "J": [], "integral": 0.09}]}
```