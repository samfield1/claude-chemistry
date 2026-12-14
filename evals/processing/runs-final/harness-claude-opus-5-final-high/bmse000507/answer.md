## Processing

One `nmr_process` pass (Advised Processing → autophase ph0 −0.9/ph1 −0.5 → full-auto Whittaker baseline → solvent reference → GSD peak pick + automatic multiplets), then one corrective pass for the solvent.

**Spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-193554/spectrum.png`
(Mnova document: `.../processed.mnova`)

Two things I changed from the automated first pass:

- **Solvent: the header is wrong.** It says D2O; the spectrum shows a singlet at 7.267 carrying ¹³C satellites with J = 209 Hz, which is residual CHCl₃. I re-ran with `solvent='CDCl3'`. Reference: CHCl₃ → 7.260 ppm, which independently puts the sharp singlet at −0.007 ppm, i.e. TMS at 0.00. The two references agree to 7 ppb, so the axis is sound. The first pass had treated that singlet as DSS in D₂O — wrong solvent, but by luck almost the same axis.
- **Integral scale.** Mnova normalises over the whole spectrum. Scaled that way the five resolved downfield protons came out at 0.51 H each, which is impossible. I rescaled so that each resolved one-proton signal = 1.00 (factor 1.95). The consequence is below.

## Integral caveat, stated plainly

The five isolated downfield signals (6.23, 6.02, 5.04, 4.81, 3.94) are mutually consistent at 1 H each. On that scale the region 0.6–2.1 ppm carries roughly **40 H of excess intensity** over what the structure needs — about half the aliphatic envelope is not the compound. It is concentrated at 1.29, 1.12 and 0.78–1.05, and there is ~2 H at 0.62–0.78 where cholecalciferol has nothing. That signature is a saturated hydrocarbon (mineral/paraffin oil or grease), which is also how vitamin D3 is commonly supplied. I did not deconvolute it out; the aliphatic integrals below are **as observed**, impurity included, and I have marked which ones are inflated.

## Peak table

1H NMR (500 MHz, CDCl₃, TMS/CHCl₃ ref)

| δ (ppm) | range (ppm) | mult | J (Hz) | integral | note |
|---|---|---|---|---|---|
| 6.23 | 6.27–6.20 | d | 11.2 | 1.00 | H6 |
| 6.02 | 6.06–5.99 | d | 11.3 | 1.01 | H7; 1.8 Hz allylic fine coupling resolved |
| 5.04 | 5.07–5.01 | dd (≈ br s) | 2.7, 1.3 | 0.99 | =CH₂ (19a) |
| 4.81 | 4.85–4.78 | d (br) | ~2.3 | 1.0 | =CH₂ (19b); Mnova's window was clipped (gave 0.62) — widened |
| 3.94 | 3.98–3.90 | tt | 7.4, 3.6 | 0.98 | H3, CHOH |
| 2.81 | 2.85–2.76 | dd | 13.1, 4.0 | 1.05 | Mnova labelled "m"; it is a clean dd |
| 2.57 | 2.62–2.50 | dd | 13.1, 3.8 | 1.4 | nominally 1 H; inflated |
| 2.39 | 2.44–2.32 | ddd | 13.0, 7.8, 4.7 | 1.6 | nominally 1 H; inflated |
| 2.28 | 2.32–2.23 | dd | 13.1, 7.5 | 1.6 | nominally 1 H; inflated |
| 2.17 | 2.23–2.08 | ddd | 13.8, 8.7, 4.8 | 2.3 | nominally 1 H; inflated |
| 1.92 | 2.07–1.76 | m | – | 8.8 | envelope |
| 1.68 | 1.76–1.60 | m | – | 5.5 | merged Mnova's 1.70 + 1.65 |
| 1.50 | 1.60–1.41 | m | – | 8.0 | Mnova's "dddd 5.1, 7.4, 16.6, 18.2" is a fit artefact in an overlapped envelope — not a real multiplet |
| 1.29 | 1.41–1.19 | m | – | 12.1 | envelope; hydrocarbon impurity dominates |
| 1.12 | 1.19–1.05 | m | – | 8.0 | Mnova's "tdt" likewise not trustworthy here |
| 0.92, 0.87 | 1.05–0.78 | m (overlapping d) | ~6.5 | 24.5 | 21-CH₃ d + 26,27-(CH₃)₂ d = 9 H expected; rest is impurity |
| 0.63 | 0.78–0.62 | m | – | 1.9 | **impurity** — no compound proton here |
| 0.54 | 0.60–0.47 | s | – | 4.0 | 18-CH₃ (3 H) + impurity shoulder |

Removed from the compound list: 7.260 (residual CHCl₃, satellite-confirmed) and the sharp 0.00 singlet (TMS, S/N ~1600).

Reported J values: I kept the ones measured on resolved lines (11.2/11.3, and the 13 Hz geminal pairs at 2.2–2.8). The four-J "dddd" and "tdt" fits between 1.0 and 1.6 ppm come from GSD lines inside a crowded envelope and I would not quote them.

```json
{"peaks": [
  {"shift": 6.23, "range": [6.27, 6.20], "mult": "d", "J": [11.2], "integral": 1.00},
  {"shift": 6.02, "range": [6.06, 5.99], "mult": "d", "J": [11.3], "integral": 1.01},
  {"shift": 5.04, "range": [5.07, 5.01], "mult": "dd", "J": [2.7, 1.3], "integral": 0.99},
  {"shift": 4.81, "range": [4.85, 4.78], "mult": "d", "J": [2.3], "integral": 1.00},
  {"shift": 3.94, "range": [3.98, 3.90], "mult": "tt", "J": [7.4, 3.6], "integral": 0.98},
  {"shift": 2.81, "range": [2.85, 2.76], "mult": "dd", "J": [13.1, 4.0], "integral": 1.05},
  {"shift": 2.57, "range": [2.62, 2.50], "mult": "dd", "J": [13.1, 3.8], "integral": 1.4},
  {"shift": 2.39, "range": [2.44, 2.32], "mult": "ddd", "J": [13.0, 7.8, 4.7], "integral": 1.6},
  {"shift": 2.28, "range": [2.32, 2.23], "mult": "dd", "J": [13.1, 7.5], "integral": 1.6},
  {"shift": 2.17, "range": [2.23, 2.08], "mult": "ddd", "J": [13.8, 8.7, 4.8], "integral": 2.3},
  {"shift": 1.92, "range": [2.07, 1.76], "mult": "m", "J": [], "integral": 8.8},
  {"shift": 1.68, "range": [1.76, 1.60], "mult": "m", "J": [], "integral": 5.5},
  {"shift": 1.50, "range": [1.60, 1.41], "mult": "m", "J": [], "integral": 8.0},
  {"shift": 1.29, "range": [1.41, 1.19], "mult": "m", "J": [], "integral": 12.1},
  {"shift": 1.12, "range": [1.19, 1.05], "mult": "m", "J": [], "integral": 8.0},
  {"shift": 0.90, "range": [1.05, 0.78], "mult": "m", "J": [], "integral": 24.5},
  {"shift": 0.63, "range": [0.78, 0.62], "mult": "m", "J": [], "integral": 1.9},
  {"shift": 0.54, "range": [0.60, 0.47], "mult": "s", "J": [], "integral": 4.0}
]}
```