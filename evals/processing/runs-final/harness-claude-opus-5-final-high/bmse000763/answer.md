## Processing

One pass in MestReNova: Advised Processing (FT, window, zero-fill), automatic phase (ph0 −5.4°, ph1 +2.6°), full-auto Whittaker baseline, then referencing.

Checks I looked at before accepting the axis:
- The 7.26 line carries its ¹³C satellites (±104.5 Hz, ¹J ≈ 209 Hz) → it is genuinely residual CHCl₃, so **CDCl₃ confirmed** (header agrees).
- The sharp singlet at −0.009 ppm (S/N 93000) is TMS, and it implies an offset of only −0.009 ppm, which agrees with the satellite-confirmed solvent reference (±0.000). No re-referencing applied.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-202500/spectrum.png`
Processed document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-202500/processed.mnova`

## Peak table

No structure was supplied, so integrals are relative (normalised so the compound peaks sum to 16.0; on that scale the two methyl doublets come out near 3–4 H, which is what makes them useful anchors).

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (rel. H) |
|---|---|---|---|---|
| 4.96 | 5.03–4.86 | sext | 6.3 | 0.62 |
| 4.00 | 4.08–3.92 | q | 7.2 | 0.83 |
| 3.84 | 3.92–3.77 | quint | 6.7 | 0.85 |
| 2.49 | 2.56–2.39 | quint | 7.1 | 0.85 |
| 2.34 | 2.36–2.31 | m | – | 0.16 |
| 1.95 | 2.08–1.83 | m | – | 1.78 |
| 1.74 | 1.83–1.67 | m | – | 1.77 |
| 1.60 | 1.67–1.55 | m | – | 1.22 |
| 1.49 | 1.55–1.37 | m | – | 1.03 |
| 1.31 | 1.37–1.31 | m | – | 0.31 |
| 1.22 | 1.31–1.14 | d | 6.3 | 3.68 |
| 1.07 | 1.14–1.00 | d | 7.0 | 2.64 |

Excluded from the compound list: 7.26 (residual CHCl₃), −0.009 (TMS), 0.06 and 0.12 (trace silicone/siloxane), 0.86 (0.26 rel. H, aliphatic hydrocarbon impurity). The 2.34 and 1.31 entries are small and sit against the edges of the 2.49 and 1.49 envelopes — they may be shoulders of those multiplets rather than independent signals; I left them as separate rows because I cannot name them as anything else.

What the data say about the sample, stated separately from the processing: the integrals do not fit one simple compound. 2.49 (quint, 7.1) : 1.07 (d, 7.0) is a clean 1 H : 3 H CH₃–CH< pair, but on that same scale 4.96 (sext, 6.3) : 1.22 (d, 6.3) is about 1 : 6, so the 1.22 doublet must contain more than one methyl. There are four distinct ~1 H methine signals (4.96, 4.00, 3.84, 2.49) and no sp² CH anywhere. This looks like a mixture (or an oligomer with distinct end groups) rather than a single small molecule. Tell me what the compound is meant to be and I will assign it and re-scale the integrals to the H count.

```json
{"peaks": [
  {"shift": 4.96, "range": [4.86, 5.03], "mult": "sext", "J": [6.3], "integral": 0.62},
  {"shift": 4.00, "range": [3.92, 4.08], "mult": "q", "J": [7.2], "integral": 0.83},
  {"shift": 3.84, "range": [3.77, 3.92], "mult": "quint", "J": [6.7], "integral": 0.85},
  {"shift": 2.49, "range": [2.39, 2.56], "mult": "quint", "J": [7.1], "integral": 0.85},
  {"shift": 2.34, "range": [2.31, 2.36], "mult": "m", "J": [], "integral": 0.16},
  {"shift": 1.95, "range": [1.83, 2.08], "mult": "m", "J": [], "integral": 1.78},
  {"shift": 1.74, "range": [1.67, 1.83], "mult": "m", "J": [], "integral": 1.77},
  {"shift": 1.60, "range": [1.55, 1.67], "mult": "m", "J": [], "integral": 1.22},
  {"shift": 1.49, "range": [1.37, 1.55], "mult": "m", "J": [], "integral": 1.03},
  {"shift": 1.31, "range": [1.31, 1.37], "mult": "m", "J": [], "integral": 0.31},
  {"shift": 1.22, "range": [1.14, 1.31], "mult": "d", "J": [6.3], "integral": 3.68},
  {"shift": 1.07, "range": [1.00, 1.14], "mult": "d", "J": [7.0], "integral": 2.64}
]}
```