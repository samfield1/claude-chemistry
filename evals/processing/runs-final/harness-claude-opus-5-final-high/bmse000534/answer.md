## What I did

One pass of MestReNova (Advised Processing → auto phase, ph0 −1.4/ph1 0.2 → full-auto Whittaker baseline → GSD peak pick + multiplet analysis), then one corrective call on the referencing.

**The referencing needed fixing, and this is the main thing to know.** The pulse program is `zgpr` (water presaturation), so there is no HDO line to reference on — it is bleached. Mnova's "reference by solvent" locked onto a real compound peak and put it at 4.790, shifting the whole axis by −0.486 ppm (that is why the first pass showed peaks at negative ppm). Two independent anchors fix the axis:

- O1/BF1 = 2349.748/499.84 = **4.701 ppm** — the transmitter was parked on the water line, so the native (SR = 0) axis is already correct to ~0.03 ppm.
- On that native axis the huge sharp singlet falls at 0.035 ppm, with symmetric ¹³C satellites at ±59.8 Hz (¹J_CH = 120 Hz, i.e. Si(CH₃)₃). That is the internal silyl standard (TSP‑d₄/DSS‑d₆ type, no CH₂ lines visible), so I re-referenced it to 0.000.

Mnova's secondary "the solvent is CDCl₃" check is a false positive: the 7.27 line is weak (S/N ≈ 70), far too weak for 1.1% ¹³C satellites to be seen, and there is no symmetric pair at ±104 Hz in the line list. Header `SOLVENT = D2O`, ²H lock, and the presaturation notch at 4.67 ppm all say **D₂O**.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-195116/spectrum.png`
Mnova document: `…/1H-mnova-195116/processed.mnova` (note: the saved document carries Mnova's solvent reference; add +0.451 ppm, or re-reference the silyl line to 0, to match the table below).

## Peak table

500 MHz, D₂O, presaturation; integrals relative, normalised to the 9.44 singlet = 1.00. Line positions and J come from the GSD line list in Hz; integrals from region integration, and they agree with Mnova's independent values to within 5% (Mnova's scale = 0.76 × mine).

| δ (ppm) | range (ppm) | mult | J (Hz) | integral |
|---|---|---|---|---|
| 9.44 | 9.49–9.40 | s | – | 1.00 |
| 7.27 | 7.30–7.24 | s | – | 0.11 |
| 6.72 | 6.77–6.66 | br s (unresolved; Mnova fits tt 3.2, 1.5) | – | 1.18 |
| 2.87 | 2.91–2.82 | t | 5.4 | 0.97 |
| 2.52 | 2.66–2.40 | m (sub-groups spaced ~2.8) | – | 5.23 |
| 2.19 | 2.24–2.12 | s | – | 1.36 |
| 1.34 | 1.40–1.28 | s | – | 5.56 |
| 1.06 | 1.10–1.02 | d | 9.2 | 1.43 |
| 0.90 | 1.00–0.83 | m | – | 0.52 |
| 0.75 | 0.83–0.68 | s | – | 5.14 |
| 0.00 | 0.08–−0.09 | s (silyl standard, ¹³C satellites ¹J = 120 Hz) | – | 7.06 |

Touch-ups I made to the automated output: Mnova's "td, J = 1.5, 5.7" at 2.87 is a clean 1:2:1 triplet, J = 5.4 Hz (lines at 1428.8/1434.3/1439.6 Hz); its "s" at 6.72 is a single unresolved line, better written br s; the 0.83–1.00 cluster was not in its list and is tabulated here.

Weak lines left out of the table (each ≤0.6 rel., no clean multiplet structure): 1.10–1.28 (0.57), 1.40–1.65 (0.22), 2.26–2.40 (0.18), 6.97 (0.08), 8.05 (0.02). Nothing between 2.9 and 6.7 ppm — the presaturation notch sits at 4.67 ppm.

Two caveats, stated rather than hedged: (1) the integrals do not reduce to a clean integer set (1.0 : 1.2 : 1.0 : 5.2 : 1.4 : 5.6 : 1.4 : 5.1), so this is most likely a mixture — the sharp singlets at 0.75 and 1.34 behave like a different component from the 9.44/6.72/2.87 set; (2) I did not attempt a structure assignment, and no structure was supplied, so integrals stay relative rather than scaled to an H count. Give me the SMILES and I will rescale and check the counts.

```json
{"peaks": [
  {"shift": 9.44, "range": [9.40, 9.49], "mult": "s", "J": [], "integral": 1.00},
  {"shift": 7.27, "range": [7.24, 7.30], "mult": "s", "J": [], "integral": 0.11},
  {"shift": 6.72, "range": [6.66, 6.77], "mult": "br s", "J": [], "integral": 1.18},
  {"shift": 2.87, "range": [2.82, 2.91], "mult": "t", "J": [5.4], "integral": 0.97},
  {"shift": 2.52, "range": [2.40, 2.66], "mult": "m", "J": [], "integral": 5.23},
  {"shift": 2.19, "range": [2.12, 2.24], "mult": "s", "J": [], "integral": 1.36},
  {"shift": 1.34, "range": [1.28, 1.40], "mult": "s", "J": [], "integral": 5.56},
  {"shift": 1.06, "range": [1.02, 1.10], "mult": "d", "J": [9.2], "integral": 1.43},
  {"shift": 0.90, "range": [0.83, 1.00], "mult": "m", "J": [], "integral": 0.52},
  {"shift": 0.75, "range": [0.68, 0.83], "mult": "s", "J": [], "integral": 5.14},
  {"shift": 0.00, "range": [-0.09, 0.08], "mult": "s", "J": [], "integral": 7.06}
]}
```