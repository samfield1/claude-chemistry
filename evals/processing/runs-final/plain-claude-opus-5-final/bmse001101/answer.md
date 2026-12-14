## 1. What's in the file

| | |
|---|---|
| Nucleus / field | ¹H, SFO1 = 499.8424 MHz (BF1 = 499.84) |
| Solvent / T | CDCl₃, 298.2 K, NS = 40 |
| TD / SW | 2048 (= 1024 complex), 5980.86 Hz = 11.97 ppm, O1 = 2350.75 Hz (centre 4.703 ppm) |
| Digital filter | DSPFVS 20, DECIM 3344, **GRPDLY = 67.99** → 68 leading filter points (first 25 are literally zero, then the acausal ramp) |
| AQ | **0.160 s** → this is the limiting factor (see caveats) |

## 2. Processing applied

1. **Group-delay removal** – left-shift the FID by 68 complex points (the residual 0.013-point fraction was taken out as a linear phase). `nmrglue`'s `remove_digital_filter` chops 69, which costs you a point and ~360° of P1, so I did it by hand.
2. **Apodisation** – EM, LB = 1 Hz, plus a cosine taper over the last 20 % of the FID. The FID is still at ~10 % of its maximum at the end of AQ, so without a taper you get sinc truncation ripples at exactly 6.3 Hz spacing, which are fatal when you then try to read J values. (Linear prediction was tested and rejected — forward LP on the first 500 points predicted the remaining 456 with >85 % error, i.e. too many components for this S/N.)
3. **Zero-fill** to 32 k, FT, first point × 0.5 (DC/baseline).
4. **Phasing** – ACME entropy auto-phase, cross-checked against a minimum-negative-area fit; both converge on **P0 = −150.8°, P1 = −34.3°**. Peak-by-peak phases then lie within ±20°.
5. **Baseline** – cubic smoothing spline through the medians of signal-free windows (−1.25…−0.15, 0.2…0.75, 3.0…6.3, 6.6…7.1, 7.45…10.6 ppm). Residual baseline ≤ ±1.5 σ_noise.
6. Referencing needed no shifting: TMS falls at 0.007 ppm and CHCl₃ at 7.276 ppm as processed.
7. **Multiplicities and J** were taken from a *separate, lightly apodised* spectrum (LB 0.3 Hz + taper) by least-squares **Lorentzian deconvolution** region by region (shared linewidth per region), not by naïve maximum-picking. **Integrals** come from the LB = 1 Hz spectrum above.

Full figure written to `./spectrum.png` (full spectrum + 6 insets, shaded integration regions). Text view:

```
  intensity (sqrt scale)                           <-- delta / ppm -->
                     ||
                     ||
                     ||
                     ||
                     ||
                     ||
                     ||
                     ||              |
     ||              ||||           |
     ||            |||||     |    |
     ||            |||||     |    |            |
     ||            ||||||    |   ||            |                       |
     ||            ||||||    | || ||          |                        |
     ||            ||||||    | || ||          ||                       |
     ||            ||||||    | ||||| |      | |||           |||        |
     ||  |  |      ||||||||  ||||||||||    ||||            |||    |  |||||||||
 | || |  |       |||||||||||||||||||||||||||||| |||    |||||||| | |   |||||||||
 |||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||| ||||||||
 ------------------------------------------------------------------------------
      0              1              2             3              4         7
```
(x axis runs 7.6 → −0.4 ppm, left-to-right = low field to high field is reversed here: the two tall lines on the left are TMS 0.00 and the CH₃ cluster 1.06–1.14; 6.48 and 7.26 are the small ones on the right.)

## 3. Peaks, integrals, multiplicities

Integrals normalised to the isolated 6.477 singlet = 1.00 H. Linewidths: TMS 3.65 Hz, CHCl₃ 3.30 Hz (instrumental).

