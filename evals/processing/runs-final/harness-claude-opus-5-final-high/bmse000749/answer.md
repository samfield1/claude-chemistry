## Processing

One pass in MestReNova: Advised Processing (window + FT + zero-fill), automatic phase (ph0 −1.1, ph1 +0.9), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis. 500 MHz, CDCl₃.

**Referencing — one judgement call.** Two internal references disagree by 0.016 ppm (8 Hz):

- residual CHCl₃ (confirmed by its ¹³C satellites, J = 209 Hz)
- a very sharp singlet at −0.016 ppm, S/N 25 000 → added TMS

I re-referenced onto **TMS = 0.000**, which puts the CHCl₃ residual at 7.276. TMS is the primary, concentration-independent reference and is clearly deliberately added here (BMRB-style standard sample); the CHCl₃ residual drifts ±0.01–0.02 with concentration and temperature. If you prefer the CHCl₃ = 7.26 convention, subtract 0.016 ppm from every shift below.

Spectrum (plot): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-202043/spectrum.png`
Processed document: `…/1H-mnova-202043/processed.mnova` (note: the saved document carries Mnova's solvent reference, not the TMS re-reference).

## Peak table

Integrals normalised to the 3H singlet at 0.65 (no structure given, so this is the only sensible anchor). Total compound integral then comes to ≈31–32 H.

| δ (ppm) | Range (ppm) | Mult. | J (Hz) | Integral | ≈H |
|---|---|---|---|---|---|
| 5.35 | 5.41–5.32 | m (app. dt) | 5.3, 2.0 | 0.94 | 1 |
| 4.20 | 4.25–4.14 | AB pair (2 × d) | 14.0 | 1.96 | 2 |
| 3.53 | 3.58–3.48 | tt | 11.2, 4.5 | 0.88 | 1 |
| 2.46 | 2.53–2.40 | m (app. t, ~9) | — | 1.05 | 1 |
| 2.31 | 2.37–2.27 | ddd | 13.1, 5.1, 2.1 | 1.08 | 1 |
| 2.22 | 2.27–2.14 | m | — | 2.02 | 2 |
| 2.01 | 2.10–1.96 | m (app. dtd, 16.9) | — | 1.14 | 1 |
| 1.82 | 1.96–1.67 | m | — | 6.20 | 6 |
| 1.55 | 1.67–1.41 | m | — | 5.45 | 5 |
| 1.32 | 1.41–1.23 | m | — | 2.19 | 2 |
| 1.07 | 1.23–0.91 | m | — | 6.24 | 6 |
| 0.65 | 0.72–0.63 | s | — | 3.00 | 3 |

Plus 0.00 (s, TMS, internal standard) and 7.276 (CHCl₃) — not compound peaks.

### What I changed from the automated output

- **4.25–4.14**: Mnova split this into "d, J = 14.0" (1.58) plus two orphan lines at 4.248 and 4.144. Those outer lines sit 52 Hz from each other around the 14 Hz doublet; the region integrates to 2H as a whole. I report it as a single 2H AB system, δ ≈ 4.23/4.16, J_gem = 14.0 Hz — a diastereotopic CH₂ next to O or N. The intensity ratio of inner:outer lines Mnova found (≈5:1) is steeper than a clean AB with Δν/J ≈ 2.7 would give, so **this is the one region worth inspecting by hand**; a second overlapping signal cannot be excluded.
- **2.22 (dddd 6.8, 9.9, 11.7, 14.7)** and **2.46 (t 9.0)**: four-J fits from GSD in a crowded 2H envelope are not reportable; relabelled m.
- **1.67–1.41 (5.4H)**: almost certainly contains the HDO line (1.56 in CDCl₃); treat that integral as an upper bound.
- Integrals rounded and anchored to the methyl singlet rather than Mnova's arbitrary normalisation.

### Read of the structure (inferred, not verified)

δ 3.53 (tt, J = 11.2, 4.5) is a textbook axial CH–OH on a chair cyclohexane; 5.35 is a trisubstituted ring olefin CH; 0.65 (s, 3H) is a shielded angular methyl, with ~6H more methyl intensity at 0.91–1.23; the rest is a 20+ H aliphatic envelope. That is a polycyclic terpenoid/steroidal alcohol. It is **not** cholesterol — cholesterol puts 9H of methyl doublets at 0.84–0.94, and this spectrum has nothing integrated between 0.72 and 0.91. The 2H AB at 4.2 is also not accounted for by a simple sterol, so either an extra CH₂–O group or a second component is present. Give me the expected SMILES and I will scale the integrals to the H count and check it signal by signal.

```json
{"peaks": [{"shift": 5.35, "range": [5.32, 5.41], "mult": "m", "J": [5.3, 2.0], "integral": 1.0}, {"shift": 4.2, "range": [4.14, 4.25], "mult": "ABq", "J": [14.0], "integral": 2.0}, {"shift": 3.53, "range": [3.48, 3.58], "mult": "tt", "J": [11.2, 4.5], "integral": 1.0}, {"shift": 2.46, "range": [2.4, 2.53], "mult": "m", "J": [], "integral": 1.0}, {"shift": 2.31, "range": [2.27, 2.37], "mult": "ddd", "J": [13.1, 5.1, 2.1], "integral": 1.0}, {"shift": 2.22, "range": [2.14, 2.27], "mult": "m", "J": [], "integral": 2.0}, {"shift": 2.01, "range": [1.96, 2.1], "mult": "m", "J": [], "integral": 1.0}, {"shift": 1.82, "range": [1.67, 1.96], "mult": "m", "J": [], "integral": 6.2}, {"shift": 1.55, "range": [1.41, 1.67], "mult": "m", "J": [], "integral": 5.5}, {"shift": 1.32, "range": [1.23, 1.41], "mult": "m", "J": [], "integral": 2.2}, {"shift": 1.07, "range": [0.91, 1.23], "mult": "m", "J": [], "integral": 6.2}, {"shift": 0.65, "range": [0.63, 0.72], "mult": "s", "J": [], "integral": 3.0}]}
```