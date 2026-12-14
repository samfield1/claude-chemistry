## Processing

One pass in MestReNova: Advised Processing (FT, window, zero-fill), automatic phase (ph0 −5.1, ph1 +2.6), full-auto Whittaker baseline, then referenced on the residual CD₃OD line (3.302 → 3.310 ppm). 500 MHz, methanol‑d₄. No corrective re-reference was needed — no TMS present, and the HDO peak at 4.92 and CD₃OD at 3.31 are both where they belong.

Spectrum plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-202706/spectrum.png`
Processed document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-202706/processed.mnova`

## What the spectrum is

Inferred from the peak pattern, not from the BMRB entry metadata: **α‑lipoic acid**, 5‑(1,2‑dithiolan‑3‑yl)pentanoic acid, C₈H₁₄O₂S₂ (verified formula; 14 H total, 13 observed, the CO₂H exchanged in CD₃OD). The diagnostic set is the one‑proton CHS at 3.58, the two diastereotopic S‑CH₂ protons at 3.18/3.10 with an ~11–12 Hz geminal coupling, the widely separated ring CH₂ pair at 2.47/1.90, and the 2H triplet at 2.22 for CH₂CO₂H. Integrals below are Mnova's relative values rescaled so the eight compound multiplets sum to 13 H (factor 0.935), then rounded.

## Peak table

| δ (ppm) | Range (ppm) | Mult. | J (Hz) | Int. (H) | Assignment |
|---|---|---|---|---|---|
| 3.58 | 3.68–3.54 | m (app. dq) | ~8.9, 6.4 | 1 | H3, S–CH ring |
| 3.18 | 3.24–3.14 | ddd | 12.1, 7.1, 5.4 | 1 | H5a, S–CH₂ |
| 3.10 | 3.14–3.06 | ddd (app. dt) | 11.1, 6.9, 6.9 | 1 | H5b, S–CH₂ |
| 2.47 | 2.57–2.42 | m (app. dq) | ~12.5, 6.3 | 1 | H4a, ring CH₂ |
| 2.22 | 2.32–2.19 | t | 7.5 | 2 | CH₂CO₂H |
| 1.90 | 1.96–1.84 | m (app. dq) | ~13.6, 6.9 | 1 | H4b, ring CH₂ |
| 1.68 | 1.82–1.56 | m | – | 4 | CH₂ (×2), chain |
| 1.47 | 1.56–1.39 | m | – | 2 | CH₂, chain |

Not compound: 4.92 (HDO), 3.31 (residual CD₃OD quintet), 2.16 (s, acetone, ~0.3 H relative). The 6.78 and 4.64 lines Mnova listed are at 0.01–0.05 H and are noise/trace, discarded.

Two caveats. The 3.58, 2.47 and 1.90 signals are each four- or five-spin multiplets; the "dq" labels are Mnova's fits to the strongest couplings, so treat those J values as approximate line spacings rather than resolved constants. The 2.19–2.32 window picks up the low-field edge of the 2.47 multiplet, which is why its raw integral was 2.42 before scaling.

```json
{"peaks": [{"shift": 3.58, "range": [3.54, 3.68], "mult": "m", "J": [8.9, 6.4], "integral": 1.0}, {"shift": 3.18, "range": [3.14, 3.24], "mult": "ddd", "J": [12.1, 7.1, 5.4], "integral": 1.0}, {"shift": 3.10, "range": [3.06, 3.14], "mult": "ddd", "J": [11.1, 6.9, 6.9], "integral": 1.0}, {"shift": 2.47, "range": [2.42, 2.57], "mult": "m", "J": [12.5, 6.3], "integral": 1.0}, {"shift": 2.22, "range": [2.19, 2.32], "mult": "t", "J": [7.5], "integral": 2.0}, {"shift": 1.90, "range": [1.84, 1.96], "mult": "m", "J": [13.6, 6.9], "integral": 1.0}, {"shift": 1.68, "range": [1.56, 1.82], "mult": "m", "J": [], "integral": 4.0}, {"shift": 1.47, "range": [1.39, 1.56], "mult": "m", "J": [], "integral": 2.0}]}
```