| δ (ppm) | range (ppm) | mult. | J (Hz) | integral | notes (fit) |
|---|---|---|---|---|---|
| 7.276 | 7.235–7.315 | s | – | 0.26 | **CHCl₃** solvent |
| 6.477 | 6.440–6.520 | s | – | **1.00** | single Lorentzian, W = 4.1 Hz → 1 H |
| 2.727 | 2.630–2.915 | m | ≈10 (dominant) | 2.17 | 6 lines: 1340.9/1349.9/1362.1/1372.2/1381.6/1393.9 Hz → 2 H, not first-order |
| 2.003 | 1.945–2.120 | t (app) | 11.3 | 1.39 | 990.1/1001.0/1012.6 Hz, 1 : 1.5 : 1 → dd with Jgem ≈ Jax; + ~0.2 H overlap 2.04–2.11 |
| 1.917 | 1.880–1.945 | br s | – (<4) | 0.87 | one line, W = 7.5 Hz → allylic/long-range unresolved CH₃ or CH |
| 1.764 | 1.680–1.880 | dd | 13.3, 7.1 | 1.24 | 871.4/878.6/884.7/891.8 Hz |
| 1.598 | 1.540–1.680 | d | 13.9 | 1.14 | 791.9/805.8 Hz, equal areas, W = 4.6 → geminal-only CH₂ proton |
| 1.212 | 1.175–1.460 | m | ≈12.9 (app t core) | 2.08 | 593.0/605.2/618.9 Hz core + broad envelope to 1.37 |
| 1.135 | 1.105–1.175 | s | – | 2.53 | W = 3.66 Hz → **CH₃** |
| 1.083 | 1.074–1.105 | s | – | 1.86 | W = 3.66 Hz → **CH₃** |
| 1.063 | 1.045–1.074 | s | – | 2.57 | W = 3.66 Hz → **CH₃** |
| 0.956 | 0.920–1.015 | br s | – (<4) | 1.03 | one line, W = 7.3 Hz (a CH₃ *doublet* with J ≈ 6.8 would have been resolved – it is not) |
| 0.000 | −0.030–0.030 | s | – | 0.54 | **TMS** reference |

Σ (excluding TMS/CHCl₃) ≈ 17.9 "H-units".

## 4. Caveats you should know about

- **AQ = 0.16 s** is the hard limit here. Intrinsic linewidth is 3.3–3.7 Hz, so couplings below ~4 Hz are simply not resolved — that is why 1.917, 0.956 and 6.477 are reported as (broad) singlets rather than fine multiplets, and why the 2.63–2.92 and 1.18–1.46 envelopes can only be called "m". Quoted J's are ±0.5 Hz.
- **The CH₃ singlets read low.** Three equal-area sharp singlets at 1.063/1.083/1.135 are obviously 3 × CH₃, yet they integrate to ~2.1–2.6 instead of 3.0, while every isolated CH/CH₂ proton (6.477, 1.917, 1.598, 0.956) integrates to 0.87–1.14. Recycle time is only ~2.2 s (D1 = 2 s + AQ), and fast-rotating methyls have the *longest* T₁ in a small molecule, so they are partially saturated. Integrals are therefore **semi-quantitative**; scale the methyls up by ~1.4 if you want H counts (total then ≈ 21–25 H).
- **Not reported as peaks (artefacts):** (i) a cluster of 10–17 %-height features at 9.55–9.95 ppm accompanied by a clearly *negative* lobe at 9.35 ppm — dispersive/non-absorptive, so not a real resonance; (ii) a ladder of sidebands at +9.5, +16, +23, +32, +40 Hz from every intense line (visible on CHCl₃ at 7.29–7.41 and on 6.477 at 6.50–6.56, 10–20 % height, same offsets in Hz for both) — an instrumental/sideband artefact, not J structure. Nothing real exists between 2.95 and 6.44 ppm (max 45 k vs noise σ = 13 k).
- The `acqus` says `PULPROG = hsqcdietgpsisp.2` and the path shows `mvrow`, i.e. this FID looks like it was pulled out of a 2D dataset; that is the most likely origin of the short AQ and of the artefacts above. The data itself behaves like an ordinary absorption-mode 1D (global phase works, TMS and CHCl₃ both present and in phase).

```json
{"peaks": [{"shift": 7.276, "range": [7.235, 7.315], "mult": "s", "J": [], "integral": 0.26}, {"shift": 6.477, "range": [6.44, 6.52], "mult": "s", "J": [], "integral": 1.0}, {"shift": 2.727, "range": [2.63, 2.915], "mult": "m", "J": [], "integral": 2.17}, {"shift": 2.003, "range": [1.945, 2.12], "mult": "t", "J": [11.3], "integral": 1.39}, {"shift": 1.917, "range": [1.88, 1.945], "mult": "br s", "J": [], "integral": 0.87}, {"shift": 1.764, "range": [1.68, 1.88], "mult": "dd", "J": [13.3, 7.1], "integral": 1.24}, {"shift": 1.598, "range": [1.54, 1.68], "mult": "d", "J": [13.9], "integral": 1.14}, {"shift": 1.212, "range": [1.175, 1.46], "mult": "m", "J": [], "integral": 2.08}, {"shift": 1.135, "range": [1.105, 1.175], "mult": "s", "J": [], "integral": 2.53}, {"shift": 1.083, "range": [1.074, 1.105], "mult": "s", "J": [], "integral": 1.86}, {"shift": 1.063, "range": [1.045, 1.074], "mult": "s", "J": [], "integral": 2.57}, {"shift": 0.956, "range": [0.92, 1.015], "mult": "br s", "J": [], "integral": 1.03}, {"shift": 0.0, "range": [-0.03, 0.03], "mult": "s", "J": [], "integral": 0.54}]}
```