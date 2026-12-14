## Processing

One pass in MestReNova: Advised Processing (window/zero-fill/FT), automatic phase (ph0 0.7, ph1 0.1), full-auto Whittaker baseline, then GSD peak picking + automatic multiplet analysis. 500 MHz, D2O.

Two decisions I made on the checks:

- **Solvent/reference:** the header's D2O is correct. A sharp singlet at 0.058 ppm with partner lines at 2.91 and 0.63 is DSS, so the axis is referenced to DSS = 0.000 (not to HDO, which drifts with temperature). HDO then falls at 4.73, where it should be. The tool's "CDCl3 with 13C satellites at 7.236" flag is a false positive — it is fitting the aromatic envelope (the indole H2 singlet sitting on top of an aromatic triplet); there is no CHCl3 in a DSS/D2O sample, and no 7.26 line would coexist with HDO + DSS.
- **Integrals:** Mnova's GSD-derived integrals scatter badly in the crowded aromatic region (it returns 1.43 : 1.01 : 2.38 : 1.52 for what must be 1 : 1 : 2 : 1, and 1.92 : 1.92 against 1.28 for the CH–CH₂ spin system). I rounded to whole protons on the spin-system logic below and flagged the raw numbers. If you need quantitative integrals, set the regions by hand on the saved document.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-191354/spectrum.png`
Processed document (Mnova reference, before the DSS re-reference): `.../1H-mnova-191354/processed.mnova`

## What the spin systems say

Four mutually coupled benzo protons (two 8 Hz "doublets" with meta/para fine structure at 7.74 and 7.50, two triplet-like ddd at ~7.24 and 7.16) plus a one-proton singlet buried near 7.21–7.24 = a 3-substituted indole. Downfield of that, an X–CH(4.33, dd 7.7/4.3)–CH₂(3.25/3.06, Jgem 14.9) unit with both β-protons showing a ~1 Hz long-range coupling to indole H2. That is an indol-3-ylmethyl–CH(X) metabolite (tryptophan-type side chain); the α-CH at 4.33 with β-H at 3.25/3.06 fits an α-oxy substituent (e.g. indole-3-lactic acid) better than the α-NH₃⁺ of free tryptophan, whose β-protons sit near 3.3–3.5. I have not verified the sample's identity independently — that assignment is inference from shifts, not a confirmed structure, and it does not affect the table (8 non-exchangeable H either way).

## Peak table (compound)

| δ (ppm) | Range (ppm) | Mult | J (Hz) | Integral (H) | Raw Mnova int. | Assignment |
|---|---|---|---|---|---|---|
| 7.74 | 7.77–7.71 | dt | 7.9, 1.1 | 1 | 1.43 | indole H4 |
| 7.50 | 7.52–7.47 | dt | 8.2, 1.0 | 1 | 1.01 | indole H7 |
| 7.24 | 7.27–7.19 | m (s + ddd overlapped) | ~8.0, 7.0, 1.0 | 2 | 2.39 | H6 + H2 |
| 7.16 | 7.19–7.12 | ddd | 8.1, 7.0, 1.1 | 1 | 1.52 | indole H5 |
| 4.33 | 4.36–4.30 | dd | 7.7, 4.3 | 1 | 1.28 | α-CH |
| 3.25 | 3.29–3.21 | dd (fine d, ~0.9) | 14.9, 4.3 | 1 | 1.92 | β-CH₂ (pro-R/S) |
| 3.06 | 3.10–3.02 | dd (fine d, ~0.7) | 14.9, 7.6 | 1 | 1.92 | β-CH₂ (other) |

Non-compound lines, excluded: HDO 4.73 (br s); DSS 2.92, 1.75, 0.63 and the Si(CH₃)₃ singlet at 0.000. The 7.194 "multiplet" (0.01 H) is a GSD fragment of the 7.19–7.27 envelope, not a separate signal; I merged it.

Geminal J reciprocity checks out (14.9 both branches), and the vicinal pair 4.3/7.6–7.7 matches the α-CH dd — so the three-spin system is self-consistent.

```json
{"peaks": [{"shift": 7.74, "range": [7.77, 7.71], "mult": "dt", "J": [7.9, 1.1], "integral": 1.0}, {"shift": 7.50, "range": [7.52, 7.47], "mult": "dt", "J": [8.2, 1.0], "integral": 1.0}, {"shift": 7.24, "range": [7.27, 7.19], "mult": "m", "J": [], "integral": 2.0}, {"shift": 7.16, "range": [7.19, 7.12], "mult": "ddd", "J": [8.1, 7.0, 1.1], "integral": 1.0}, {"shift": 4.33, "range": [4.36, 4.30], "mult": "dd", "J": [7.7, 4.3], "integral": 1.0}, {"shift": 3.25, "range": [3.29, 3.21], "mult": "dd", "J": [14.9, 4.3], "integral": 1.0}, {"shift": 3.06, "range": [3.10, 3.02], "mult": "dd", "J": [14.9, 7.6], "integral": 1.0}]}
```