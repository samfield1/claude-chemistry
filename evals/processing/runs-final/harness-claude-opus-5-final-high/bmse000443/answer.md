## Processing

One pass in MestReNova (Advised Processing → FT, automatic phase ph0 = 0.9, full-auto Whittaker baseline), then referenced to the internal standard. Acquisition from `acqus`: 500 MHz (SFO1 499.8423), `zgpr` (water presaturation), 4 scans, D1 = 1 s, AQ = 2.34 s, TE = 300 K, SW 14.01 ppm.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-191541/spectrum.png`
Mnova document: `.../1H-mnova-191541/processed.mnova`

Two reference decisions, both resolved from the data rather than the header:

- **Axis.** The sharp line sat at −0.111 ppm, so I moved it to 0.000 (+0.111 ppm applied). This is not TMS: the spectrum also contains weak lines at 2.91, 1.76 and 0.63 ppm, which with the 9H singlet at 0.00 is the complete pattern of **DSS** — the usual BMRB aqueous standard. Independent confirmation: with this correction the residual water lands at 4.70 ppm, where HDO belongs at 300 K.
- **Solvent.** The header (D2O) is right. Mnova flagged "no 4.79 line" because the pulse program is `zgpr` — water is presaturated, leaving only a broad suppressed hump at 4.6–4.75 ppm.

I checked Mnova's peak list against an independent FT of the FID; the line positions agree (7.577 / 4.343 / 0.000). The "t, J = 0.8 Hz" and "d, J = 0.8 Hz" Mnova printed are digitisation/lineshape, not couplings: both lines are singlets with FWHM 1.8 and 1.6 Hz, and the apparent split (0.55 Hz) is below the linewidth.

## Peak table

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (rel.) | assignment |
|---|---|---|---|---|---|
| 7.577 | 7.65–7.50 | s | – | 1.00 | analyte, aromatic CH |
| 4.343 | 4.40–4.25 | s | – | 3.78 (≈4) | analyte, CH next to O/N |
| ~4.70 | 4.80–4.55 | br | – | – | residual HDO (presaturated) |
| 2.91 | 3.00–2.84 | t (~7) | – | 2 | DSS |
| 1.76 | 1.85–1.68 | m | – | 2 | DSS |
| 0.63 | 0.72–0.55 | m | – | 2 | DSS |
| 0.00 | 0.06–−0.06 | s | – | 9 | DSS Si(CH₃)₃ (reference) |

Trace lines, each <0.5 % of the main peak height: 8.45 (S/N 11, consistent with formate), 5.41 (S/N 19), 5.23. The lines at 4.49/4.19 and 7.76/7.39 are **¹³C satellites**, not impurities: they give ¹J(C,H) = 147 Hz for the 4.343 line and 182 Hz for the 7.577 line. The 182 Hz value is diagnostic — benzene-type CH is ~158 Hz, so the 7.58 singlet is an azole/azine-type CH. That, plus a 147 Hz CH at 4.34, is useful if you are trying to confirm the structure.

Caveats on the integrals, which I would not push further than I have: the 4.34 : 7.58 ratio is 3.72–3.86 depending on where the broad pedestals under both singlets are cut, so the honest value is **1 : 3.8 ± 0.15**. Nearest integer reading is 1 H : 4 H; 2 H : 7 H (3.50) is outside my spread but not absurd given that D1 = 1 s with 4 scans is far from quantitative (differential T₁ saturation easily costs 10–20 % on a sharp aromatic singlet). If you need quantitative integrals, rerun with D1 ≥ 5×T₁. Against the DSS 9H, the analyte singlets are ~98 H and ~369 H equivalents, i.e. the analyte is roughly 25–90× the DSS concentration depending on which integer reading you take.

```json
{"peaks": [{"shift": 7.577, "range": [7.50, 7.65], "mult": "s", "J": [], "integral": 1.0}, {"shift": 4.343, "range": [4.25, 4.40], "mult": "s", "J": [], "integral": 3.8}]}
```

(JSON covers the analyte lines only; DSS, residual HDO and the <0.5 % traces are in the table above.)