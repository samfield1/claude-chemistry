## Processing

**Acquisition** (from `acqus`): Bruker `zg`, 600.16 MHz ¹H, D₂O, 298 K, TD = 16384 (8192 complex), SW = 6009.6 Hz (10.01 ppm), AQ = 1.36 s, **NS = 1**, RG = 6.3, DECIM 32 / DSPFVS 12 → digital-filter group delay = 72.125 pts.

**Pipeline**
1. **Group delay** removed exactly as a frequency‑domain phase ramp (`exp(2πi·72.125·k/SI)`) rather than by truncating points — keeps the full 8192 pts and avoids a bogus linear phase.
2. **Apodisation** exponential LB = 0.3 Hz (narrowest true line is 1.55 Hz), first point halved, **zero‑fill to 64 k**, FT.
3. **Phase**: calibrated objectively by complex‑Lorentzian least‑squares fits of the two resolved resonances (free global phase): φ = −10.3° at 1520 Hz and −54.3° at 3418 Hz → strictly linear ⇒ **PHC0 = −110°, PHC1 = +139°**. (Fixing φ anywhere else degrades the fit RMS by 2–6×, so this is well determined.)
4. **Baseline**: asymmetric penalised least‑squares (airPLS‑type, λ = 10⁹) fitted only to signal‑free points. A genuine broad rolling baseline is present from the untamed water.
5. **Axis**: δ from SFO1/BF1 with SR = 0 (no `procs`/`pdata` in the dataset, so no operator reference is available).

**Spectrum:** `spectrum_S1345.png` — full spectrum, a ×40 vertical zoom, and zooms on each integrated region (integration ranges shaded).

## Peak table

Integrals are normalised to the δ 5.695 doublet = 1.00.

| δ (ppm) | range (ppm) | mult. | J (Hz) | integral | LW (Hz) | notes |
|---|---|---|---|---|---|---|
| 5.6953 | 5.655 – 5.740 | d | 1.56 | 1.00 | 1.55 | two equal lines at 3417.30/3418.86 Hz |
| ~4.58 | 4.15 – 4.95 | br s | – | 19.7 | ~150 | **HDO/H₂O solvent**, radiation‑damping‑distorted (flat, split top) — integral meaningless |
| 2.5334 | 2.450 – 2.620 | s | – | 4.70 | 5.9 | strongest solute line; ¹³C satellites visible at ±~57 Hz (0.6 %) |

Measured J from a 2‑Lorentzian fit of the unapodised data: **1.56 ± 0.05 Hz**.

## Caveats worth knowing

- **Only two solute resonances are present above the noise.** Anything between ~4.2 and 4.9 ppm is irretrievably buried under the single‑scan, unsuppressed HDO band (no water suppression in `zg`).
- The 2.533 singlet is intrinsically broader (5.9 Hz) than the 5.695 doublet (1.55 Hz) — consistent with radiation‑damping broadening of a very concentrated line, not with unresolved coupling (multi‑Lorentzian deconvolution gives no stable sub‑structure).
- Integral ratio 4.70 : 1.00 is *not* a clean proton ratio, so these two signals most likely belong to different species/concentrations rather than one molecule.
- **Two sharp features were deliberately excluded as artefacts**: δ 8.372 (LW 1.23 Hz) and δ 3.021 (LW 1.03 Hz). Both are *narrower* than the narrowest real line (1.55 Hz), i.e. essentially truncation‑limited (non‑decaying), and their phases sit 45°/10° off the otherwise perfectly linear phase ramp → receiver spikes, not resonances (NS = 1, so nothing cancels). Their relative integrals would be 0.017 and 0.007.
- Referencing: HDO lands at ~4.58 ppm instead of the expected 4.70 ppm at 298 K. Since no `procs` (SR) is shipped with the raw data, the whole axis may carry a systematic offset of ~0.1 ppm. Shifts are quoted on the raw SFO1/BF1 scale.

```json
{"peaks": [{"shift": 5.6953, "range": [5.655, 5.740], "mult": "d", "J": [1.56], "integral": 1.0}, {"shift": 4.58, "range": [4.15, 4.95], "mult": "br s", "J": [], "integral": 19.7}, {"shift": 2.5334, "range": [2.450, 2.620], "mult": "s", "J": [], "integral": 4.7}]}
```