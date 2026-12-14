## Processing

One pass in MestReNova: Advised Processing (exponential apodization + zero-fill), automatic phase (ph0 +0.8°, ph1 0), full-auto Whittaker baseline, then referencing. Acquisition read from `acqus`: 500 MHz (BF1 499.84), `zgpr` (presaturation), D2O, NS = 4, D1 = 1 s, AQ 2.34 s, TE 300 K.

**Spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-170111/spectrum.png` (Mnova doc alongside it: `processed.mnova`).

Two things about the referencing and the solvent line, which change the table:

- The axis is set by the **DSS singlet at 0.000** (confirmed by its CH2 multiplets at 2.91, 1.74, 0.63). That is the right reference here; HDO would not be.
- Mnova's check called the line at 4.59 "HDO". It is not. The presaturation offset is O1 = 2349.75 Hz = **4.70 ppm**, i.e. water was irradiated, and the residual HDO is the broad, bleached hump from 4.60–4.90 (4% of one proton). The sharp 4.586/4.578 pair is a real compound doublet, J = 4.1 Hz.

## Peak table (500 MHz, D2O, DSS = 0.00)

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (rel., 5.50 = 1.00) | H |
|---|---|---|---|---|---|
| 5.495 | 5.455–5.535 | d | 4.2 | 1.00 | 1 |
| 4.582 | 4.545–4.615 | d | 4.1 | 0.62 | 1 |
| 4.168 | 4.135–4.200 | s | – | 0.78 | 1 |
| 1.612 | 1.592–1.632 | s | – | 3.86 | 3 |
| 1.516 | 1.496–1.537 | s | – | 4.15 | 3 |

Line widths are 2.0–2.6 Hz FWHM; the two methyls and the 4.168 line are clean single Lorentzians (checked point by point — no hidden 4 Hz doubling), so "s" is real and not an unresolved doublet.

Not compound, excluded above: DSS internal standard 0.000 (s, 9H), 2.909 (t), 1.739 (m), 0.635 (m), together ~6% of the 5.50 proton; residual HDO, broad, 4.60–4.90.

Minor impurity lines (each 3–10% of a compound proton, unassigned): 1.242 + 1.233 (two singlets 4.7 Hz apart, 0.43 total), 3.506/3.492 (Δ 7.0 Hz, 0.09), 3.715/3.698/3.679/3.663 (spacings 8.5/9.4/8.0 Hz, 0.10), 4.266 (0.03), plus a broad 1.30–1.50 hump.

**Integrals are not quantitative.** D1 = 1 s with AQ 2.34 s and water presaturation on: the CH protons are partially saturated and the one nearest the presat frequency (4.582) is additionally bleached, which is why the CH3:CH ratio reads 3.9:1 instead of 3:1. For quantitation, rerun with D1 ≥ 25 s and presat off or far off-resonance.

Inferred, not verified against a reference spectrum: the pattern — two 3H singlets at 1.52/1.61, a 1H singlet at 4.17, and two 1H doublets with a shared J of 4.1–4.2 Hz at 5.50 and 4.58, 9 non-exchangeable H — is the penam skeleton, consistent with 6-aminopenicillanic acid (C8H12N2O3S, 3 exchangeable H in D2O). nmrshiftdb2 analogs support it (gem-dimethyl median 1.55 at r = 3; thiazolidine CH–S ~5.2, CH–CO2H ~4.3, both at r = 1). The minor 1.24/1.48 and 3.5–3.7 lines are what a ring-opened penicilloate would give. Treat the identification as a hypothesis, not a result.

```json
{"peaks": [{"shift": 5.495, "range": [5.455, 5.535], "mult": "d", "J": [4.2], "integral": 1.0}, {"shift": 4.582, "range": [4.545, 4.615], "mult": "d", "J": [4.1], "integral": 0.62}, {"shift": 4.168, "range": [4.135, 4.2], "mult": "s", "J": [], "integral": 0.78}, {"shift": 1.612, "range": [1.592, 1.632], "mult": "s", "J": [], "integral": 3.86}, {"shift": 1.516, "range": [1.496, 1.537], "mult": "s", "J": [], "integral": 4.15}]}
```