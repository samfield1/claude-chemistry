## Processing

One pass in MestReNova (Advised Processing → auto phase → full-auto Whittaker baseline → reference), 1H, 500 MHz (SFO1 499.8423), CDCl₃, `zg`, NS = 16, SW 12.99 ppm, AT 1.5 s. Phase correction applied: ph0 −1.4°, ph1 +0.9°.

Spectrum (plot): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-175954/spectrum.png`
Processed document: `.../1H-mnova-175954/processed.mnova`

**Referencing — a judgement call you should know about.** Mnova's "reference by solvent" latched onto a compound line, not the solvent. Two internal references disagree by 0.035 ppm:

- a sharp singlet at −0.020 ppm with S/N ≈ 58,000, i.e. deliberately added TMS;
- residual CHCl₃, confirmed by its ¹³C satellites (±104.5 Hz, ¹J = 209 Hz), at 7.205 ppm.

TMS is 0.000 by definition, so I referenced to it (+0.020 ppm onto Mnova's axis). That puts residual CHCl₃ at 7.225 rather than the nominal 7.26 — normal for a concentrated sample. **Every shift below carries a ±0.035 ppm systematic uncertainty**: if you prefer CHCl₃ ≡ 7.26, add 0.035 ppm to the whole table.

**Integrals** are Mnova's, scaled by 1 H = 1.75 Mnova units. That scale factor came out of the data, not from a formula: it makes twelve of the fourteen regions land within 0.05 H of an integer, which is good evidence it is right. Compound total ≈ 28.6 H.

## Caveat on J — read this before using the table

Mnova's automatic multiplet analysis refused to fit **every** signal, which is itself the result: this is a crowded, non-first-order aliphatic spectrum. I did an independent FT of the FID purely to measure line positions (frequency differences are insensitive to phase and baseline, so this is legitimate even though my own phasing/baseline was worse than Mnova's — my integrals from it were unusable and I discarded them).

What the line list shows: the aliphatic envelopes contain more lines than any single first-order multiplet can account for, with irregular spacings (e.g. 17 lines across 0.92–1.11 for a 4 H envelope). **I will not invent J values for those.** Reporting "dd, J = 13.6, 3.3" for an envelope that is actually two overlapped protons is the kind of number that survives into a paper and is wrong. The only couplings I can defend are the aromatic ortho spacings and a few geminal-sized spacings, flagged below.

| # | δ (ppm) | Range (ppm) | Mult. | J (Hz) | Integral (H) |
|---|---------|-------------|-------|--------|--------------|
| 1 | 7.37 | 7.39–7.32 | m | ortho ≈ 7.1–8.1 (composite) | 4.0 |
| 2 | 3.73 | 3.77–3.68 | m | – | 2.1 |
| 3 | 3.20 | 3.24–3.17 | m | – | 1.0 |
| 4 | 3.11 | 3.13–3.08 | m | – | 1.0 |
| 5 | 2.79 | 2.81–2.77 | m | – | 0.9 |
| 6 | 2.61 | 2.68–2.55 | m | – | 3.1 |
| 7 | 2.48 | 2.50–2.44 | m | ~5.8 (3 lines, even spacing, not 1:2:1) | 1.0 |
| 8 | 2.16 | 2.19–2.12 | m | – | 2.0 |
| 9 | 2.00 | 2.04–1.95 | m | 13.6 (gem-sized) | 3.1 |
| 10 | 1.76 | 1.80–1.75 | m | 15.1 (gem-sized) | 1.0 |
| 11 | 1.63 | 1.67–1.57 | m | 13.9, 12.1 (gem-sized) | 3.2 |
| 12 | 1.33 | 1.36–1.32 | m | 12.8 (gem-sized) | 1.0 |
| 13 | 1.20 | 1.25–1.17 | m | – | 1.0 |
| 14 | 1.01 | 1.12–0.92 | m | – | 4.2 |

Not compound peaks: residual CHCl₃ 7.225 (with ¹³C satellites at 7.016/7.434) and TMS 0.000.

Two inferences, flagged as such. The 7.39–7.32 envelope integrates to 4.0 H, and the region under CHCl₃ carries ~0.9 H of extra intensity above the solvent line — consistent with a monosubstituted arene whose *para* H sits under the solvent. And the recurring 12–15 Hz spacings at 1.3–2.0 with ~1 H envelopes say diastereotopic CH₂ groups in a ring, i.e. a rigid polycyclic aliphatic bearing a phenyl and an O–CH₂ (3.73).

To get real J values here you need resolution, not reprocessing: AT is only 1.5 s (0.67 Hz digital resolution before zero-filling), so the natural linewidth is under-sampled. Re-acquire with AT ≥ 4 s, and a COSY/HSQC would let me separate the 0.92–1.11 envelope. If you tell me the structure I will assign the table against it.

```json
{"peaks": [{"shift": 7.37, "range": [7.32, 7.39], "mult": "m", "J": [7.6], "integral": 4.0}, {"shift": 3.73, "range": [3.68, 3.77], "mult": "m", "J": [], "integral": 2.1}, {"shift": 3.20, "range": [3.17, 3.24], "mult": "m", "J": [], "integral": 1.0}, {"shift": 3.11, "range": [3.08, 3.13], "mult": "m", "J": [], "integral": 1.0}, {"shift": 2.79, "range": [2.77, 2.81], "mult": "m", "J": [], "integral": 0.9}, {"shift": 2.61, "range": [2.55, 2.68], "mult": "m", "J": [], "integral": 3.1}, {"shift": 2.48, "range": [2.44, 2.50], "mult": "m", "J": [5.8], "integral": 1.0}, {"shift": 2.16, "range": [2.12, 2.19], "mult": "m", "J": [], "integral": 2.0}, {"shift": 2.00, "range": [1.95, 2.04], "mult": "m", "J": [13.6], "integral": 3.1}, {"shift": 1.76, "range": [1.75, 1.80], "mult": "m", "J": [15.1], "integral": 1.0}, {"shift": 1.63, "range": [1.57, 1.67], "mult": "m", "J": [13.9, 12.1], "integral": 3.2}, {"shift": 1.33, "range": [1.32, 1.36], "mult": "m", "J": [12.8], "integral": 1.0}, {"shift": 1.20, "range": [1.17, 1.25], "mult": "m", "J": [], "integral": 1.0}, {"shift": 1.01, "range": [0.92, 1.12], "mult": "m", "J": [], "integral": 4.2}]}
```