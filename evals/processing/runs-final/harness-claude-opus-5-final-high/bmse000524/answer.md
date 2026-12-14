## Processing

One pass in MestReNova on `./bmse000524/1H`: Advised Processing (exponential apodisation + zero-fill + FT), automatic phase (ph0 −1.2°, ph1 +0.2°), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis. 500 MHz (SFO1 499.842), 4 scans, `zgpr`.

Two things in the raw data needed a decision:

- **Solvent/reference.** The header says D₂O and the pulse program is `zgpr` with O1 = 4.70 ppm, i.e. the HDO line is presaturated — that is why solvent referencing found no residual peak, not because the header is wrong. So D₂O stands.
- **The sharp singlet.** It sat at 0.075 ppm with S/N 730. In a D₂O sample that line is the internal standard (DSS/TSP, defined as 0.000; TMS is not soluble in D₂O), so the axis was off by +0.075 ppm. I re-referenced 0.075 → 0.000, which moves every signal −0.075 ppm. All shifts below are on the corrected axis.

Spectrum (phased, baselined, referenced, with multiplet boxes):
`/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-194424/spectrum.png`
Mnova document to inspect by hand: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-194424/processed.mnova` (it carries the pre-correction solvent reference; subtract 0.075).

## Peak table

| δ (ppm) | range (ppm) | mult. | J (Hz) | integral (measured, rel.) | integer fit |
|---|---|---|---|---|---|
| 7.786 | 7.84–7.76 | d | 7.5 | 1.94 | 2H |
| 7.539 | 7.59–7.50 | m (reads as d, J ≈ 8) | – | 1.89 | 2H |
| 7.368 | 7.42–7.34 | td | 7.5, 2.4 | 2.00 | 2H |
| 7.286 | 7.34–7.22 | m (reads as td, J ≈ 7.4, ~1) | – | 2.16 | 2H |
| 3.900 | 3.94–3.85 | s (Mnova fits d, 4.5) | – | 2.98 | 3H |

Excluded from the compound list: 0.000 (sharp s, internal standard DSS/TSP) and a trace multiplet at 1.514 (≈0.2 rel., unassigned impurity — I can't name it, so it stays flagged rather than deleted).

What I verified vs. inferred:

- Verified from the data: shift positions, the −0.075 ppm reference error, the relative areas (measured as 2.72 : 2.65 : 2.81 : 3.03 : 4.18 on Mnova's normalisation).
- Inferred: the integer column. The four aromatic multiplets are equal within 10%, and the 3.90 line is 1.49× one of them. The only clean integer reading is 2:2:2:2:3 (11H), i.e. four 2H aromatic environments plus a 3H singlet. If you know the compound has only four 1H aromatics, then the 3.90 line is 1.5H, which cannot be right and would mean something else is buried under it.
- The two couplings I would not quote in a paper without looking at the expansions: the 2.4 Hz in the 7.368 td (a meta coupling here should be ~1–2 Hz; 2.4 looks like a fit artefact) and the "d, J = 4.5" at 3.900. A CH₂/CH₃ at 3.90 in D₂O has no obvious coupling partner, so that 4.5 Hz is most likely two coincident lines (an unresolved AB or a second species), not a real doublet. Worth a zoom before you publish it.
- I did not identify the compound; shifts alone (4 aromatic environments 7.29–7.79 + one line at 3.90, nothing else) are consistent with several structures and I won't name one from memory.

```json
{"peaks": [{"shift": 7.786, "range": [7.84, 7.76], "mult": "d", "J": [7.5], "integral": 2.0}, {"shift": 7.539, "range": [7.59, 7.50], "mult": "m", "J": [], "integral": 2.0}, {"shift": 7.368, "range": [7.42, 7.34], "mult": "td", "J": [7.5, 2.4], "integral": 2.0}, {"shift": 7.286, "range": [7.34, 7.22], "mult": "m", "J": [], "integral": 2.0}, {"shift": 3.900, "range": [3.94, 3.85], "mult": "s", "J": [], "integral": 3.0}]}
```