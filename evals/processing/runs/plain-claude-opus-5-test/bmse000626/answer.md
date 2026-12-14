# Processing

**Acquisition (from `acqus`):** 1H, `zgpr` (presat), SFO1 = 499.8423 MHz, SW = 7002.8 Hz (14.01 ppm), TD = 32768 (16384 complex), NS = 4, TE = 300 K, D1 = 1 s.

**Pipeline**
1. **Group delay** – Bruker digital filter removed exactly in the frequency domain (DECIM 24, DSPFVS 12 → grpdly 70.167), so no fractional-point phase roll is left in the FID.
2. **Window/FT** – 0.3 Hz exponential apodization, zero-fill 16k → 64k, complex FT, reverse.
3. **Phasing** – PH0 = −89.1°, PH1 = −51.0°. Found by minimizing the negative-lobe area, then independently cross-checked by minimizing multiplet antisymmetry (gave −89.1/−51.0 vs −90.7/−46.8 → agree to ~2°, so phase is well determined).
4. **Baseline** – iterative 5th-order polynomial fitted to the 83 % of points classified as signal-free. Residual noise σ ≈ 2.1×10³ (OCH₃ S/N ≈ 9000).
5. **Referencing** – `acqus` says `SOLVENT=D2O`, but the spectrum is unambiguously **DMSO-d₆**: a CD₂H quintet with J(H,D) = 1.8 Hz at 2.5075 ppm, plus an observable indole NH at 10.6 and a broad NH₂ at 1.35. I calibrated the residual DMSO to 2.500 ppm (−0.0075 ppm vs the carrier-based axis).

**Spectrum:** `spectrum.png` – full spectrum with the integral regions shaded and integrals labelled, plus zoom panels on the NH, aromatic, OCH₃, CH₂CH₂ and NH₂ regions.

Peak positions/J were refined by Lorentzian deconvolution of each multiplet; integrals are plain sums over the stated windows, normalized so the **mean aromatic CH = 1.00**.

# Peak table

| δ (ppm) | range (ppm) | mult | J (Hz) | integral | assignment |
|---|---|---|---|---|---|
| 10.626 | 10.50–10.76 | br s (w½ 7.9 Hz) | – | 1.21 | indole N**H** |
| 7.216 | 7.150–7.285 | d | 8.7 | 1.00 | H-7 |
| 7.076 | 7.030–7.125 | d | 2.3 | 0.98 | H-2 (J to NH) |
| 6.985 | 6.945–7.030 | d | 2.4 | 1.08 | H-4 |
| 6.703 | 6.640–6.775 | dd | 8.7, 2.5 | 0.94 | H-6 |
| 3.752 | 3.700–3.810 | s | – | 3.57 | OC**H₃** |
| 2.800 | 2.762–2.860 | t (app.) | 7.1 | 2.53 | Ar-C**H₂** |
| 2.713 | 2.655–2.762 | t (app.) | 7.1 | 2.64 | C**H₂**NH₂ |
| 2.500 | 2.470–2.545 | quint | 1.8 | 0.11 | DMSO-d₅ (solvent) |
| 1.347 | 1.150–1.560 | br s (w½ 47 Hz) | – | 1.81 | N**H₂** |

Notes:
- The 2.80/2.71 pair is a **second-order AA′BB′** pattern (Δν/J ≈ 6): each half is a roofed, non-1:2:1 "triplet", so 7.1 Hz is the apparent spacing, not a clean first-order J.
- **Integrals are not T1-quantitative**: D1 = 1 s + AQ 2.34 s ⇒ 3.3 s recycle. The slow-relaxing aromatic CH's are partly saturated, which is why OCH₃ reads 3.57 (true 3H) and the CH₂CH₂ sums to 5.16 (true 4H). Proton counts: NH 1H, 4 × ArH 1H, OCH₃ 3H, 2 × CH₂ 2H, NH₂ 2H.
- Consistent with **5-methoxytryptamine** in DMSO-d₆ (5-methoxy, 3-substituted indole: d 8.7 / dd 8.7,2.5 / d 2.4 / d 2.3).
- Also present, each ≲1 %: a broad water hump at ~3.3–3.4 and trace sharp lines at 7.38, 7.36, 6.89, 6.87, 6.85, 6.83, 6.55, 3.89, 3.61, 3.18, 2.92, 2.59 ppm (not integrated).

```json
{"peaks": [{"shift": 10.626, "range": [10.50, 10.76], "mult": "br s", "J": [], "integral": 1.21}, {"shift": 7.216, "range": [7.150, 7.285], "mult": "d", "J": [8.7], "integral": 1.0}, {"shift": 7.076, "range": [7.030, 7.125], "mult": "d", "J": [2.3], "integral": 0.98}, {"shift": 6.985, "range": [6.945, 7.030], "mult": "d", "J": [2.4], "integral": 1.08}, {"shift": 6.703, "range": [6.640, 6.775], "mult": "dd", "J": [8.7, 2.5], "integral": 0.94}, {"shift": 3.752, "range": [3.700, 3.810], "mult": "s", "J": [], "integral": 3.57}, {"shift": 2.800, "range": [2.762, 2.860], "mult": "t", "J": [7.1], "integral": 2.53}, {"shift": 2.713, "range": [2.655, 2.762], "mult": "t", "J": [7.1], "integral": 2.64}, {"shift": 2.500, "range": [2.470, 2.545], "mult": "quint", "J": [1.8], "integral": 0.11}, {"shift": 1.347, "range": [1.150, 1.560], "mult": "br s", "J": [], "integral": 1.81}]}
```