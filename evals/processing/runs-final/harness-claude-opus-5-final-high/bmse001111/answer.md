## Processing

One pass in MestReNova (Advised Processing → FT, autophase ph0 1.3 / ph1 1.9 → full-auto Whittaker baseline → solvent reference), then GSD peak picking and automatic multiplet analysis.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-210355/spectrum.png`
Processed document: `…/1H-mnova-210355/processed.mnova`

Acquisition (from `acqus`): 499.84 MHz, CDCl₃, `zgcppr`, NS = 8, TD = 32768, SW = 16.03 ppm.

Reference checks, both agreeing, so I made no corrective call:
- Residual CHCl₃ at 7.260 ppm confirmed by its ¹³C satellites (±104.5 Hz, J = 209 Hz) — header solvent is right.
- TMS present at −0.002 ppm (S/N 11842), i.e. consistent with the solvent reference to within 2 ppb.

## Peak table

No structure was supplied, so integrals cannot be scaled to an H count. I normalised the one isolated, well-defined signal (the olefinic multiplet at 5.33) to 1.00 H; everything else is relative to it.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (rel., 5.33 = 1 H) |
|---|---|---|---|---|
| 5.33 | 5.36–5.29 | dt | 4.7, 2.2 | 1.00 |
| 4.68 | 4.69–4.66 | m (br) | – | 0.24 |
| 2.29 | 2.40–2.18 | m | – | 2.4 |
| 1.99 | 2.14–1.82 | m | – | 5.9 |
| 1.67 | 1.82–1.50 | m | – | 7.1 |
| 1.31 | 1.50–1.10 | m | – | 6.5 |
| 0.95 | 1.10–0.81 | m | – | 9.1 |
| 0.80 | 0.81–0.76 | m | – | 0.3 |

Not compound signals, excluded from the table: 7.26 (CDCl₃) and −0.002 (TMS, internal standard).

What I changed from the automated output: removed TMS from the compound list; merged the 0.798 sliver into a single 0.81–0.76 entry (it is the foot of the methyl envelope, not a separate multiplet); wrote the 5.33 J values largest-first.

Things to be aware of, verified against the data rather than assumed:
- The 1.1–2.2 ppm region is a continuous envelope. The boundaries at 2.18/2.14, 1.82, 1.50 and 1.10 are cut points, not resolved baseline returns, so those four integrals trade intensity with each other by ±0.3 H and the "m" labels carry no multiplicity information.
- Summed, the compound signals come to ≈ 32.5 H on this scale. The pattern — one trisubstituted olefinic H with only small (allylic/vicinal-equatorial) couplings, ~9 H of methyls at 0.85–1.00, a large 1.1–1.8 methylene envelope, 2 H allylic at 2.29 — is that of a polycyclic terpenoid/steroid. I am not naming the compound: the Bruker folder has no title file and I have no independent evidence, and the integral sum does not match cholesterol (46 H).
- The 4.68 signal (0.24 H) is weak and Mnova's multiplet analysis skipped it. It is either a minor component or a genuine low-intensity signal; a second acquisition with more scans, or a ¹³C/HSQC, would settle it.

```json
{"peaks": [
  {"shift": 5.33, "range": [5.36, 5.29], "mult": "dt", "J": [4.7, 2.2], "integral": 1.0},
  {"shift": 4.68, "range": [4.69, 4.66], "mult": "m", "J": [], "integral": 0.24},
  {"shift": 2.29, "range": [2.40, 2.18], "mult": "m", "J": [], "integral": 2.4},
  {"shift": 1.99, "range": [2.14, 1.82], "mult": "m", "J": [], "integral": 5.9},
  {"shift": 1.67, "range": [1.82, 1.50], "mult": "m", "J": [], "integral": 7.1},
  {"shift": 1.31, "range": [1.50, 1.10], "mult": "m", "J": [], "integral": 6.5},
  {"shift": 0.95, "range": [1.10, 0.81], "mult": "m", "J": [], "integral": 9.1},
  {"shift": 0.80, "range": [0.81, 0.76], "mult": "m", "J": [], "integral": 0.3}
]}
```