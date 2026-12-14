## Processing

One pass in MestReNova (Advised Processing → autophase → Whittaker baseline → reference → GSD peak pick + multiplet analysis), plus one correction:

- **The header solvent is wrong.** `acqus` says `D2O`, but the 2.51 line is a 1:2:3:2:1 multiplet with 1.75 Hz spacing (I see the central three lines at 2.5111/2.5076/2.5041, heights 0.70:0.95:0.76) — that is the DMSO‑d6 CHD2 quintet, and the sharp line at 3.34 is HDO in DMSO. Four exchangeable singlets at 9.9–10.5 ppm also cannot survive in D2O.
- Consequence of the bad header: the first run referenced a **compound** line (5.289) to 4.790 and shifted the whole axis by −0.50 ppm. Re-run with `solvent = DMSO-d6` referenced 2.508 → 2.500, i.e. a −0.008 ppm correction from the BF1/O1 axis. That axis is independently confirmed: O1/BF1 = 2349.75/499.84 = 4.701 ppm carrier with `zgpr`, and HDO lands at 3.34.
- Final: 500 MHz, DMSO‑d6, autophase ph0 −1.5 / ph1 0.1, full-auto Whittaker baseline. Spectrum plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-201138/spectrum.png` (Mnova doc `processed.mnova` in the same folder).

## Touch-ups to the automated table

- Mnova's "10.47 (d, J = 17.7)" is **not** a doublet: two NH singlets at 10.49 and 10.45, 17.5 Hz (0.035 ppm) apart. Same mistake at "2.015 (d, J = 16.6)" — two CH3 singlets at 2.03 and 2.00.
- 3.33 (HDO) and 2.50 (DMSO‑d6) removed from the compound list; the 1.23 line (~0.1 H) is an impurity/grease.
- Integrals scaled to 34 H (sum of compound signals; see note below). Every row then falls within 0.1 H of an integer.

| δ (ppm) | range (ppm) | mult | J (Hz) | int (H) |
|---|---|---|---|---|
| 10.49 | 10.52–10.47 | s | – | 1 |
| 10.45 | 10.47–10.42 | s | – | 1 |
| 10.04 | 10.07–10.02 | s | – | 1 |
| 9.92 | 9.95–9.89 | s | – | 1 |
| 6.82 | 6.87–6.77 | dd | 17.5, 11.8 | 1 |
| 6.58 | 6.63–6.53 | dd | 17.5, 11.5 | 1 |
| 6.21 | 6.25–6.17 | dd | 17.6, 2.8 | 1 |
| 6.09 | 6.12–6.06 | s (2 coincident s) | – | 2 |
| 5.63 | 5.68–5.59 | m (2 overlapping dd) | – | 2 |
| 5.30 | 5.33–5.26 | dd | 11.6, 2.8 | 1 |
| 3.99 | 4.03–3.95 | s | – | 2 |
| 2.42 | 2.47–2.35 | m (2 overlapping t, J ≈ 6.3) | 6.3 | 4 |
| 2.16 | 2.19–2.13 | s | – | 3 |
| 2.03 | 2.06–2.02 | s | – | 3 |
| 2.00 | 2.02–1.97 | s | – | 3 |
| 1.93 | 1.97–1.87 | m (CH3 s at 1.92 + 4H m) | – | 7 |

Not compound: 3.33 (HDO), 2.50 (DMSO‑d6, quintet J = 1.75), 1.23 (impurity, 0.1 H).

## What the spectrum is (inferred, not given)

Counting the rows: 4 NH, 2 vinyl CH (dd, 17.5/11.6), 4 =CH2 H, 2 methine singlets coincident at 6.09, an isolated 2H singlet at 3.99, 8 chain H (4 at 2.42, 4 buried at 1.87–1.98), and 4 inequivalent CH3 — 30 non-exchangeable H plus 4 NH. That is bilirubin IXα in DMSO‑d6 (C33H36N4O6, 36 H, the 2 COOH broad/outside the 14 ppm window; the α-CH2 of the propionates is shielded to ~1.9 by the folded ridge-tile conformation, which is why nothing appears at 2.9). I verified the counting and the couplings; the identification itself is inference from the data, since the dataset folder holds only `fid`/`acqus` with no sample metadata, and I could not check the BMRB entry.

```json
{"peaks": [
  {"shift": 10.49, "range": [10.52, 10.47], "mult": "s", "J": [], "integral": 1.0},
  {"shift": 10.45, "range": [10.47, 10.42], "mult": "s", "J": [], "integral": 1.0},
  {"shift": 10.04, "range": [10.07, 10.02], "mult": "s", "J": [], "integral": 1.0},
  {"shift": 9.92, "range": [9.95, 9.89], "mult": "s", "J": [], "integral": 1.0},
  {"shift": 6.82, "range": [6.87, 6.77], "mult": "dd", "J": [17.5, 11.8], "integral": 1.0},
  {"shift": 6.58, "range": [6.63, 6.53], "mult": "dd", "J": [17.5, 11.5], "integral": 1.0},
  {"shift": 6.21, "range": [6.25, 6.17], "mult": "dd", "J": [17.6, 2.8], "integral": 1.0},
  {"shift": 6.09, "range": [6.12, 6.06], "mult": "s", "J": [], "integral": 2.0},
  {"shift": 5.63, "range": [5.68, 5.59], "mult": "m", "J": [], "integral": 2.0},
  {"shift": 5.30, "range": [5.33, 5.26], "mult": "dd", "J": [11.6, 2.8], "integral": 1.0},
  {"shift": 3.99, "range": [4.03, 3.95], "mult": "s", "J": [], "integral": 2.0},
  {"shift": 2.42, "range": [2.47, 2.35], "mult": "m", "J": [6.3], "integral": 4.0},
  {"shift": 2.16, "range": [2.19, 2.13], "mult": "s", "J": [], "integral": 3.0},
  {"shift": 2.03, "range": [2.06, 2.02], "mult": "s", "J": [], "integral": 3.0},
  {"shift": 2.00, "range": [2.02, 1.97], "mult": "s", "J": [], "integral": 3.0},
  {"shift": 1.93, "range": [1.97, 1.87], "mult": "m", "J": [], "integral": 7.0}
]}
```