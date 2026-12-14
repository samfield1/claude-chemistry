## Processing

One pass in MestReNova was enough: Advised Processing (apodization, zero-fill, FT), automatic phase (ph0 −1.6, ph1 +0.1), full-auto Whittaker baseline, then referencing on the internal standard singlet (line found at 0.004 → set to 0.000).

Acquisition parameters (read from `acqus`), which settle the one flag the automation raised:

- `SOLVENT = D2O`, `SFO1 = 499.842 MHz` → **1H, 500 MHz, D2O, 300 K, NS = 4**
- `PULPROG = zgpr`, `O1 = 2349.75 Hz` = **4.70 ppm** → water presaturation was on exactly at the HDO frequency. That is why the 4.79 ppm residual line is missing, so the "header may be wrong" warning is a false alarm. No solvent re-assignment needed.
- Reference: sharp singlet at 0.00 ppm, S/N 28. In D2O this is almost certainly DSS rather than TMS (TMS is not water-soluble). Either way it is a valid 0 ppm internal standard, so the axis stands. Caveat: if it is DSS, its weaker CH2 multiplets (~0.63, 1.75, 2.91) sit under the compound envelope.

Spectrum (plot): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-184501/spectrum.png`
Processed document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-184501/processed.mnova`

## Peak table

No structure was supplied, so integrals are the measured relative values from Mnova's normalisation. That normalisation happens to land close to 1.00 per proton (the four resolved one-proton *dd*/*m* at 2.22–1.94 come out 0.91–0.98), so read the numbers as approximate proton counts. Total integral ≈ 31.9.

| δ (ppm) | Range (ppm) | Mult. | J (Hz) | Integral (rel.) | ≈ H |
|---|---|---|---|---|---|
| 7.27 | 7.31–7.24 | m | – | 1.67 | 2 |
| 7.07 | 7.11–7.03 | m | – | 1.77 | 2 |
| 3.54 | 3.59–3.49 | m | – | 1.75 | 2 |
| 3.33 | 3.35–3.30 | s | – | 0.52 | impurity (methanol, 3.34 in D2O) |
| 2.69 | 2.74–2.62 | m | – | 2.76 | 3 |
| 2.22 | 2.27–2.18 | dd | 13.3, 8.5 | 0.91 | 1 |
| 2.11 | 2.15–2.07 | dd | 11.9, 7.3 | 0.92 | 1 |
| 2.04 | 2.07–1.99 | dd | 11.9, 7.4 | 0.98 | 1 |
| 1.94 | 1.99–1.88 | m | ~13.9, 6.9 | 0.97 | 1 |
| 1.53 | 1.59–1.46 | m | – | 1.83 | 2 |
| 1.26 | 1.28–1.19 | m (br) | – | 8.87 | ~9 |
| 1.03 | 1.07–0.96 | d (×2, overlapping) | 6.4 | 5.64 | 6 |
| 0.76 | 0.81–0.72 | d | 6.5 | 2.86 | 3 |

Touch-ups I made to the automated output, and why:

- **1.53** — Mnova fitted "dt 10.6, 21.1". A 21 Hz coupling is not physical here for a CH2/CH in a freely rotating chain; this is two overlapping signals fitted as one. Reported as *m*.
- **3.54** — fitted "dqd 2.1, 6.1, 12.4" over ~2H. The three-J fit is not reliable across an overlapped 2H envelope; reported as *m*.
- **1.03** — fitted "dd 2.6, 6.3" with 5.6H. A 6H signal cannot be one *dd*; this is two methyl doublets (J ≈ 6.4 Hz) nearly coincident.
- **1.26** — classified "s" but it is a broad overlapped envelope (~9H), not a singlet.
- **2.11 / 2.04** — these two share J = 11.9 Hz and are the geminal pair of one diastereotopic CH2; the J reciprocity holds, so I left them as fitted.
- **3.33** — moved out of the compound list as methanol.
- **0.00** — reference standard (DSS/TMS), not listed as a compound peak.

What I did not do: identify the compound. The pattern (2H + 2H aromatic AA'BB', three methyl doublets' worth of intensity at 1.03/0.76, a ~9H envelope at 1.26) is consistent with a para-substituted arene bearing a branched aliphatic chain, but I will not assign a structure from a 1H spectrum alone — a 13C/HSQC or the BMRB entry metadata would settle it.

```json
{"peaks": [{"shift": 7.274, "range": [7.24, 7.31], "mult": "m", "J": [], "integral": 1.67}, {"shift": 7.072, "range": [7.03, 7.11], "mult": "m", "J": [], "integral": 1.77}, {"shift": 3.543, "range": [3.49, 3.59], "mult": "m", "J": [], "integral": 1.75}, {"shift": 3.328, "range": [3.30, 3.35], "mult": "s", "J": [], "integral": 0.52}, {"shift": 2.691, "range": [2.62, 2.74], "mult": "m", "J": [], "integral": 2.76}, {"shift": 2.224, "range": [2.18, 2.27], "mult": "dd", "J": [13.3, 8.5], "integral": 0.91}, {"shift": 2.108, "range": [2.07, 2.15], "mult": "dd", "J": [11.9, 7.3], "integral": 0.92}, {"shift": 2.036, "range": [1.99, 2.07], "mult": "dd", "J": [11.9, 7.4], "integral": 0.98}, {"shift": 1.936, "range": [1.88, 1.99], "mult": "m", "J": [13.9, 6.9], "integral": 0.97}, {"shift": 1.532, "range": [1.46, 1.59], "mult": "m", "J": [], "integral": 1.83}, {"shift": 1.259, "range": [1.19, 1.28], "mult": "m", "J": [], "integral": 8.87}, {"shift": 1.034, "range": [0.96, 1.07], "mult": "d", "J": [6.4], "integral": 5.64}, {"shift": 0.761, "range": [0.72, 0.81], "mult": "d", "J": [6.5], "integral": 2.86}]}
```