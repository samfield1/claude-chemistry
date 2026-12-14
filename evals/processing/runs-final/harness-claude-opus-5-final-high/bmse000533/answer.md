## Processing

One pass in MestReNova (Advised Processing → auto phase ph0 −1.5/ph1 0.2 → full-auto Whittaker baseline → solvent reference → GSD peak pick + automatic multiplets), 500 MHz.

**One correction was needed: the acquisition header is wrong about the solvent.** It says D2O; the spectrum does not agree:

- A singlet at 7.260 carrying 13C satellites at ±104.5 Hz (¹J = 209 Hz) — residual CHCl₃.
- With the axis set on that line, the sharp intense singlet lands at −0.006 ppm, i.e. TMS at 0.00 (the grease reading, 0.07, would require a −0.076 offset that the satellite-confirmed solvent line contradicts).

Two independent, mutually consistent references → **CDCl₃ + TMS**, not D2O/DSS. The first (header-driven) run had referenced an unrelated line at 4.58 as HDO and was off by ~0.25 ppm; the table below is from the corrected run.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-194824/spectrum.png`
Processed document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-194824/processed.mnova`

## Peak table

No structure was supplied, so integrals are relative. I have normalised to the single downfield methine at 3.18 = 1.00 H (Mnova's raw relative values in the last column).

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (3.18 ≡ 1H) | Mnova rel. |
|---|---|---|---|---|---|
| 4.76 | 4.76–4.75 | m (trace) | – | 0.04 | 0.03 |
| 4.69 | 4.70–4.68 | m (trace) | – | 0.19 | 0.15 |
| 3.66 | 3.66–3.65 | m (trace) | – | 0.05 | 0.04 |
| 3.18 | 3.23–3.14 | m (broad, CH) | – | 1.00 | 0.78 |
| 1.99 | 2.05–1.93 | m | – | 2.47 | 1.93 |
| 1.73 | 1.86–1.62 | m | – | 8.41 | 6.56 |
| 1.55 | 1.62–1.47 | m | – | 2.15 | 1.68 |
| 1.44 | 1.47–1.41 | m (trace) | – | 0.38 | 0.30 |
| 1.24 | 1.35–1.12 | m | – | 4.47 | 3.49 |
| 1.03 | 1.12–0.91 | m | – | 6.82 | 5.32 |
| 0.87 | 0.87–0.86 | m (trace) | – | 0.08 | 0.06 |
| 0.00 | 0.01–−0.07 | s (TMS, reference) | – | 8.19 | 6.39 |

Not listed as compound: CHCl₃ 7.26 (s, with satellites).

What the data will and will not support:

- **No J values are extractable.** Every compound signal is an overlapped envelope; the automatic multiplet analysis returned "m" for all of them and found no resolvable coupling. The 3.18 line is a broad multiplet with the look of an axial methine (tt-like) but the outer lines are not clean enough to measure. If you need J here, a 500 MHz resolution-enhanced expansion of 3.23–3.14 and 1.12–0.91, or a COSY/HSQC, is the way.
- **Composition.** Fully saturated: nothing between 7.26 (solvent) and 4.8 except two trace lines at 4.69/4.76. One CH at 3.18, then ~24 H of CH/CH₂/CH₃ between 0.91 and 2.05 — about 25 relative H in the main component, consistent with a polycyclic or polymethyl saturated compound rather than a small metabolite.
- The 4.76/4.69, 3.66, 1.44 and 0.87 lines are ≤0.4 H relative. I have left them in the table because I cannot name them; 0.87 and 1.44 are in the usual place for alkane/water-grease contamination, and 4.69/4.76 would fit a trace exocyclic =CH₂.
- Give me the structure (SMILES) and I will re-scale the integrals to the true H count and reassign the envelopes.

```json
{"peaks": [{"shift": 4.76, "range": [4.76, 4.75], "mult": "m", "J": [], "integral": 0.04}, {"shift": 4.69, "range": [4.70, 4.68], "mult": "m", "J": [], "integral": 0.19}, {"shift": 3.66, "range": [3.66, 3.65], "mult": "m", "J": [], "integral": 0.05}, {"shift": 3.18, "range": [3.23, 3.14], "mult": "m", "J": [], "integral": 1.00}, {"shift": 1.99, "range": [2.05, 1.93], "mult": "m", "J": [], "integral": 2.47}, {"shift": 1.73, "range": [1.86, 1.62], "mult": "m", "J": [], "integral": 8.41}, {"shift": 1.55, "range": [1.62, 1.47], "mult": "m", "J": [], "integral": 2.15}, {"shift": 1.44, "range": [1.47, 1.41], "mult": "m", "J": [], "integral": 0.38}, {"shift": 1.24, "range": [1.35, 1.12], "mult": "m", "J": [], "integral": 4.47}, {"shift": 1.03, "range": [1.12, 0.91], "mult": "m", "J": [], "integral": 6.82}, {"shift": 0.87, "range": [0.87, 0.86], "mult": "m", "J": [], "integral": 0.08}, {"shift": 0.00, "range": [0.01, -0.07], "mult": "s", "J": [], "integral": 8.19}]}
```