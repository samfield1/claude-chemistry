## Processing

One pass of Advised Processing (FT with the acquisition-matched window, autophase ph0 −1.3 / ph1 +0.1, full-auto Whittaker baseline), then GSD peak picking and automatic multiplet analysis.

Two things about the dataset you should know:

- **The header solvent is wrong.** `acqus` says D2O, but the spectrum has a singlet at 7.26 flanked by ¹³C satellites at ±104.5 Hz (¹J = 209 Hz) — that is residual CHCl₃. I reprocessed with `solvent='CDCl3'`. With CHCl₃ set to 7.260, the sharp singlet near zero falls at 0.010 ppm, i.e. TMS is independently in agreement to 0.01 ppm. The axis is trustworthy. (An intermediate attempt in which I re-referenced on TMS *on top of* the solvent reference double-corrected by 0.059 ppm; the numbers below are from the clean, self-consistent run.)
- **No structure was supplied**, so integrals are relative (Mnova normalisation), not scaled to an H count. Give me the SMILES and I'll rescale.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-195225/spectrum.png`
Processed document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-195225/processed.mnova`

## Peak table

500 MHz, CDCl₃, ref CHCl₃ 7.26 / TMS 0.01.

| δ (ppm) | Range (ppm) | Mult. | J (Hz) | Integral (rel.) |
|---|---|---|---|---|
| 6.48 | 6.49–6.47 | m | n.r. | 0.25 |
| 6.39 | 6.40–6.37 | m | n.r. | 0.28 |
| 2.69 | 2.76–2.61 | t (app.) | 6.8 | 0.79 |
| 2.12 | 2.16–2.05 | m | – | 1.21 |
| 1.75 | 1.84–1.66 | m (quint-like) | ~6.7 | 0.82 |
| 1.30 | 1.66–1.00 | m | – | 10.54 |
| 0.87 | 0.94–0.78 | m | – | 4.80 |

Changes I made to Mnova's automatic output, and why:

- **2.12**: Mnova called it a singlet over a 0.09 ppm (45 Hz) window — that is not a singlet. It is an overlapped envelope, almost certainly allylic CH₂ (plus possibly a methyl singlet underneath). I merged the 0.04-unit satellite line Mnova listed separately at 2.065 into this region (1.17 + 0.04 = 1.21).
- **1.75**: Mnova's "ddt 6.7, 13.4, 26.7" is a fit artefact — 26.7 Hz is not a real ¹H coupling here, and 13.4 ≈ 2 × 6.7. The pattern is a quintet-like multiplet from a chain CH₂ between two CH₂ groups, J ≈ 6.7.
- **2.69**: reported as "td 3.3, 6.8"; the resolved splitting is a ~6.8 Hz triplet, so app. t.
- **6.48 / 6.39**: Mnova skipped the analysis (weak, 0.25–0.28 units, narrow ~0.02 ppm windows). Olefinic/conjugated region. No J can be quoted honestly at this S/N; if these matter, a zoomed, higher-S/N acquisition or a resolution-enhanced reprocessing is the way to get them.
- The 1.30 and 0.87 envelopes (together ~15 of ~20 relative units) are a long-chain aliphatic/terminal-methyl mass. Part of this may be a hydrocarbon or grease contaminant; I have not separated compound from contaminant because I don't have the structure.

```json
{"peaks": [{"shift": 6.48, "range": [6.49, 6.47], "mult": "m", "J": [], "integral": 0.25}, {"shift": 6.39, "range": [6.40, 6.37], "mult": "m", "J": [], "integral": 0.28}, {"shift": 2.69, "range": [2.76, 2.61], "mult": "t", "J": [6.8], "integral": 0.79}, {"shift": 2.12, "range": [2.16, 2.05], "mult": "m", "J": [], "integral": 1.21}, {"shift": 1.75, "range": [1.84, 1.66], "mult": "m", "J": [6.7], "integral": 0.82}, {"shift": 1.30, "range": [1.66, 1.00], "mult": "m", "J": [], "integral": 10.54}, {"shift": 0.87, "range": [0.94, 0.78], "mult": "m", "J": [], "integral": 4.80}]}
```