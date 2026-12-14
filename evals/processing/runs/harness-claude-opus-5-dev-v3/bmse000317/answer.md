## Processing

One pass in MestReNova: Advised Processing (apodization, zero-fill, FT), automatic phase (ph0 0.7, ph1 0.2), full-auto Whittaker baseline, then referencing. 500 MHz, D₂O.

Referencing deserves a note: the header solvent is D₂O, and there is a sharp singlet at 0.038 ppm with S/N 417. Its companion CH₂ multiplets at 2.91 and 0.63 ppm identify it as **DSS**, not TMS, so the axis was set on the DSS singlet (0.000 ppm) rather than on HDO, which drifts with temperature. HDO then lands at 4.75 ppm, which is where it belongs.

**Spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-162551/spectrum.png`
(processed document: `.../processed.mnova`)

## Peak table

Integrals are already close to per-proton on Mnova's normalisation (the 1.25 singlet comes out 2.96), so I rounded to whole H.

| δ (ppm) | Range (ppm) | Mult | J (Hz) | Integral (H) |
|---|---|---|---|---|
| 6.50 | 6.52–6.47 | dd | 9.3, 1.0 | 1 |
| 5.95 | 5.98–5.92 | dd | 9.4, 3.6 | 1 |
| 5.18 | 5.21–5.16 | t | 2.5 | 1 |
| 5.04 | 5.10–5.02 | d | 2.2 | 1 |
| 4.19 | 4.21–4.16 | dd | 3.7, 1.0 | 1 |
| 3.12 | 3.15–3.09 | d | 10.6 | 1 |
| 2.60 | 2.62–2.57 | d | 10.6 | 1 |
| 2.31 | 2.36–2.26 | t | 2.7 | 2 |
| 2.10 | 2.14–2.07 | dd | 9.7, 7.3 | 1 |
| 2.00 | 2.07–1.92 | m | – | 2 |
| 1.81 | 1.89–1.70 | m | – | ~4–5 (see note) |
| 1.25 | 1.27–1.23 | s | – | 3 |

Not compound signals, excluded: 4.75 (HDO), 2.91 / 1.75 / 0.63 (DSS CH₂), 0.00 (DSS Si(CH₃)₃).

Things worth your eye before you use these numbers:

- **The 1.81 multiplet is contaminated.** The DSS middle CH₂ resonates at 1.75 ppm, inside the 1.89–1.70 integration window. Mnova returned 4.67 H for that region; the true compound value is 4H if the DSS CH₂ is fully inside it, up to ~5H if it is only partly overlapping. Integrate against the DSS 0.63 ppm line (also 2H) to subtract it properly, or re-run with a narrower window.
- **J reciprocity is internally consistent**, which is a good sign the phasing and digital resolution are adequate: 9.3 ↔ 9.4 links δ 6.50 and 5.95; 3.6 ↔ 3.7 links δ 5.95 and 4.19; the 1.0 Hz appearing in both δ 6.50 and 4.19 is a 4-bond allylic coupling. That defines a –CH=CH–CH< fragment on a ring.
- **δ 3.12 / 2.60, d, J = 10.6 Hz each** is a single isolated diastereotopic CH₂ with no vicinal neighbours (geminal J only) — large Δδ (0.52 ppm), so it sits in a rigid ring, and the downfield position suggests it is adjacent to N or O.
- The δ 5.18 "t, 2.5" and 5.04 "d, 2.2" are small-coupling signals; at 500 MHz these are better described as narrow multiplets, and I would not quote those J values to better than ±0.5 Hz.

```json
{"peaks": [{"shift": 6.50, "range": [6.52, 6.47], "mult": "dd", "J": [9.3, 1.0], "integral": 1.0}, {"shift": 5.95, "range": [5.98, 5.92], "mult": "dd", "J": [9.4, 3.6], "integral": 1.0}, {"shift": 5.18, "range": [5.21, 5.16], "mult": "t", "J": [2.5], "integral": 1.0}, {"shift": 5.04, "range": [5.10, 5.02], "mult": "d", "J": [2.2], "integral": 1.0}, {"shift": 4.19, "range": [4.21, 4.16], "mult": "dd", "J": [3.7, 1.0], "integral": 1.0}, {"shift": 3.12, "range": [3.15, 3.09], "mult": "d", "J": [10.6], "integral": 1.0}, {"shift": 2.60, "range": [2.62, 2.57], "mult": "d", "J": [10.6], "integral": 1.0}, {"shift": 2.31, "range": [2.36, 2.26], "mult": "t", "J": [2.7], "integral": 2.0}, {"shift": 2.10, "range": [2.14, 2.07], "mult": "dd", "J": [9.7, 7.3], "integral": 1.0}, {"shift": 2.00, "range": [2.07, 1.92], "mult": "m", "J": [], "integral": 2.0}, {"shift": 1.81, "range": [1.89, 1.70], "mult": "m", "J": [], "integral": 4.0}, {"shift": 1.25, "range": [1.27, 1.23], "mult": "s", "J": [], "integral": 3.0}]}
```