**Processed.** 1H, 400 MHz, D2O. Advised Processing → FT, automatic phase (ph0 −0.6°, ph1 +0.2°), full-auto Whittaker baseline, then referencing.

Spectrum (PNG): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-190241/spectrum.png`
Mnova document (re-openable): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-190241/processed.mnova`

Referencing note: the header solvent (D2O) is confirmed by the strong HDO line, and there is a sharp S/N-44 singlet at 0.000 ppm — DSS/TSP. Since HDO drifts with temperature, the axis is locked to that standard; HDO then falls at 4.82, which is where it belongs. No corrective reprocessing was needed.

### Peak table

Four compound signals, all singlets; nothing in the spectrum shows resolved coupling. Integrals normalized to the smallest (1H) signal, giving 1:2:2:3 = 8 H.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 7.61 | 7.63–7.59 | s | – | 1.0 |
| 4.70 | 4.72–4.68 | s | – | 2.0 |
| 4.30 | 4.32–4.24 | s | – | 2.0 |
| 2.46 | 2.48–2.41 | s | – | 3.0 |

Changes I made to Mnova's automatic output:
- Removed the 4.88–4.73 "multiplet" (int 52.8) — that is HDO, not compound.
- Removed the 0.22-H line at 2.32. It is too narrow to be part of the 2.46 singlet and far too intense (7.5% of it) to be a 13C satellite (expected 0.55% per side, and it would need a partner at 2.62). Treat it as a minor impurity, ~0.2 H relative to the main set.
- Rounded integrals to whole H on the 1:2:2:3 assumption.

Structural read-out, inferred not verified: one aromatic/heteroaromatic or olefinic CH (7.61), two isolated CH2 groups with no vicinal neighbours (4.70 and 4.30), and one CH3 on sp2 carbon (2.46). The 4.70 integral is the least reliable number in the table because it sits on the flank of the HDO line; if you need it accurately, re-run with presaturation or WET.

```json
{"peaks": [{"shift": 7.61, "range": [7.59, 7.63], "mult": "s", "J": [], "integral": 1.0}, {"shift": 4.70, "range": [4.68, 4.72], "mult": "s", "J": [], "integral": 2.0}, {"shift": 4.30, "range": [4.24, 4.32], "mult": "s", "J": [], "integral": 2.0}, {"shift": 2.46, "range": [2.41, 2.48], "mult": "s", "J": [], "integral": 3.0}]}
```