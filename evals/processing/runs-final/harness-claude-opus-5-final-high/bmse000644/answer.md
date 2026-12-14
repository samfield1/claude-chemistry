## Processing

One pass through MestReNova: Advised Processing (window + FT + zero-fill), automatic phase (ph0 −3.4, ph1 +0.2), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis. 400 MHz, D2O, `zgpr` (water presaturation), 4 scans, 306 K.

**Referencing — one correction applied.** Mnova first referenced the residual HDO line (4.904 → 4.790). That put the sharp singlet of the internal standard at −0.090 ppm, i.e. on the raw spectrometer axis the standard sits at 0.024 ppm — the sample was already referenced to an internal silane standard (TMS/DSS; DSS is standard for this kind of D2O sample). HDO is a poor reference here (it is temperature- and salt-dependent, and expected nearer 4.7 at 306 K). I re-referenced the silane line to 0.000, which shifted the axis +0.090 ppm. Independent support: the quintet at 3.305 (J = 1.7 Hz) is the CHD2 line of methanol-d (expected 3.31–3.34), which lands correctly only on the corrected axis.

Spectrum (plot): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-201228/spectrum.png`
Processed document: `…/1H-mnova-201228/processed.mnova` (note: it carries Mnova's HDO reference, not the +0.090 correction).

Integrals are scaled to the 0.708 singlet = 3H; the compound lines then sum to 40 H.

## Peak table (compound)

| δ (ppm) | range (ppm) | mult | J (Hz) | integral |
|---|---|---|---|---|
| 3.96 | 3.99–3.92 | m (narrow, br) | – | 1 H |
| 3.88 | 3.90–3.84 | s (AB unresolved) | – | 2 H |
| 3.52 | 3.58–3.46 | tt | 11.1, 4.6 | 1 H |
| 2.32 | 2.37–2.25 | ddd | 13.9, 10.2, 5.0 | 1 H |
| 2.17 | 2.23–2.11 | ddd | 13.9, 9.6, 6.5 | 1 H |
| 1.84 | 1.96–1.72 | m | – | 7 H |
| 1.37 | 1.68–1.06 | m | – | 17 H |
| 0.99 | 1.06–0.88 | m (contains a 3H s and a 3H d, J ≈ 6.5) | – | 7 H |
| 0.71 | 0.73–0.66 | s | – | 3 H |

Not from the compound, kept out of the table: 4.88 (residual HDO, presaturated and distorted), 3.305 (quintet, J = 1.7, CHD2 of methanol-d), 0.000 (TMS/DSS internal standard).

Verified vs inferred: the shifts, J values and relative integrals are measured. The 13.9 Hz geminal coupling is reciprocal between the 2.32/2.17 pair, so those two are one diastereotopic CH2 next to a carbonyl and a CH2. Inferred, not verified (no structure was given): the pattern — two oxygenated ring CH (3.96 narrow, 3.52 tt with J 11.1/11.1/4.6/4.6 = axial H on a chair), a 2H singlet at 3.88, three methyls (0.71 s, and s + d under 0.99), and a 25 H aliphatic envelope — is that of a glycine-conjugated dihydroxy bile salt (deoxycholate-type, 3α,12α-diol). The 3H/2H counts fit the 3,12-diol better than a 3,7,12-triol, which would need a third CH–O near 3.85.

```json
{"peaks": [{"shift": 3.96, "range": [3.92, 3.99], "mult": "m", "J": [], "integral": 1.0}, {"shift": 3.88, "range": [3.84, 3.90], "mult": "s", "J": [], "integral": 2.0}, {"shift": 3.52, "range": [3.46, 3.58], "mult": "tt", "J": [11.1, 4.6], "integral": 1.0}, {"shift": 2.32, "range": [2.25, 2.37], "mult": "ddd", "J": [13.9, 10.2, 5.0], "integral": 1.0}, {"shift": 2.17, "range": [2.11, 2.23], "mult": "ddd", "J": [13.9, 9.6, 6.5], "integral": 1.0}, {"shift": 1.84, "range": [1.72, 1.96], "mult": "m", "J": [], "integral": 7.0}, {"shift": 1.37, "range": [1.06, 1.68], "mult": "m", "J": [], "integral": 17.0}, {"shift": 0.99, "range": [0.88, 1.06], "mult": "m", "J": [], "integral": 7.0}, {"shift": 0.71, "range": [0.66, 0.73], "mult": "s", "J": [], "integral": 3.0}]}
```