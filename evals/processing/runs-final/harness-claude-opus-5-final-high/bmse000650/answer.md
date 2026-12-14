## What I did

One pass in MestReNova: Advised Processing (FT with the DSP/group-delay handling for this Bruker dataset), automatic phase (ph0 −7.4, ph1 5.3), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis. Acquisition from `acqus`: `zgcppr` (water presaturation), 500 MHz (SFO1 499.842), D2O, 298.1 K, NS = 16.

**Spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-201142/spectrum.png`
**Mnova document:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-201142/processed.mnova`

Referencing: the first pass set HDO to 4.79. Water is presaturated here, so that line is a poor reference, and there is a sharp S/N 820 singlet at −0.078 ppm — the internal silane standard. I re-referenced onto it (+0.078 ppm to the axis). Everything below is on that scale.

## Identity (inferred, and it sets the integral scale)

The sample is **cholic acid / cholate** (C24H40O5, MW 408.58, InChIKey BHQCQFFYRZLCQQ-OELDTZBJSA-N), verified against nmrshiftdb2 experimental analogs at the closest matching radius (r = 5):

| proton | DB median | observed |
|---|---|---|
| H-12 | 3.98 | 4.03 |
| H-7 | 3.83 | 3.87 |
| H-3 | 3.46 | 3.45 |
| 21-CH3 | 1.02 | 0.98 |
| 19-CH3 | 0.85 | 0.89 |
| 18-CH3 | 0.69 | 0.69 |

Nothing is left unexplained. The CH2CO2⁻ at 2.14 (vs 2.25 for the free acid) says it is dissolved as the carboxylate. Non-exchangeable H count = 36; the 3 OH and the CO2H are gone to D2O.

## Peak table

Integrals scaled to the two clean 3H methyl singlets (0.89 and 0.69, which integrate equal to within 1%).

| δ (ppm) | range | mult | J (Hz) | int (H) | assignment |
|---|---|---|---|---|---|
| 4.03 | 4.05–3.98 | br s (W½ ≈ 7 Hz) | – | 1.0 | H-12β |
| 3.87 | 3.89–3.80 | br s (W½ ≈ 9 Hz) | – | 1.1 | H-7β |
| 3.45 | 3.49–3.35 | tt | 10.9, 5.3 | 1.0 | H-3α (ax: 2 × ax–ax, 2 × ax–eq) |
| 2.14 | 2.29–2.02 | m | – | 4.9 | H-23 (CH2CO2⁻) + ring H |
| 1.97 | 2.02–1.93 | m | – | 1.3 | ring CH/CH2 |
| 1.84 | 1.93–1.74 | m | – | 4.9 | ring CH/CH2 |
| 1.73 | 1.74–1.72 | m | – | 1.1 | ring CH/CH2 |
| 1.70 | 1.72–1.66 | m | – | 2.6 | ring CH/CH2 |
| 1.63 | 1.66–1.62 | m | – | 1.5 | ring CH/CH2 |
| 1.59 | 1.62–1.55 | m | – | 1.8 | ring CH/CH2 |
| 1.49 | 1.55–1.45 | m | – | 2.3 | ring CH/CH2 |
| 1.39 | 1.45–1.33 | m | – | 4.5 | ring CH/CH2 |
| 1.27 | 1.31–1.22 | m | – | 0.8 | ring CH/CH2 |
| 1.10 | 1.14–1.09 | m | – | 0.2 | ring CH |
| 1.06 | 1.09–1.03 | m | – | 1.0 | ring CH |
| 1.02 | 1.03–1.00 | m | – | 0.5 | ring CH |
| 0.98 | 1.00–0.92 | d (+ overlapping m) | 5.6 | 4.1 | 21-CH3 (3H) + 1 ring H |
| 0.89 | 0.92–0.87 | s | – | 3.0 | 19-CH3 |
| 0.69 | 0.74–0.67 | s | – | 3.0 | 18-CH3 |

Not compound: the silane standard singlet at 0.00 (reference) and the presaturated HDO notch at 4.79.

## Where I overrode the automated output

