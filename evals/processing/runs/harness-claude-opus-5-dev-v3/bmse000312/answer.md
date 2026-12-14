**Processed, checked, and integrated. 500 MHz, D₂O, internal DSS = 0.000 ppm.**

Plots:
- Mnova output: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-162551/spectrum.png`
- My re-checked version with the integral regions shaded and insets on each multiplet: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-162551/spectrum_checked.png`
- Mnova document: `.../processed.mnova`

What was done: Mnova Advised Processing (apodisation, zero-fill, FT), automatic phase (ph0 0.8, ph1 0.0), full-auto Whittaker baseline, reference by solvent. I then re-ran the FID independently (0.3 Hz EM, 128k zero-fill, FT, ACME autophase, baseline) and got identical line positions, so the processing is sound. Two corrections to Mnova's automatic output, both of which matter:

1. **Reference.** The sharp singlet is DSS (its CH₂ lines show at 0.63, 1.74, 2.91), so the axis is anchored to DSS = 0.000. Mnova's reported table sits 0.024 ppm downfield of that anchor; with my axis the DSS CH₂ lands at 1.739 (lit. 1.75), so I used mine. All shifts below are therefore 0.02 ppm lower than Mnova's printout.
2. **Missed multiplets.** Mnova's "compound" list omitted the doublet at 4.58 and split the 1.5–1.65 region into four spurious "singlets". The region really contains two tall singlets plus minor lines, and there is a genuine 1H doublet at 4.58 (J = 4.2 Hz) sitting right next to the presaturated water.

### Peak table (compound)

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (measured) | H |
|---|---|---|---|---|---|
| 5.495 | 5.455–5.520 | d | 4.2 | 0.68 | 1 |
| 4.582 | 4.545–4.605 | d | 4.2 | 0.42 | 1 |
| 4.168 | 4.140–4.200 | s | – | 0.56 | 1 |
| 1.612 | 1.597–1.655 | s | – | 2.99 | 3 |
| 1.516 | 1.495–1.548 | s | – | 3.09 | 3 |

Integrals are normalised so the two methyl singlets are 3H each. **The spectrum is not quantitative between 4.1 and 4.7 ppm**: the pulse program is `zgpr` with presaturation at O1 = 4.70 ppm, and the measured intensities fall off monotonically with proximity to that frequency (5.495, 395 Hz away → 0.68H; 4.168, 266 Hz → 0.56H; 4.582, only 60 Hz → 0.42H). All three are one proton. If you need integrals you can trust there, rerun with excitation sculpting or WATERGATE, or simply a `zg30` with a longer relaxation delay.

Minor lines (not the main component, ~10% in total): 1.589 (s, 0.37H), 1.242/1.233 (two lines 4.8 Hz apart, 0.31H together — one doublet or two singlets, I can't tell at this S/N), 1.503 (0.14H), 1.56 (0.13H), 3.499 (d, J = 6.9, 0.07H), 3.66–3.72 (AB-like, 0.07H), 4.266 (0.02H). Standard/solvent lines excluded from the table: 0.000 (DSS Si(CH₃)₃), 0.63/1.74/2.91 (DSS CH₂), suppressed HDO at ~4.7.

**Structure inference (not verified, you did not give one):** two gem-dimethyl singlets 0.10 ppm apart, a 1H singlet at 4.17, and two mutually coupled 1H doublets with J(H5,H6) = 4.2 Hz, with nothing in the aromatic region — that is the penam (penicillanic acid) skeleton with no acyl side chain, i.e. consistent with 6-aminopenicillanic acid: H5 5.50 (d), H6 4.58 (d), H3 4.17 (s), 2β/2α-CH₃ 1.61/1.52. The 4.2 Hz coupling is the diagnostic cis-fused β-lactam value. The nmrshiftdb2 evidence for the penam gem-dimethyls (median 1.55, r = 3) and H3 (4.32, r = 1) is consistent; I did not confirm the identity of BMRB entry bmse000312 against a database.

```json
{"peaks": [{"shift": 5.495, "range": [5.455, 5.520], "mult": "d", "J": [4.2], "integral": 0.68}, {"shift": 4.582, "range": [4.545, 4.605], "mult": "d", "J": [4.2], "integral": 0.42}, {"shift": 4.168, "range": [4.140, 4.200], "mult": "s", "J": [], "integral": 0.56}, {"shift": 1.612, "range": [1.597, 1.655], "mult": "s", "J": [], "integral": 2.99}, {"shift": 1.516, "range": [1.495, 1.548], "mult": "s", "J": [], "integral": 3.09}]}
```