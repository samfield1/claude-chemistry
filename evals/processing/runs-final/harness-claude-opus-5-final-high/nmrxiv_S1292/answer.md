Processed in MestReNova (one pass, no correction needed).

**Processing applied:** Advised Processing (window/FT/zero-fill) → automatic phase (ph0 −0.1°, ph1 +0.1°) → full-auto Whittaker baseline → referenced on residual CHCl₃, 7.277 → 7.260 ppm → GSD peak picking + automatic multiplet analysis.

**Spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-212826/spectrum.png`
(processed document, openable in Mnova: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-212826/processed.mnova`)

**Checks I read:**
- Solvent confirmed independently of the header: the 7.260 singlet carries ¹³C satellites at ±104.5 Hz (¹J ≈ 209 Hz), so it is CDCl₃ and the reference is sound.
- Sharp singlet at −0.007 ppm, S/N ~20 000. Satellite-confirmed CDCl₃ puts the axis error at −0.000 ppm, which matches the TMS reading (−0.007) and not grease (−0.077). So it is TMS, the axis is already correct, and I left the reference alone.
- TMS and CDCl₃ are excluded from the compound table below.

**Peak table (600 MHz, CDCl₃)**

| Shift (ppm) | Range (ppm) | Mult. | J (Hz) | Integral (rel.) |
|---|---|---|---|---|
| 4.72 | 4.75–4.69 | m | not resolved (envelope ~36 Hz wide) | 1.00 |
| 1.77 | 1.85–1.69 | m | not resolved (envelope ~96 Hz wide) | 2.46 |
| 1.24 | 1.25–1.22 | s | – | 3.67 |

Two things to be straight about:

1. **No J values are extractable** from the 4.72 and 1.77 signals as processed. Both are genuine unresolved multiplets, not mislabelled dd's — their widths (36 and 96 Hz at 600 MHz) are far larger than a single coupling and GSD found no clean line pattern inside them. The 1.24 line is a true sharp singlet (3 Hz window).
2. **Integrals are relative only.** You gave no structure, so I normalised to the 4.72 signal. The ratio 1.00 : 2.46 : 3.67 does not reduce to small whole numbers on its own (×2 gives 2.0 : 4.9 : 7.3; a 9H t-Bu-type assignment for 1.24 would make the others 2.45H and 6.0H). Send me the SMILES and I will rescale the integrals to the true H count, which will also tell us whether the 4.72 multiplet is 1H or 2H.

If you want the couplings, the fastest route is manual multiplet analysis on the 4.72 and 1.77 regions in the saved Mnova document with resolution enhancement (Gaussian/Lorentz–Gauss) — say the word and I will re-run with a resolution-enhancing window instead of the advised exponential one.

```json
{"peaks": [{"shift": 4.72, "range": [4.69, 4.75], "mult": "m", "J": [], "integral": 1.0}, {"shift": 1.77, "range": [1.69, 1.85], "mult": "m", "J": [], "integral": 2.46}, {"shift": 1.24, "range": [1.22, 1.25], "mult": "s", "J": [], "integral": 3.67}]}
```