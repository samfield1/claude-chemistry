## Processing

| step | what I did |
|---|---|
| read | Bruker `fid`, TD = 32768 (16384 complex), SW = 4807.69 Hz (12.015 ppm), SFO1 = 400.13188 MHz, D₂O, 306 K, `zg`, NS = 1 |
| group delay | DSPFVS 12 / DECIM 32 → GRPDLY = 72.125. Removed **exactly** in the frequency domain (`exp(2πi·grpdly·k/N)`) rather than by truncating 72 points — the truncated version left a spurious ≈ –75° first-order phase |
| apodise / zero-fill | 0.3 Hz exponential (lines are ~1.1 Hz wide, AQ = 3.4 s, no truncation), zero-fill 16k → 64k (0.073 Hz/pt) |
| FT + phase | Phased by fitting a complex Lorentzian + complex linear baseline to 4 isolated lines (fit residual < 1 %) and linear-regressing their phases → **p0 = –76.6°, p1 = +14.7°**. (ACME autophase was fooled by the enormous HDO line and returned p1 = –102°; I discarded it.) |
| baseline | peak-masked (5σ, dilated) window-median + cubic-spline baseline. Residual baseline is flat: mean ≈ 0 ± 3 in all blank regions, noise σ = 140 |
| reference | the sharp 9H singlet at the extreme upfield end (DSS/TSP-d₄ internal standard) set to **0.000 ppm** → axis shifted +0.145 ppm (+58 Hz) from the carrier-based axis. Note this puts HDO at 4.846 ppm (slightly high for the stated 306 K); if instead you reference HDO to 4.70, subtract 0.145 ppm from every shift below |

**Spectrum: `spectrum_bmse000094.png`** (full spectrum + aromatic zoom with shaded integral regions + ×60 satellite view + reference peak).

## What's in the spectrum

Only **two** analyte resonances, both sharp 1H singlets at 8.085 and 8.005 ppm (Δ = 31.8 Hz), in a 1.00 : 1.00 ratio (0.992 ± 0.003), S/N ≈ 1950 each, FWHM 1.32 / 1.37 Hz. Nothing else above 3σ anywhere from 0.3–7.7 ppm. Two aromatic CH singlets with no other non-exchangeable protons = a heteroaromatic like a purine H2/H8 pattern (consistent ¹J(CH) values, below) — I'm not asserting an ID.

Weak features I deliberately **excluded** from the table:
- **¹³C satellites**: 8.333/7.831 (¹J = 201 Hz) belonging to the 8.085 line and 8.258/7.746 (¹J = 205 Hz) belonging to the 8.005 line — each 0.5 % of its parent, correctly centred on it.
- A ~2 % shoulder +4.4 Hz from **both** main lines (identical on both) — a lineshape/shim artefact, not a coupling or an impurity.
- DSS CH₂ multiplets are absent (integrals at 0.63/1.77/2.91 ppm are ≤ 3σ and only ~20 % of the 2H/9H expected), i.e. the standard is the fully deuterated TSP-d₄/DSS-d₆ type.

## Peak table

Integrals normalised to 1.000 H per aromatic line.

| # | δ (ppm) | region (ppm) | mult. | J (Hz) | integral | assignment |
|---|---|---|---|---|---|---|
| 1 | 8.085 | 8.045 – 8.125 | s | – | 1.00 | aromatic CH |
| 2 | 8.005 | 7.965 – 8.045 | s | – | 1.00 | aromatic CH |
| 3 | 4.846 | 4.60 – 5.10 | s (br) | – | ~28 | HDO (solvent, not quantitative — tails extend beyond the window) |
| 4 | 0.000 | –0.06 – 0.06 | s | – | 0.04 | DSS/TSP reference, 9H (≈0.5 mM vs ≈120 mM analyte) |

```json
{"peaks": [{"shift": 8.085, "range": [8.045, 8.125], "mult": "s", "J": [], "integral": 1.00},
           {"shift": 8.005, "range": [7.965, 8.045], "mult": "s", "J": [], "integral": 1.00},
           {"shift": 4.846, "range": [4.60, 5.10], "mult": "s", "J": [], "integral": 28.2},
           {"shift": 0.000, "range": [-0.06, 0.06], "mult": "s", "J": [], "integral": 0.04}]}
```