- Mnova labelled 1.73, 1.63, 1.10, 1.02, 0.89 and the two downfield CHOH signals as **singlets**. For the five in the 1.0–1.8 envelope that is a GSD deconvolution artifact of slicing a continuous steroid envelope, so I call them **m**; the 4.03 and 3.87 lines are genuinely narrow (equatorial-type H-12/H-7 with only small couplings), so **br s** is fair there.
- I deleted the J values Mnova printed for the envelope multiplets (1.70 "dd 4.7, 11.1", 1.49 "t 11.8", 1.39 "q 9.1", 1.27 "d 10.6", 1.06 "dd 6.5, 12.1", 1.97 "dt 5.1, 10.7"). Those come from fitting overlapping lines and are not measurable couplings.
- H-3 was reported "td 5.3, 10.9". Chemically it is a 3α-axial proton with two ax–ax and two ax–eq partners, i.e. a **tt**; I relabelled it and kept the two fitted J values.
- The 0.98 doublet: fitted J = 5.6 Hz. A secondary methyl should be 6.3–6.6 Hz; the low value is from the overlapping ring proton under it. Treat 5.6 as a lower bound.

**One caveat on the integrals.** The scaled values sum to 40.7 H against 36 expected. The three CHOH and the two methyl singlets are internally consistent (1.0, 1.1, 1.0, 3.0, 3.0), so the excess is concentrated in the 0.9–2.3 envelope, where GSD over-counts area against a curved baseline — those rows are good to roughly ±20%, the resolved rows to ±5%. If you need quantitative numbers in the envelope, integrate it as one block (0.92–2.29 ≈ 24 H plus the 21-CH3) rather than as 15 pieces.

Condensed, SI style:

> ¹H NMR (500 MHz, D2O) δ 4.03 (br s, 1H), 3.87 (br s, 1H), 3.45 (tt, J = 10.9, 5.3 Hz, 1H), 2.29–0.92 (m, ~28H, incl. 0.98 (d, J ≈ 6 Hz, 3H)), 0.89 (s, 3H), 0.69 (s, 3H).

```json
{"peaks": [{"shift": 4.03, "range": [3.98, 4.05], "mult": "br s", "J": [], "integral": 1.0}, {"shift": 3.87, "range": [3.80, 3.89], "mult": "br s", "J": [], "integral": 1.1}, {"shift": 3.45, "range": [3.35, 3.49], "mult": "tt", "J": [10.9, 5.3], "integral": 1.0}, {"shift": 2.14, "range": [2.02, 2.29], "mult": "m", "J": [], "integral": 4.9}, {"shift": 1.97, "range": [1.93, 2.02], "mult": "m", "J": [], "integral": 1.3}, {"shift": 1.84, "range": [1.74, 1.93], "mult": "m", "J": [], "integral": 4.9}, {"shift": 1.73, "range": [1.72, 1.74], "mult": "m", "J": [], "integral": 1.1}, {"shift": 1.70, "range": [1.66, 1.72], "mult": "m", "J": [], "integral": 2.6}, {"shift": 1.63, "range": [1.62, 1.66], "mult": "m", "J": [], "integral": 1.5}, {"shift": 1.59, "range": [1.55, 1.62], "mult": "m", "J": [], "integral": 1.8}, {"shift": 1.49, "range": [1.45, 1.55], "mult": "m", "J": [], "integral": 2.3}, {"shift": 1.39, "range": [1.33, 1.45], "mult": "m", "J": [], "integral": 4.5}, {"shift": 1.27, "range": [1.22, 1.31], "mult": "m", "J": [], "integral": 0.8}, {"shift": 1.10, "range": [1.09, 1.14], "mult": "m", "J": [], "integral": 0.2}, {"shift": 1.06, "range": [1.03, 1.09], "mult": "m", "J": [], "integral": 1.0}, {"shift": 1.02, "range": [1.00, 1.03], "mult": "m", "J": [], "integral": 0.5}, {"shift": 0.98, "range": [0.92, 1.00], "mult": "d", "J": [5.6], "integral": 4.1}, {"shift": 0.89, "range": [0.87, 0.92], "mult": "s", "J": [], "integral": 3.0}, {"shift": 0.69, "range": [0.67, 0.74], "mult": "s", "J": [], "integral": 3.0}]}
```