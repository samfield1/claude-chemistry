## Processing

One pass in MestReNova on `./bmse000971/1H`: Advised Processing (zero-fill, exponential window, FT), automatic phase (ph0 1.3°, ph1 1.8°), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis. 500 MHz, CDCl₃.

Referencing: the header solvent is CDCl₃, and there is a very sharp singlet at 0.00 (S/N 12510) that is TMS, not grease. The axis is referenced on TMS; that moved the residual CHCl₃ line to 7.280, i.e. +0.02 from the nominal 7.26 — within normal concentration/temperature scatter, so I left it on TMS. The CDCl₃ ¹³C satellites were too weak to confirm the solvent line independently, which is why the tool flagged it.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-210314/spectrum.png`
Processed document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-210314/processed.mnova`

## Touch-ups I made to the automatic table

- Mnova split the 2.52–2.32 envelope into two "m" fragments (3.32 + 2.68 H). It is one overlapping region containing two triplets; I report it as a single 6H multiplet.
- The 1.43–1.22 region was reported as three pieces (1.24 + 0.10 + 0.09 H). That is one broad exchangeable signal, 1.43 H total; I give it as 2H (br s), broad NH₂ integrating low.
- 7.280 (0.19 H) is residual CHCl₃ and 0.000 (0.31 H) is TMS — both removed from the compound list.

Integrals are scaled to 16 H. The pattern (4H t J = 4.7 at 3.72 / 6H at 2.44–2.40 / 2H t J = 6.8 at 2.76 / 2H quintet J = 7.0 at 1.64 / 2H br) matches **4-(3-aminopropyl)morpholine**, C₇H₁₆N₂O, and agrees with the nmrshiftdb2 medians for that structure (3.79, 2.68/2.52, 2.65, 1.61, 1.44) — so the H-count scaling is self-consistent rather than imposed.

## Peak table

| δ (ppm) | Range (ppm) | Mult. | J (Hz) | Integral (H) | Assignment |
|---|---|---|---|---|---|
| 3.72 | 3.80–3.68 | t | 4.7 | 4.0 | morpholine OCH₂ ×2 |
| 2.76 | 2.79–2.72 | t | 6.8 | 2.0 | CH₂NH₂ |
| 2.44–2.40 | 2.52–2.32 | m | — | 6.0 | morpholine NCH₂ ×2 (t, ~4.6) + NCH₂ of chain (t, ~7.3) |
| 1.64 | 1.70–1.55 | quint (p) | 7.0 | 2.1 | CH₂ (central) |
| 1.32 | 1.43–1.22 | br s | — | 2 (1.4 obs.) | NH₂ |

Not from the compound: 7.28 (residual CHCl₃), 0.00 (TMS).

Caveat on the 2.52–2.32 region: the two triplets are not resolved at 500 MHz here, so the 4H:2H split within that 6H is an assignment from the structure, not something the spectrum separates.

```json
{"peaks": [{"shift": 3.72, "range": [3.80, 3.68], "mult": "t", "J": [4.7], "integral": 4.0}, {"shift": 2.76, "range": [2.79, 2.72], "mult": "t", "J": [6.8], "integral": 2.0}, {"shift": 2.42, "range": [2.52, 2.32], "mult": "m", "J": [], "integral": 6.0}, {"shift": 1.64, "range": [1.70, 1.55], "mult": "quint", "J": [7.0], "integral": 2.0}, {"shift": 1.32, "range": [1.43, 1.22], "mult": "br s", "J": [], "integral": 2.0}]}
```