## Processing

One pass in MestReNova (Advised Processing → auto phase → full-auto Whittaker baseline → peak reference), on `./bmse000755/1H`.

- Acquisition (from `acqus`): `zg`, 499.84 MHz, CDCl₃, 298.1 K, NS = 16, SW 12.99 ppm.
- Phase: ph0 −1.4, ph1 0.9 (automatic). Baseline: Whittaker, automatic.
- **Referencing — one judgement call.** The sample contains TMS (sharp singlet, S/N 5.8 × 10⁴) *and* residual CHCl₃, and they disagree by 0.035 ppm: with TMS set to 0.000, the CHCl₃ line (confirmed by its ¹³C satellites, ±104.5 Hz) sits at 7.225 rather than 7.26. I kept **TMS = 0.000**, since it is the primary internal standard here and the residual CHCl₃ shift drifts a few hundredths with concentration. If you prefer the solvent convention, add +0.035 ppm to every shift below.
- The small line at 0.127 ppm (0.02 rel.) is the ¹³C satellite of TMS (J ≈ 118 Hz, ±0.118 ppm), not a compound peak. Excluded.

Spectrum (plot): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-184806/spectrum.png`
Processed document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-184806/processed.mnova` (note: it carries Mnova's solvent reference, i.e. 0.035 ppm off the table below).

## Peak table

No structure was given, so integrals are relative. They quantize cleanly on a unit of 0.88 (Mnova units), which I used to scale; the whole-number set below is self-consistent to ±0.07 H and sums to ≈29 H.

| δ (ppm) | range (ppm) | mult. | J (Hz) | integral (H) |
|---|---|---|---|---|
| 7.36 | 7.42–7.30 | m | – | 4 |
| 7.24 | 7.29–7.19 | m | – | 1 (see note) |
| 3.72 | 3.79–3.66 | m | – | 2 |
| 3.20 | 3.27–3.16 | m | – | 1 |
| 3.11 | 3.16–3.04 | m | – | 1 |
| 2.79 | 2.85–2.73 | ddd | 11.2, 7.8, 7.8 | 1 |
| 2.63 | 2.72–2.54 | m | – | 3 |
| 2.47 | 2.52–2.43 | ddd | 13.3, 10.3, 5.1 | 1 |
| 2.16 | 2.23–2.08 | m | – | 2 |
| 2.00 | 2.06–1.93 | m | – | 3 |
| 1.78 | 1.82–1.72 | dq (≈ qd) | 12.4, 3.0 | 1 |
| 1.63 | 1.70–1.54 | m | – | 3 |
| 1.34 | 1.39–1.30 | m | – | 1 |
| 1.08 | 1.27–0.90 | m | – | 5 |
| 0.00 | 0.02 to −0.01 | s | – | TMS (not counted) |

Changes I made to Mnova's automatic output, and why:

- Merged Mnova's 7.29–7.28 fragment (0.1 H) into the 7.29–7.19 region. **That region contains the residual CHCl₃ singlet at 7.23**, so the 1 H there is an upper bound on compound protons; the reliable aromatic count is the 4 H at 7.42–7.30.
- Relabelled Mnova's `dq 7.8, 11.2` at 2.79 as **ddd** (a quartet branch with J = 11.2 Hz is not physical here; 11.2 is geminal/anti-vicinal, 7.8 appears twice).
- Dropped the J lists Mnova fitted to multi-proton envelopes: 2.16 (`dddd 4.2, 8.8, 11.1, 15.9`, 2 H) and 1.63 (`ddt 6.0, 12.1, 15.1`, 3 H). The 15–16 Hz components are fitting artefacts across two overlapping protons, not real couplings. These are honest `m`.
- Mnova called 3.11 a singlet; at 1 H in a crowded aliphatic region with a partner at 3.20 this is almost certainly one half of a diastereotopic/AB pair, so `m`.
- Removed the TMS ¹³C satellite at 0.127 from the compound list.

Two things worth a second look on your side: the 3.27–3.04 pair (3.20 + 3.11) is likely one 2 H AB-type system whose J you could extract from an expansion, and the exact aromatic H count needs the CHCl₃ line subtracted (or a different solvent lot) to settle 4 H vs 5 H.

```json
{"peaks": [
  {"shift": 7.36, "range": [7.42, 7.30], "mult": "m", "J": [], "integral": 4.0},
  {"shift": 7.24, "range": [7.29, 7.19], "mult": "m", "J": [], "integral": 1.0},
  {"shift": 3.72, "range": [3.79, 3.66], "mult": "m", "J": [], "integral": 2.0},
  {"shift": 3.20, "range": [3.27, 3.16], "mult": "m", "J": [], "integral": 1.0},
  {"shift": 3.11, "range": [3.16, 3.04], "mult": "m", "J": [], "integral": 1.0},
  {"shift": 2.79, "range": [2.85, 2.73], "mult": "ddd", "J": [11.2, 7.8, 7.8], "integral": 1.0},
  {"shift": 2.63, "range": [2.72, 2.54], "mult": "m", "J": [], "integral": 3.0},
  {"shift": 2.47, "range": [2.52, 2.43], "mult": "ddd", "J": [13.3, 10.3, 5.1], "integral": 1.0},
  {"shift": 2.16, "range": [2.23, 2.08], "mult": "m", "J": [], "integral": 2.0},
  {"shift": 2.00, "range": [2.06, 1.93], "mult": "m", "J": [], "integral": 3.0},
  {"shift": 1.78, "range": [1.82, 1.72], "mult": "dq", "J": [12.4, 3.0], "integral": 1.0},
  {"shift": 1.63, "range": [1.70, 1.54], "mult": "m", "J": [], "integral": 3.0},
  {"shift": 1.34, "range": [1.39, 1.30], "mult": "m", "J": [], "integral": 1.0},
  {"shift": 1.08, "range": [1.27, 0.90], "mult": "m", "J": [], "integral": 5.0}
]}
```