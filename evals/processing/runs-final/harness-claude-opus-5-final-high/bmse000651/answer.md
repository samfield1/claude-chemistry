## Processing

One pass in MestReNova: Advised Processing (FT + window), automatic phase (ph0 −5.3°, ph1 +2.7°), full‑auto Whittaker baseline, then referencing.

**Referencing check:** the header says D2O, and the fine structure agrees — a very sharp 9H singlet (S/N ≈ 2000) with its three CH2 multiplets at 2.91, 1.75 and 0.63 ppm. That is DSS, not TMS. Since HDO drifts with temperature, the axis is set from the DSS Si(CH3)3 line = 0.000 ppm (a +0.136 ppm shift relative to Mnova's HDO reference). The DSS CH2 at 2.91 was removed from the compound list; the 1.75 and 0.63 CH2 multiplets sit under compound signals in the 1.62–1.81 and 0.66–0.73 regions, so those two integrals are inflated (see note).

**Spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-201332/spectrum.png`
(processed document: `.../processed.mnova`)

## Peak table

No structure was supplied, so integrals are relative. I normalised them so the two clean methyl singlets (0.89, 0.68) = 3H each; on that scale the three oxygenated one‑proton signals come out at 1.1 H each and the 3.72 singlet at 2.2 H, which is self‑consistent.

I have merged Mnova's over‑segmented slices of the aliphatic envelope and relabelled them: in a crowded steroid‑type envelope the "t/q/dd" labels GSD assigns to envelope slices are not real multiplets, so they are reported as m. The only genuinely resolvable multiplets are the 3.45 tt and the 0.99 d.

| Shift (ppm) | Range (ppm) | Mult | J (Hz) | Integral (H) |
|---|---|---|---|---|
| 7.92 | 7.94–7.91 | br s | – | 0.1 (trace; exchangeable NH or impurity) |
| 4.02 | 4.09–3.96 | m (br s) | – | 1.1 |
| 3.87 | 3.89–3.84 | m (br s) | – | 1.1 |
| 3.72 | 3.80–3.67 | s | – | 2.2 |
| 3.45 | 3.52–3.41 | tt | 10.6, 4.4 | 1.1 |
| 2.38 | 2.47–2.30 | m | – | 1.2 |
| 2.21 | 2.30–2.14 | m | – | 2.2 |
| 2.09 | 2.14–2.03 | m | – | 1.3 |
| 1.90 | 2.03–1.81 | m | – | 3.8 |
| 1.71 | 1.81–1.62 | m | – | 7.1 (incl. ~2H DSS CH2 at 1.75) |
| 1.58 | 1.62–1.54 | m | – | 1.8 |
| 1.50 | 1.54–1.46 | m | – | 2.4 |
| 1.41 | 1.46–1.33 | m | – | 3.8 |
| 1.25 | 1.30–1.19 | m | – | 0.8 |
| 1.07 | 1.14–1.03 | m | – | 1.2 |
| 0.99 | 1.03–0.93 | d | 5.6 | 4.2 (CH3 d, 3H + ~1H ring overlap) |
| 0.89 | 0.93–0.86 | s | – | 3.0 |
| 0.68 | 0.73–0.66 | s | – | 3.0 |

Removed as non‑compound: 2.91 (DSS CH2), 0.00 (DSS Si(CH3)3), 4.79 (HDO, suppressed/truncated).

## What the pattern implies (inference, not verified)

Two quaternary methyl singlets (0.89, 0.68), one secondary methyl doublet (0.99), three oxygenated one‑proton signals (4.02 br, 3.87 br, 3.45 tt with J = 10.6/4.4 — an axial CH–O on a six‑membered ring), and a 2H singlet at 3.72 in D2O. That is the fingerprint of a glycine‑conjugated trihydroxy bile salt (glycocholate), with the 3.72 s being the glycine CH2 and the 7.92 trace the residual amide NH. I did not confirm this against a reference spectrum or a supplied structure — treat it as a hypothesis, and give me the SMILES if you want the integrals scaled to the true H count and the signals assigned.

```json
{"peaks": [
  {"shift": 7.92, "range": [7.91, 7.94], "mult": "br s", "J": [], "integral": 0.1},
  {"shift": 4.02, "range": [3.96, 4.09], "mult": "m", "J": [], "integral": 1.1},
  {"shift": 3.87, "range": [3.84, 3.89], "mult": "m", "J": [], "integral": 1.1},
  {"shift": 3.72, "range": [3.67, 3.80], "mult": "s", "J": [], "integral": 2.2},
  {"shift": 3.45, "range": [3.41, 3.52], "mult": "tt", "J": [10.6, 4.4], "integral": 1.1},
  {"shift": 2.38, "range": [2.30, 2.47], "mult": "m", "J": [], "integral": 1.2},
  {"shift": 2.21, "range": [2.14, 2.30], "mult": "m", "J": [], "integral": 2.2},
  {"shift": 2.09, "range": [2.03, 2.14], "mult": "m", "J": [], "integral": 1.3},
  {"shift": 1.90, "range": [1.81, 2.03], "mult": "m", "J": [], "integral": 3.8},
  {"shift": 1.71, "range": [1.62, 1.81], "mult": "m", "J": [], "integral": 7.1},
  {"shift": 1.58, "range": [1.54, 1.62], "mult": "m", "J": [], "integral": 1.8},
  {"shift": 1.50, "range": [1.46, 1.54], "mult": "m", "J": [], "integral": 2.4},
  {"shift": 1.41, "range": [1.33, 1.46], "mult": "m", "J": [], "integral": 3.8},
  {"shift": 1.25, "range": [1.19, 1.30], "mult": "m", "J": [], "integral": 0.8},
  {"shift": 1.07, "range": [1.03, 1.14], "mult": "m", "J": [], "integral": 1.2},
  {"shift": 0.99, "range": [0.93, 1.03], "mult": "d", "J": [5.6], "integral": 4.2},
  {"shift": 0.89, "range": [0.86, 0.93], "mult": "s", "J": [], "integral": 3.0},
  {"shift": 0.68, "range": [0.66, 0.73], "mult": "s", "J": [], "integral": 3.0}
]}
```