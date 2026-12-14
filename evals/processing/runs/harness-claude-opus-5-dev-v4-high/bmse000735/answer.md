## Processing

One pass in MestReNova on `./bmse000735/1H`: Advised Processing (apodization, zero-fill, FT), automatic phase (ph0 −1.3, ph1 +0.9), full-auto Whittaker baseline, then referencing on the CD3OD residual quintet (3.329 → 3.310 ppm). 500 MHz, methanol-d4.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-172418/spectrum.png` (processed document `processed.mnova` in the same folder).

Reference check: there is a sharp singlet at 0.005 ppm (S/N 4911), i.e. TMS. Read as TMS it says the solvent-based axis is off by only +0.005 ppm (2.5 Hz), so I left the referencing alone — no second corrective call needed.

## Integral scaling

I normalized to the two 3H methyl singlets (0.98 and 0.79) rather than to a total H count. Reason: the exchangeable OH protons are gone in CD3OD and one proton of the 4.98/4.84 AB pair sits under the HDO/CH3OH residual at 4.91 (Mnova classified that multiplet as solvent), so dividing the total integral by the molecular H count inflates every line by ~15%. On the methyl scale every line lands within 0.05 H of an integer.

## Peak table

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 5.91 | 5.94–5.88 | br s (allylic d) | 1.9 | 1 |
| 4.98 | 5.03–4.95 | dd | 18.4, 1.8 | 1 |
| 4.05 | 4.09–4.02 | m (narrow, W½ ≈ 8 Hz) | — | 1 |
| 3.39 | 3.44–3.36 | dd | 11.9, 4.2 | 1 |
| 2.15 | 2.21–2.08 | m | — | 1 |
| 1.94 | 2.05–1.85 | m | — | 4 |
| 1.76 | 1.84–1.69 | m | — | 4 |
| 1.63 | 1.69–1.57 | m | — | 3 |
| 1.51 | 1.57–1.43 | m | — | 3 |
| 1.30 | 1.41–1.20 | m | — | 4 |
| 0.98 | 1.03–0.93 | s | — | 3 |
| 0.79 | 0.84–0.74 | s | — | 3 |

Excluded from the compound list: 4.91 (HDO + CH3OH side, overlapping one compound proton), 3.33 (CD3OD CHD2 quintet), 0.005 (TMS). Mnova's `ddt` at 1.63 and `qt` at 1.51 are overlapped methylene envelopes, not real first-order multiplets — I relabelled them `m`. The 5.91 line is 30 Hz wide with only a 1.9 Hz splitting resolved, so `br s` is the honest label.

## What the spectrum says about the structure (inferred, not verified)

The 4.98 dd with J_gem = 18.4 Hz and J_allylic = 1.8 Hz, paired with a one-proton olefinic broad singlet at 5.91, is the OCH2–C=CH pattern of an α,β-unsaturated γ-lactone (butenolide). Add two quaternary methyl singlets, an axial carbinol H (3.39, dd 11.9/4.2) and an equatorial one (4.05, narrow), and an 18H saturated CH/CH2 envelope between 1.2 and 2.1: that is a cardenolide, consistent with digoxigenin (C23H34O5, 31 non-exchangeable H vs ~30 observed with one H-21 under the water peak). I drew it above.

Caveat, stated plainly: cardenolides normally show H-17 as a 1H dd near 2.8–2.9 ppm, and the most downfield aliphatic line here is 2.15. That is one unexplained discrepancy, so treat the digoxigenin assignment as a hypothesis to confirm with 13C/HSQC or the BMRB entry metadata, not as an identification. The peak table above does not depend on it.

```json
{"peaks": [{"shift": 5.91, "range": [5.94, 5.88], "mult": "br s", "J": [1.9], "integral": 1.0}, {"shift": 4.98, "range": [5.03, 4.95], "mult": "dd", "J": [18.4, 1.8], "integral": 1.0}, {"shift": 4.05, "range": [4.09, 4.02], "mult": "m", "J": [], "integral": 1.0}, {"shift": 3.39, "range": [3.44, 3.36], "mult": "dd", "J": [11.9, 4.2], "integral": 1.0}, {"shift": 2.15, "range": [2.21, 2.08], "mult": "m", "J": [], "integral": 1.0}, {"shift": 1.94, "range": [2.05, 1.85], "mult": "m", "J": [], "integral": 4.0}, {"shift": 1.76, "range": [1.84, 1.69], "mult": "m", "J": [], "integral": 4.0}, {"shift": 1.63, "range": [1.69, 1.57], "mult": "m", "J": [], "integral": 3.0}, {"shift": 1.51, "range": [1.57, 1.43], "mult": "m", "J": [], "integral": 3.0}, {"shift": 1.30, "range": [1.41, 1.20], "mult": "m", "J": [], "integral": 4.0}, {"shift": 0.98, "range": [1.03, 0.93], "mult": "s", "J": [], "integral": 3.0}, {"shift": 0.79, "range": [0.84, 0.74], "mult": "s", "J": [], "integral": 3.0}]}
```