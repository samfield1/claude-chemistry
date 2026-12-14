## Spectrum

Processed in MestReNova: Advised Processing (exponential apodization + FT), automatic phase (ph0 −1.1, ph1 +0.5), full-auto Whittaker baseline, referenced on the acetone-d6 residual (2.067 → 2.050 ppm). 500 MHz (SFO1 499.84), acetone-d6, TMS present at 0.00.

Plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-172354/spectrum.png`
Processed document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-172354/processed.mnova`

Checks: header solvent (acetone) agrees with the residual at 2.05; the sharp line at −0.002 is TMS and agrees with the solvent reference to within 0.002 ppm, so no re-referencing was applied.

## What the sample is

Four aromatic multiplets of equal area in a 2 d + 2 td pattern, plus one broad exchangeable singlet at 10.38, is carbazole (C12H9N, C2v, 4 CH environments × 2H + NH). Mnova's automatic analysis called the three upfield aromatics "m" and quoted no J; I re-read the line positions off the processed spectrum and they are clean first-order patterns (values below, ±0.3 Hz).

The 2.96 singlet is **not** compound: it is H2O/HDO in the acetone-d6 (≈3.8H equivalent). Its presence is why the NH integrates low (0.75H instead of 1H) — partial N–H/D exchange.

## Peak table (compound)

| δ (ppm) | range (ppm) | mult | J (Hz) | integral | assignment |
|---|---|---|---|---|---|
| 10.38 | 10.44–10.31 | br s | – | 0.75 (1H, exch.) | N9–H |
| 8.115 | 8.15–8.09 | d | 7.8 | 2H | H4/H5 |
| 7.509 | 7.54–7.48 | d | 8.1 | 2H | H1/H8 |
| 7.382 | 7.43–7.34 | td | 7.6, 1.1 | 2H | H2/H7 |
| 7.173 | 7.22–7.13 | td | 7.4, 0.9 | 2H | H3/H6 |

Integrals normalized so the aromatic signals are 2H each (Mnova's 9H auto-scaling was skewed by the water peak being inside the normalization set).

Non-compound lines, excluded: 2.961 (s, H2O), 2.050 (acetone-d6), −0.002 (TMS), 2.477 (trace, ~0.3%), 8.535 and 8.063 (traces, <0.5% each).

Two notes on what is inferred rather than measured: the ring assignment follows the indole shift order (H4 ≫ H7 > H6 > H5 mapped onto H4 > H1 > H2 > H3); the two triplets are frequently printed the other way round in the literature, and nothing in a 1D 1H spectrum distinguishes them — a NOESY or HMBC would be needed. The ~1 Hz meta coupling on the triplets is at the edge of the digital resolution.

```json
{"peaks": [{"shift": 10.38, "range": [10.44, 10.31], "mult": "br s", "J": [], "integral": 0.75}, {"shift": 8.115, "range": [8.15, 8.09], "mult": "d", "J": [7.8], "integral": 2.0}, {"shift": 7.509, "range": [7.54, 7.48], "mult": "d", "J": [8.1], "integral": 2.0}, {"shift": 7.382, "range": [7.43, 7.34], "mult": "td", "J": [7.6, 1.1], "integral": 2.0}, {"shift": 7.173, "range": [7.22, 7.13], "mult": "td", "J": [7.4, 0.9], "integral": 2.0}]}
```