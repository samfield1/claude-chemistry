## Processing

One pass in MestReNova was enough: Advised Processing (FT, window, zero-fill), automatic phase (ph0 1.3, ph1 3.2), full-auto Whittaker baseline, solvent reference. **1H, 500 MHz, CDCl₃.**

Checks, and what I did with them:
- Residual CHCl₃ singlet at 7.260 confirmed by its ¹³C satellites (±104.5 Hz, J = 209 Hz) → solvent is CDCl₃ and the reference is right.
- Sharp singlet at −0.007 (S/N 47255) = TMS. It implies a −0.007 ppm offset (3.5 Hz); the satellite-confirmed solvent line implies 0.000. The two agree to within the linewidth, so **I did not re-reference**.
- Removed from the compound list: 7.26 (CHCl₃), −0.01 (TMS). The sharp 0.02-ppm-wide line at 1.62 is almost certainly residual H₂O sitting on the aliphatic envelope — it is left in the table but flagged.

Spectrum (plot): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-211951/spectrum.png`
Processed document: `.../1H-mnova-211951/processed.mnova`

Integrals are **relative** (Mnova normalisation) — you gave no structure, so there is nothing to scale them to an H count. They sum to ≈57 units. Taken at face value the spectrum does not look like one clean compound: the 1.3–2.4 envelope carries ~35 of those 57 units against a 2.3-unit downfield multiplet, so treat this as a mixture (or a sample with a large aliphatic impurity) rather than forcing a per-proton reading.

| # | δ (ppm) | Range (ppm) | Mult | J (Hz) | Integral (rel.) |
|---|---------|-------------|------|--------|-----------------|
| 1 | 7.74 | 7.84–7.70 | dt | 6.1, 2.2 | 2.26 |
| 2 | 6.49 | 6.50–6.48 | m | – | 0.17 |
| 3 | 6.30 | 6.31–6.29 | m | – | 0.16 |
| 4 | 6.09 | 6.19–6.03 | m | – | 1.94 |
| 5 | 5.44 | 5.52–5.37 | m | – | 3.26 |
| 6 | 5.27 | 5.28–5.27 | m | – | 0.13 |
| 7 | 5.00 | 5.01–4.99 | m | – | 0.20 |
| 8 | 4.92 | 4.98–4.88 | ddd | 8.8, 6.4, 2.4 | 1.71 |
| 9 | 3.65 | 3.67–3.65 | m | – | 0.14 |
| 10 | 3.51 | 3.57–3.44 | m | – | 2.18 |
| 11 | 3.15 | 3.23–3.08 | m | – | 2.17 |
| 12 | 3.01 | 3.08–2.91 | m | – | 4.44 |
| 13 | 2.21 | 2.35–2.04 | m | – | 8.74 |
| 14 | 1.88 | 1.97–1.78 | m | – | 6.31 |
| 15 | 1.70 | 1.74–1.63 | m | – | 1.53 |
| 16 | 1.62 | 1.63–1.61 | s | – | 2.05 (likely H₂O) |
| 17 | 1.55 | 1.61–1.46 | m | – | 6.67 |
| 18 | 1.38 | 1.44–1.31 | d | 6.6 | 7.11 |
| 19 | 1.03 | 1.09–0.99 | d (app.) | 8.3 | 6.44 |
| 20 | 0.96 | 0.98–0.93 | s | – | 0.87 |
| 21 | 0.88 | 0.93–0.84 | m | – | 1.17 |

Edits I made to Mnova's automatic output, so you can judge them:
- Merged 5.52–5.51 into 5.50–5.37 (contiguous, one envelope) and 2.07–2.04 into 2.35–2.10; merged the 0.98 spike into 0.98–0.93.
- Relabelled Mnova's "pd 2.3, 6.6" at 6.09 and "p 1.5" at 1.70 as **m** — a 1.5 Hz pentet in a 0.11 ppm envelope is not a real multiplet.
- #19 is labelled apparent d: 8.3 Hz is large for a CH₃–CH doublet and this could equally be two singlets 0.017 ppm apart. #18 (J = 6.6) is a credible methyl doublet, but it sits in a crowded region, so the J is from the fit, not from a clean first-order pattern.
- Peaks 2, 3, 6, 7, 9 are small (0.1–0.2 rel.) and may be impurity or satellite lines; keep or discard once you tell me the structure.

```json
{"peaks": [{"shift": 7.74, "range": [7.84, 7.70], "mult": "dt", "J": [6.1, 2.2], "integral": 2.26}, {"shift": 6.49, "range": [6.50, 6.48], "mult": "m", "J": [], "integral": 0.17}, {"shift": 6.30, "range": [6.31, 6.29], "mult": "m", "J": [], "integral": 0.16}, {"shift": 6.09, "range": [6.19, 6.03], "mult": "m", "J": [], "integral": 1.94}, {"shift": 5.44, "range": [5.52, 5.37], "mult": "m", "J": [], "integral": 3.26}, {"shift": 5.27, "range": [5.28, 5.27], "mult": "m", "J": [], "integral": 0.13}, {"shift": 5.00, "range": [5.01, 4.99], "mult": "m", "J": [], "integral": 0.20}, {"shift": 4.92, "range": [4.98, 4.88], "mult": "ddd", "J": [8.8, 6.4, 2.4], "integral": 1.71}, {"shift": 3.65, "range": [3.67, 3.65], "mult": "m", "J": [], "integral": 0.14}, {"shift": 3.51, "range": [3.57, 3.44], "mult": "m", "J": [], "integral": 2.18}, {"shift": 3.15, "range": [3.23, 3.08], "mult": "m", "J": [], "integral": 2.17}, {"shift": 3.01, "range": [3.08, 2.91], "mult": "m", "J": [], "integral": 4.44}, {"shift": 2.21, "range": [2.35, 2.04], "mult": "m", "J": [], "integral": 8.74}, {"shift": 1.88, "range": [1.97, 1.78], "mult": "m", "J": [], "integral": 6.31}, {"shift": 1.70, "range": [1.74, 1.63], "mult": "m", "J": [], "integral": 1.53}, {"shift": 1.62, "range": [1.63, 1.61], "mult": "s", "J": [], "integral": 2.05}, {"shift": 1.55, "range": [1.61, 1.46], "mult": "m", "J": [], "integral": 6.67}, {"shift": 1.38, "range": [1.44, 1.31], "mult": "d", "J": [6.6], "integral": 7.11}, {"shift": 1.03, "range": [1.09, 0.99], "mult": "d", "J": [8.3], "integral": 6.44}, {"shift": 0.96, "range": [0.98, 0.93], "mult": "s", "J": [], "integral": 0.87}, {"shift": 0.88, "range": [0.93, 0.84], "mult": "m", "J": [], "integral": 1.17}]}
```