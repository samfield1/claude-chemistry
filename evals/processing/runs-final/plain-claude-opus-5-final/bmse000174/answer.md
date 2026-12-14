## Processing

| step | what I did |
|---|---|
| read | `./bmse000174/1H` — Bruker 1-D, TD = 32768 (16384 complex), SW = 4807.7 Hz (12.02 ppm), SFO1 = 400.1319 MHz, O1 = 1880.6 Hz, D₂O, 306 K, NS = 1, `zg` |
| digital filter | group-delay removed (DECIM 32 / DSPFVS 12) → 16310 usable complex points |
| apodise / ZF / FT | EM, LB = 0.3 Hz (natural FWHM ≈ 1.5 Hz, AQ = 3.4 s so no resolution loss), zero-fill to 128 k, complex FT, reverse |
| phase | complex-Lorentzian fits to three isolated lines (7.968, 7.945, 2.067) gave a linear phase ramp → **PHC0 = −35.5°, PHC1 = −21.0°**. Residual phase on isolated lines after correction: −1.4°, −0.8°, −0.1° (dispersion-free) |
| baseline | iterative signal-masked 7th-order polynomial over the whole spectrum; blank-region offsets left at ≤0.6 × noise (noise σ ≈ 2.3 × 10²) |
| referencing | carrier set to 4.700 ppm (standard D₂O/HDO convention); independently confirmed by the trace acetate line found at 1.9035 ppm (lit. 1.904) — so δ are good to ±0.005 ppm |

Spectrum (with integral curves and multiplet zooms): **`spectrum.png`** — full window 10.5 → −0.8 ppm, vertical scale ×25 vs. the HDO line, plus four expansions showing the resolved line structure.

## Peaks, multiplicities, J and integrals

J values come from a 1–4 line Lorentzian deconvolution of each multiplet (line spacings in Hz); integrals are region sums of the baseline-corrected real spectrum, normalised so one aromatic proton = 1.00.

| δ (ppm) | region (ppm) | mult | J (Hz) | integral (H) | note |
|---|---|---|---|---|---|
| 7.9565 | 8.000 – 7.910 | d | 9.0 | 1.00 | lines 7.9677 / 7.9451 |
| 7.4675 | 7.505 – 7.437 | dd | 9.0, 2.4 | 1.03 | lines 7.4816/7.4758/7.4592/7.4532 |
| 7.4147 | 7.437 – 7.393 | d | 2.3 | 0.97 | lines 7.4176 / 7.4118 |
| 2.0668 | 2.100 – 2.030 | s | – | 3.08 | CH₃ |
| 4.702 | 4.95 – 4.45 | s (br) | – | 27.5 | residual HDO — solvent, integral not meaningful |

**Reading of the pattern:** the three aromatic protons form one 3-spin system (9.0 Hz ortho shared between 7.957 and 7.468; 2.3–2.4 Hz meta shared between 7.468 and 7.415) — i.e. a 1,2,4-trisubstituted benzene ring, with a 3 H singlet at 2.067 ppm (acetyl/acetamido CH₃). Net stoichiometry 1:1:1:3.

Trace components (not in the table, each ≤4 % of a main proton, integrals in the same 1 H units): 7.672 (d, 8.7) 0.027, 6.549 (dd, 8.9, 2.4) 0.041, 6.444 (d, 2.4) 0.032 — the same substitution pattern shifted ~0.9 ppm upfield, consistent with the free-amine (de-acetylated) analogue; 2.117 (s) 0.089; acetate 1.9035 (s) 0.013; 1.9035/1.8149 region and a sharp line at −0.113 (s, 0.023, silicone-type) are non-analyte.

```json
{"peaks": [{"shift": 7.9565, "range": [8.000, 7.910], "mult": "d", "J": [9.0], "integral": 1.00}, {"shift": 7.4675, "range": [7.505, 7.437], "mult": "dd", "J": [9.0, 2.4], "integral": 1.03}, {"shift": 7.4147, "range": [7.437, 7.393], "mult": "d", "J": [2.3], "integral": 0.97}, {"shift": 2.0668, "range": [2.100, 2.030], "mult": "s", "J": [], "integral": 3.08}, {"shift": 4.702, "range": [4.95, 4.45], "mult": "s", "J": [], "integral": 27.5}]}
```