## Processing

One `nmr_process` call did the processing (Mnova: Advised Processing → autophase ph0 −1.4/ph1 +0.9 → full-auto Whittaker baseline → solvent reference → GSD peak pick). Acquisition from `acqus`: `zg`, 499.84 MHz, CDCl3, NS = 16, SW 12.99 ppm, TD 19478, **RG = 4**.

Plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-202748/spectrum.png` (processed doc alongside it).

Two things had to be decided by hand:

1. **Referencing.** The automated run flagged a conflict: CDCl3 → 7.26 puts the dominant line at 0.094. That line is TMS, proven by its satellites — a doublet at ±3.30 Hz (**J = 6.6 Hz**, ²J(²⁹Si–H), ~4.7% intensity) and a doublet at ±59 Hz (**J = 118 Hz**, ¹J(¹³C–H), ~1.1% each). I therefore referenced on TMS = 0.000 (IUPAC primary reference, and here it is the bulk component). Residual CHCl₃ then sits at 7.17, which is what CHCl₃ does when heavily diluted in a nonpolar medium — not an error. Add +0.09 to every shift below if you want the CDCl₃ = 7.26 axis instead.
2. **Peak picking.** Mnova's automatic table returned only the TMS line (S/N 4×10⁵). That is not a tool failure so much as dynamic range: everything else is <1% of it and got classified out. I picked and integrated the remaining lines myself (nmrglue, local linear baselines, TMS = 12 H), so the trace integrals below are approximate (±30% relative) — the baseline and dispersive tails of an 88 000σ line dominate anything under ~0.05 H.

**What the sample is:** essentially neat/near-neat tetramethylsilane in CDCl3. A single 12 H singlet, FWHM 0.89 Hz, with the correct ²⁹Si and ¹³C satellite patterns, and no other signal above 0.1 H. There is no second analyte in this spectrum.

## Peak table (TMS axis, 500 MHz, CDCl3)

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) | assignment |
|---|---|---|---|---|---|
| 7.17 | 7.22–7.10 | s | – | ~0.03 | residual CHCl₃ |
| 2.67 | 2.71–2.64 | s | – | ~0.001 | trace impurity |
| 1.47 | 1.55–1.40 | br s | – | ~0.10 | H₂O |
| 1.16 | 1.19–1.13 | s | – | ~0.013 | aliphatic impurity |
| 0.75 | 0.78–0.72 | br s | – | ~0.009 | aliphatic impurity |
| 0.12 / −0.12 | – | d (satellites) | 118 | 2 × ~0.13 | ¹³C satellites of TMS |
| 0.00 | 0.09 to −0.06 | s | – | 12.00 | **TMS, Si(CH₃)₄** (²⁹Si satellites d, J = 6.6 Hz) |
| −0.21 | −0.205 to −0.225 | s | – | ~0.006 | unassigned trace |

Not checked: the identity the BMRB entry claims for bmse000765 — I have no way to query it here. The data themselves support only TMS.

```json
{"peaks": [{"shift": 7.17, "range": [7.22, 7.10], "mult": "s", "J": [], "integral": 0.03}, {"shift": 2.67, "range": [2.71, 2.64], "mult": "s", "J": [], "integral": 0.001}, {"shift": 1.47, "range": [1.55, 1.40], "mult": "br s", "J": [], "integral": 0.1}, {"shift": 1.16, "range": [1.19, 1.13], "mult": "s", "J": [], "integral": 0.013}, {"shift": 0.75, "range": [0.78, 0.72], "mult": "br s", "J": [], "integral": 0.009}, {"shift": 0.12, "range": [0.14, 0.10], "mult": "d", "J": [118.0], "integral": 0.13}, {"shift": 0.0, "range": [0.09, -0.06], "mult": "s", "J": [], "integral": 12.0}, {"shift": -0.12, "range": [-0.10, -0.14], "mult": "d", "J": [118.0], "integral": 0.13}, {"shift": -0.21, "range": [-0.205, -0.225], "mult": "s", "J": [], "integral": 0.006}]}
```