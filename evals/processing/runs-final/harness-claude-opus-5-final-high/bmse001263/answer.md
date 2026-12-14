## Processing

One pass in MestReNova: Advised Processing (FT with the acqus parameters, apodisation, zero-fill), automatic phase (ph0 −4.4°, ph1 +2.4°), full-auto Whittaker baseline, then referencing.

Reference checks, both independent and in agreement:
- residual CHCl₃ identified by its ¹³C satellites (±104.5 Hz, ¹J = 209 Hz) → set to 7.260 ppm
- TMS lands at −0.001 ppm (S/N 15700) on that same axis

500 MHz, CDCl₃. Plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-211604/spectrum.png` (processed document in the same folder).

## Peak table

Integrals scaled to 14 H. Solvent (7.26), water (1.58) and TMS (0.00) removed from the compound list.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral |
|---|---|---|---|---|
| 6.81 | 6.90–6.78 | d | 8.1 | 1H |
| 6.72 | 6.78–6.69 | m (overlapping dd + d) | 8.1, 2.0 | 2H |
| 5.95 | 6.00–5.92 | ddt | 16.9, 10.1, 6.7 | 1H |
| 5.07 | 5.18–5.03 | m (two dq) | — | 2H |
| 3.87 | 3.98–3.84 | s (two near-coincident OMe) | — | 6H |
| 3.34 | 3.42–3.31 | d (allylic dt) | 6.6, 1.6 | 2H |

Touch-ups I made to Mnova's automatic output, and why:
- Mnova fitted 6.809 as "dd, 2.3, 8.2". That region (6.90–6.78) holds the lone ortho-coupled H5; the 2.3 Hz component belongs to the 6.72 cluster bleeding in. Reported as d, 8.1.
- 6.72 is H3 (d, ~2.0) plus H6 (dd, 8.1, 2.0) overlapped — left as m with both J quoted.
- 5.95 was skipped by the automatic multiplet analysis; the vinyl CH of an allyl group is a ddt with trans 16.9, cis 10.1, and 6.7 to the CH₂, and its 0.67 raw integral is one proton low because the fit clipped the outer lines. Set to 1H.
- The 3.98–3.84 envelope integrates 6.56 → 6H, i.e. the two methoxy singlets, essentially coincident at this field.
- 3.34 is the allylic CH₂, d (6.6) with a 1.6 Hz allylic coupling; Mnova's "dt" is the same thing.

Integral sum 13.5 raw → 14H, matching C₁₁H₁₄O₂. The structure is identified from the spectrum, not from the file name; if the sample is meant to be something else, tell me and I will re-scale.

```json
{"peaks": [
  {"shift": 6.81, "range": [6.90, 6.78], "mult": "d", "J": [8.1], "integral": 1.0},
  {"shift": 6.72, "range": [6.78, 6.69], "mult": "m", "J": [8.1, 2.0], "integral": 2.0},
  {"shift": 5.95, "range": [6.00, 5.92], "mult": "ddt", "J": [16.9, 10.1, 6.7], "integral": 1.0},
  {"shift": 5.07, "range": [5.18, 5.03], "mult": "m", "J": [], "integral": 2.0},
  {"shift": 3.87, "range": [3.98, 3.84], "mult": "s", "J": [], "integral": 6.0},
  {"shift": 3.34, "range": [3.42, 3.31], "mult": "d", "J": [6.6], "integral": 2.0}
]}
```