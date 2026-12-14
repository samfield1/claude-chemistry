## Processing

One pass in MestReNova on `./bmse000911/1H` (Bruker, 500 MHz, 32k points, zgcppr = presaturation, NS 24, 298 K):

- Advised Processing (apodisation, zero-fill, FT), automatic phase (ph0 1.1, ph1 1.9), full-auto Whittaker baseline.
- Referencing: DMSO-d6 residual set 2.509 → 2.500; the sharp singlet then sat at −0.009, so the axis was shifted +0.009 to put TMS at exactly 0.000. The two references agree to 0.009 ppm, so the axis is solid.
- Solvent check: the 2.509 line shows ~1.7 Hz fine structure (the CHD2 quintet of DMSO-d6, J = 1.9 Hz), and a TMS-type singlet at 0.000 with S/N 12700. Header solvent (DMSO) is correct — I verified the quintet rather than trusting the header.
- Plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-204000/spectrum.png`; processed document `processed.mnova` in the same folder.

Two things worth knowing before reading integrals: the region 4.4–5.1 ppm is completely empty (integral ≈ 0) because presaturation was applied at O1 = 4.75 ppm, which wiped out the water/OH envelope; and the broad humps at 5.6 and 7.1 ppm are 0.2–0.5 ppm wide, i.e. exchangeable (OH/NH) signal, so their integrals are only indicative.

## Peak table

Integrals normalised to the 1.16 doublet = 3H. Lines reported as the chemist would write them; the two 2H multiplets at 3.54 and 3.38 are genuinely overlapped (irregular 2–6 Hz line spacings), so "m" is correct there, not a fixable label.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 7.61 | 7.72–7.50 | br | – | 0.1 |
| 7.11 | 7.25–7.00 | br s | – | 0.4 |
| 5.58 | 5.72–5.45 | br s | – | 1.2 |
| 3.62 | 3.66–3.58 | dd | 8.5, 4.1 | 1.0 |
| 3.54 | 3.58–3.46 | m | – | 2.0 |
| 3.38 | 3.45–3.30 | m | – | 2.0 |
| 1.16 | 1.22–1.10 | d | 6.0 | 3.0 |

Not compound: 2.50 (quintet, J = 1.7, DMSO-d6), 0.00 (s, TMS), and a trace singlet at 1.06 (<0.05H, impurity).

What I verified vs. inferred: the dd at 3.62 is measured — four lines at 3.6286/3.6204/3.6114/3.6034 with spacings 4.10/4.46/4.03 Hz, total 12.6 Hz, which only fits J = 8.5 and 4.1 (its outer lines are weaker than 1:1:1:1, so it is slightly overlapped by the 3.54 multiplet). The 1.16 doublet spacing is 5.99 Hz. The assignment of the 5.6/7.1 humps to exchangeable protons is inference from their linewidth and the presat conditions, not proof.

Unidentified structure: the non-exchangeable pattern is 3H (d, 6.0) + 1H + 2H + 2H = 8H in a CH3–CH(O) + two O-CH2/CH environment, consistent with a small 6-deoxy polyol or 1,2-diol-type metabolite, but I would not name it without a 13C or COSY.

```json
{"peaks": [{"shift": 7.61, "range": [7.50, 7.72], "mult": "br", "J": [], "integral": 0.1}, {"shift": 7.11, "range": [7.00, 7.25], "mult": "br s", "J": [], "integral": 0.4}, {"shift": 5.58, "range": [5.45, 5.72], "mult": "br s", "J": [], "integral": 1.2}, {"shift": 3.62, "range": [3.58, 3.66], "mult": "dd", "J": [8.5, 4.1], "integral": 1.0}, {"shift": 3.54, "range": [3.46, 3.58], "mult": "m", "J": [], "integral": 2.0}, {"shift": 3.38, "range": [3.30, 3.45], "mult": "m", "J": [], "integral": 2.0}, {"shift": 1.16, "range": [1.10, 1.22], "mult": "d", "J": [6.0], "integral": 3.0}]}
```