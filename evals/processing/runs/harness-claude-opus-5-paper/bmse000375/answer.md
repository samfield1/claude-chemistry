## Processing (what I actually did)

Raw data: 16 384 complex points, SW = 7002.8 Hz (14.01 ppm), SFO1 = 499.8423 MHz, NS = 4, PULPROG = zgpr, AQ = 2.33 s, DECIM 24 / DSPFVS 12.

1. **Digital filter** removed (group delay 70.17 pts, nmrglue `remove_digital_filter`).
2. **Apodisation** EM, lb = 0.5 Hz, zero-filled to 128 k. The FID is truncated (sharp lines, ~11 % residual amplitude at the end of AQ), so with lb = 0.3 Hz there are visible sinc wiggles at ±0.4 Hz multiples; 0.5 Hz suppresses them without washing out the 2 Hz splittings. Measured linewidth 0.97 Hz FWHM (lb = 0.3).
3. **Phase**: p0 = 34.2°, p1 = −53.8°, obtained by fitting a complex Lorentzian to the two isolated singlets (0.035 ppm and 7.30 ppm); residual phase 0.0° on both. Autophase (ACME) and a naive two-point fit both left 15–25° of dispersion on the methyls, which showed up as ±1 × 10⁵ wings around them — that is why I fitted instead.
4. **Baseline**: signal-masked piecewise median + smoothing; residual baseline in the blank windows (0.18–0.52, 1.10–1.22, 2.6–3.4, 5.2–7.0, 7.5–9.0 ppm) is ≤ 0.01 % of the tallest peak.
5. **Referencing**: the sharp singlet at +0.035 ppm on the raw axis set to 0.000. Independent check: the other sharp singlet then lands at **7.269 ppm** = residual CHCl₃ (7.26). Two references agree to 0.01 ppm.
6. S/N of the tallest line ≈ 1.8 × 10⁴.

Spectrum plot (processed from the FID, same pipeline, 18 H normalisation): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-1H-135413.png`

Two things you should know before reading the table:

- **`acqus` says SOLVENT = D2O, and that is wrong, or at least not what is in the tube.** There is no HDO line at 4.7 ppm (integral ≈ 0.02 H), there is a sharp 7.27 singlet and a sharp 0.00 singlet. That is CDCl₃ + TMS. (zgpr was used, but presaturation does not make a 50 mM water line vanish completely.)
- **Integrals are normalised so the whole aliphatic envelope (0.655–2.43 ppm) = 18 H.** No structure was given, so this is a choice; on this scale the clean one-proton multiplet at 2.35 comes out at 0.90 H, which is self-consistent. If you prefer, multiply every integral by 1.11 to put that multiplet at exactly 1.00 H.

## Peak table

| δ (ppm) | range (ppm) | mult | J (Hz) | ∫ (H) | note |
|---|---|---|---|---|---|
| 7.27 | 7.33–7.20 | s | – | 0.13 | residual CHCl₃ |
| 2.35 | 2.42–2.27 | ddd | 12.9, 4.1, 2.0 | 0.90 | 8 lines resolved; region also holds 0.12 H of minor-species lines at 2.28–2.32 |
| 1.98 | 2.19–1.78 | m | – | 5.30 | continuous envelope, sub-maxima 2.05, 2.01, 1.98, 1.96, 1.91 |
| 1.65 | 1.78–1.60 | m | – | 0.41 | |
| 1.49 | 1.52–1.44 | m | – | 0.05 | |
| 1.36 | 1.44–1.23 | m | – | 1.86 | two overlapping axial-CH₂ multiplets |
| 1.010 | 1.065–0.985 | d | 6.4 | 2.81 | |
| 0.913 | 0.985–0.905 | d | 6.8 | 2.60 | |
| 0.852 | 0.905–0.800 | d | 6.8 | 3.80 | overlapped on its upfield side |
| 0.786 | 0.800–0.755 | d | 6.8 | 0.14 | minor component |
| 0.72 | 0.755–0.655 | m | – | 0.13 | minor component |
| 0.00 | 0.04–−0.04 | s | – | 0.13 | TMS (excluded from the 18 H sum) |

Compound regions sum to 18.0 H. The methyl doublet integrals do not come out at exactly 3.00 each because the three doublets overlap and each has a companion doublet ~2.4 Hz upfield at 10–20 % intensity (verified as real lines, not truncation wiggles: the companion/main height ratio grows with lb instead of shrinking).

**Inference, not verified:** the pattern — three CH₃ doublets (6.8, 6.8, 6.4 Hz), a 1 H ddd at 2.35 with J = 12.9/4.1/2.0, a 5–6 H envelope at 1.8–2.2, 2 H at 1.36, 18 H total, in CDCl₃ — is that of menthone (2-isopropyl-5-methylcyclohexan-1-one), with ~10–15 % of a closely related second species (isomenthone/epimer: the companion methyl doublets plus the extra lines at 2.28–2.32). The 2.35 ddd is the equatorial H-6 (²J = 12.9, ³J = 4.1, W-coupling 2.0). I have not confirmed the identity of bmse000375 against BMRB, so treat the assignment as a hypothesis; the table above does not depend on it except through the 18 H normalisation.

```json
{"peaks": [
  {"shift": 7.27, "range": [7.20, 7.33], "mult": "s", "J": [], "integral": 0.13},
  {"shift": 2.35, "range": [2.27, 2.42], "mult": "ddd", "J": [12.9, 4.1, 2.0], "integral": 0.90},
  {"shift": 1.98, "range": [1.78, 2.19], "mult": "m", "J": [], "integral": 5.30},
  {"shift": 1.65, "range": [1.60, 1.78], "mult": "m", "J": [], "integral": 0.41},
  {"shift": 1.49, "range": [1.44, 1.52], "mult": "m", "J": [], "integral": 0.05},
  {"shift": 1.36, "range": [1.23, 1.44], "mult": "m", "J": [], "integral": 1.86},
  {"shift": 1.01, "range": [0.985, 1.065], "mult": "d", "J": [6.4], "integral": 2.81},
  {"shift": 0.91, "range": [0.905, 0.985], "mult": "d", "J": [6.8], "integral": 2.60},
  {"shift": 0.85, "range": [0.800, 0.905], "mult": "d", "J": [6.8], "integral": 3.80},
  {"shift": 0.79, "range": [0.755, 0.800], "mult": "d", "J": [6.8], "integral": 0.14},
  {"shift": 0.72, "range": [0.655, 0.755], "mult": "m", "J": [], "integral": 0.13},
  {"shift": 0.00, "range": [-0.04, 0.04], "mult": "s", "J": [], "integral": 0.13}
]}
```