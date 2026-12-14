**Spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-194758/spectrum.png` (processed Mnova doc alongside it). Processing: Advised Processing (FT + window), automatic phase (ph0 −3.5, ph1 +0.2), full-auto Whittaker baseline, referenced on the TMS singlet at 0.000.

**Referencing decision.** Two candidate references disagreed by 0.15 ppm. The automated check flagged a line at 7.410 as CHCl₃ on the basis of ±104.5 Hz satellites and asked for a −0.15 ppm shift. I did not apply it: TMS is present as a sharp, enormous singlet (S/N ≈ 44 000) and is the better internal reference, and with TMS at 0.000 the aromatic pattern and the methyl (2.51) land exactly where a 2-substituted naphthalene belongs. The "satellites" at 7.41 are two lines of the overlapping H6/H7 multiplet. If the −0.15 ppm shift were applied, the methyl would read 2.36 ppm, which no methylarene does.

**Integrals.** Mnova's relative numbers are 2.64 / 0.83 / 1.72 / 0.87 / 2.97. The four aromatic regions are in a clean 3 : 1 : 2 : 1 ratio; the methyl runs ~15% high against them (likely a small co-resonant impurity or baseline under 2.44–2.53, plus clipped wings on the aromatic ranges). I normalised on the 7.61 one-proton singlet and rounded to whole H, total 10 H — consistent with 2-methylnaphthalene, C₁₁H₁₀.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 7.76 | 7.82–7.68 | m (H4, H5, H8) | – | 3 |
| 7.61 | 7.63–7.58 | br s (H1) | – | 1 |
| 7.41 | 7.47–7.35 | m (H6, H7) | ~8.3, 6.9, 1.4 | 2 |
| 7.31 | 7.34–7.27 | dd (H3) | 8.4, 1.8 | 1 |
| 2.51 | 2.53–2.44 | s (CH₃) | – | 3 |

Not compound: TMS at 0.00 (reference) and residual CHCl₃, which falls on the low-field edge of the 7.34–7.27 window — treat that 1H integral as an upper limit.

Verified: FT/phase/baseline/peak-pick/multiplet analysis all from MestReNova on the raw Bruker data; the TMS-vs-solvent reference conflict resolved as described. Inferred, not verified: the structure assignment (no 13C or MS supplied) — the 3:1:2:1 aromatic pattern with a 2.51 ArCH₃ is diagnostic of 2-methylnaphthalene, but 1H alone does not exclude a close isomer.

```json
{"peaks": [{"shift": 7.76, "range": [7.68, 7.82], "mult": "m", "J": [], "integral": 3.0}, {"shift": 7.61, "range": [7.58, 7.63], "mult": "br s", "J": [], "integral": 1.0}, {"shift": 7.41, "range": [7.35, 7.47], "mult": "m", "J": [8.3, 6.9, 1.4], "integral": 2.0}, {"shift": 7.31, "range": [7.27, 7.34], "mult": "dd", "J": [8.4, 1.8], "integral": 1.0}, {"shift": 2.51, "range": [2.44, 2.53], "mult": "s", "J": [], "integral": 3.0}]}
```