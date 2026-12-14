## Processing

One pass in MestReNova (Advised Processing → FT, autophase ph0 −1.0 / ph1 −0.4, full‑auto Whittaker baseline), then GSD peak picking and automatic multiplet analysis.

**Referencing — the header is wrong.** The acquisition header says D2O, so Mnova first put the big line at 4.645 ppm on HDO (4.79). That is not right:

- There is a sharp singlet with S/N ≈ 690 at the far upfield end, and a singlet carrying **13C satellites of ±104.5 Hz (¹J_CH = 209 Hz)** — that satellite pattern identifies residual **CHCl₃**, not HDO.
- Setting the upfield singlet to 0.000 (TMS) puts the satellite‑confirmed chloroform line at **7.264 ppm**. Two independent references agree to 0.004 ppm, so the axis is right and the solvent is **CDCl₃ with TMS**, not D2O.

Final processing: `reference_from=0.188, reference_to=0.0`. (A third run in which I also forced `solvent='CDCl3'` double‑applied the shift and was discarded.)

Spectrum: `…/spectra/1H-mnova-195115/spectrum.png`, document `processed.mnova`.

I also re-derived a crude integral profile independently (nmrglue) only to confirm that no signal was missed between 2.5 and 5.3 ppm — there is none; the apparent intensity there in my own quick transform is baseline roll. That check is qualitative, Mnova's table is the quantitative one.

## Peak table

1H NMR (500 MHz, CDCl₃, TMS = 0.00). No structure was supplied, so integrals are relative; I normalised the clean upfield methyl singlet at 0.68 to 3H.

| δ (ppm) | range (ppm) | mult. | J (Hz) | integral (rel.) |
|---|---|---|---|---|
| 5.38 | 5.38–5.36 | m (olefinic) | – | 0.8 (≈1H, clipped) |
| 2.29 | 2.34–2.18 | m | – | 3.9 |
| 1.99 | 2.07–1.91 | m | – | 1.9 |
| 1.84 | 1.91–1.72 | m | ~13 (gem., tentative) | 3.0 |
| 1.53 | 1.72–1.39 | m | – | 9.0 |
| 1.34 | 1.39–1.27 | m | – | 9.3 |
| 1.25 | 1.27–1.24 | s (sharp, on the envelope) | – | 16.9 |
| 1.14 | 1.24–1.03 | m | – | 9.3 |
| 0.93 | 1.03–0.79 | m (CH₃ doublets overlapped) | – | 17.0 |
| 0.68 | 0.73–0.61 | s (CH₃) | 3.0 (ref.) |

Non‑compound lines, excluded: **7.264** (CHCl₃, with ¹³C satellites) and **0.000** (TMS, S/N 680).

Notes on the touch‑ups I made to the automated output:
- Mnova fitted δ 1.99 as "ddt, J = 4.3, 16.7, 24.4 Hz" and δ 1.84 as "dh, J = 4.7, 13.3 Hz". A 24 Hz H–H coupling is not physical in a saturated chain; these are GSD fits across an overlapped envelope. I report them as multiplets and keep only the ~13 Hz geminal value as tentative.
- The δ 1.25 line is a genuinely sharp singlet riding on the CH₂ envelope (range only 0.03 ppm wide). It is either bulk ‑(CH₂)ₙ‑ of a long chain or a hydrocarbon/grease impurity; I left it in the compound list because I cannot name it as a solvent.
- Nothing above 2.4 ppm except the olefinic line; in particular there is **no CH–O signal near 3.5 ppm**.
- The integrals sum to ~74 H on the 0.68 = 3H scale, which is too many for a single C₂₇ skeleton. Either the 0.68 singlet is not 3H, or the sample contains a substantial aliphatic co‑component. If you tell me the intended structure I can rescale to the H count and assign.

```json
{"peaks": [
  {"shift": 5.38, "range": [5.36, 5.38], "mult": "m", "J": [], "integral": 0.8},
  {"shift": 2.29, "range": [2.18, 2.34], "mult": "m", "J": [], "integral": 3.9},
  {"shift": 1.99, "range": [1.91, 2.07], "mult": "m", "J": [], "integral": 1.9},
  {"shift": 1.84, "range": [1.72, 1.91], "mult": "m", "J": [13.3], "integral": 3.0},
  {"shift": 1.53, "range": [1.39, 1.72], "mult": "m", "J": [], "integral": 9.0},
  {"shift": 1.34, "range": [1.27, 1.39], "mult": "m", "J": [], "integral": 9.3},
  {"shift": 1.25, "range": [1.24, 1.27], "mult": "s", "J": [], "integral": 16.9},
  {"shift": 1.14, "range": [1.03, 1.24], "mult": "m", "J": [], "integral": 9.3},
  {"shift": 0.93, "range": [0.79, 1.03], "mult": "m", "J": [], "integral": 17.0},
  {"shift": 0.68, "range": [0.61, 0.73], "mult": "s", "J": [], "integral": 3.0}
]}
```