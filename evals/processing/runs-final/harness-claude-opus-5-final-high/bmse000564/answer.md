## Processing

One pass through MestReNova (Advised Processing → FT, autophase ph0 −3.5/ph1 0.2, full-auto Whittaker baseline, GSD peak picking + multiplet analysis). Spectrum plot: `…/spectra/1H-mnova-200309/spectrum.png`; Mnova document: `…/spectra/1H-mnova-200309/processed.mnova`.

**Two things in the metadata are wrong and I corrected them:**

- `acqus` says `SOLVENT= D2O` and `PULPROG= zgpr`, but the spectrum shows a singlet at 7.260 with resolved ¹³C satellites (J = 209 Hz) — that is residual CHCl₃, not HDO. No HDO line at 4.7–4.8 exists. I re-processed with `solvent=CDCl3`.
- The first automatic run referenced a peak at 5.176 to 4.790 as if it were water, which threw the whole axis off by −0.386 ppm. With CHCl₃ = 7.260 the sharp intense singlet (S/N 22 000) lands at 0.009 ppm, i.e. TMS. Two independent references agree to 0.009 ppm, so the axis is now trustworthy.

Integrals: Mnova's autoscale spread 10 H over the TMS and solvent lines too, so I renormalised the four compound multiplets to 8 aromatic H.

## Peak table

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 7.64 | 7.69–7.57 | m (2 overlapping d) | ~7.5 | 4.0 |
| 7.39 | 7.44–7.35 | t | 7.4 | 2.0 |
| 7.32 | 7.35–7.28 | t | 7.4 | 2.0 |
| 5.57 | 5.59–5.52 | s | – | 1.0 |
| 1.81 | 1.84–1.78 | br s (OH) | – | 1.1 |

Not compound: 7.260 (CHCl₃), 1.262 (grease/alkane, 0.03 H), 0.009 (TMS).

Notes on the two aromatic regions, from the line positions (3062.0/3055.4/3049.4 Hz and 2962.5/2955.2/2947.7 + 2934.3/2927.0/2919.4 Hz at 400.13 MHz): the 7.64 signal is a three-line pattern with 6.5/6.0 Hz spacings — not a real triplet, but two doublets (J ≈ 7.5) whose centres are ~6 Hz apart, so I report it as m. The 7.28–7.44 envelope is two clean triplets, J = 7.4; the 2H + 2H split between them is assigned from the structure, since Mnova integrated the region as one block (4.1 H total after renormalisation, with CHCl₃ taken out separately).

## What the sample is

The data match 9H-fluoren-9-ol in CDCl₃/TMS: H1,8 + H4,5 as two near-coincident doublets at 7.64 (4H), H2,7 and H3,6 triplets at 7.39 and 7.32 (2H each), H9 singlet at 5.57 (1H), OH broad at 1.81 (1H, integral slightly over 1 as OH integrals usually are). That is an inference from the spectrum, not from the file metadata — the folder name `bmse000564` and the D₂O/zgpr header are inconsistent with the observed solvent, so treat the compound ID as my assignment rather than a stated fact.

```json
{"peaks": [{"shift": 7.64, "range": [7.57, 7.69], "mult": "m", "J": [7.5], "integral": 4.0}, {"shift": 7.39, "range": [7.35, 7.44], "mult": "t", "J": [7.4], "integral": 2.0}, {"shift": 7.32, "range": [7.28, 7.35], "mult": "t", "J": [7.4], "integral": 2.0}, {"shift": 5.57, "range": [5.52, 5.59], "mult": "s", "J": [], "integral": 1.0}, {"shift": 1.81, "range": [1.78, 1.84], "mult": "br s", "J": [], "integral": 1.1}]}
```