**Processing (MestReNova).** Advised Processing → auto phase (ph0 −0.9, ph1 +0.2) → full-auto Whittaker baseline → referenced on solvent. 600 MHz, CDCl₃.

Reference check: the 7.26 line is confirmed as residual CHCl₃ by its ¹³C satellites (±104.5 Hz, J = 209 Hz), so the axis is right. There is also a strong sharp singlet at 0.011 ppm — it is TMS or silicone grease, but since the satellite-confirmed solvent line says the reference is already correct, I left the axis alone rather than shifting it by 11 ppb to force TMS to 0.00.

Spectrum plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-212829/spectrum.png`
Processed document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-212829/processed.mnova`

**Peak table** (integrals normalised so that one aromatic H = 1.00; no structure was supplied, so I did not scale to a formula)

| δ (ppm) | range (ppm) | mult | J (Hz) | integral |
|---|---|---|---|---|
| 8.17 | 8.19–8.14 | d | 1.9 | 1.0 |
| 7.63 | 7.65–7.61 | d | 3.7 | 1.0 |
| 7.39 | 7.43–7.37 | dd | 10.5, 1.9 | 1.0 |
| 7.22 | 7.25–7.21 | d | 3.7 | 1.0 |
| 6.99 | 7.02–6.96 | d | 10.5 | 1.0 |
| 2.85 | 2.89–2.81 | m | – | 6.0 |
| 2.66 | 2.68–2.64 | s | – | 3.5 |
| 1.35 | 1.45–1.28 | t | 7.6 | 4.6 |

Not compound: 7.26 (CDCl₃), 1.52 (H₂O, ~0.2 H), 0.01 (TMS/grease).

What I changed from the automated output:
- Removed the 7.26 "multiplet" — it is the solvent line with its satellites, which is why Mnova skipped the fit.
- Merged the orphan 1.442 shoulder (0.18) into the 1.35 triplet region (1.28–1.45); it is the upfield wing of that multiplet, not a separate signal.
- Assigned the 1.524 line (0.20) to water rather than the compound.

Two things worth your eye on the raw data:
- The 10.5 Hz coupling shared by 7.39 and 6.99 is reciprocal and well fitted, but it is large for a benzenoid *ortho* coupling (8–8.5 typical). Either this is not a simple benzene ring (cis-alkene, pyridinone, or an H–F coupling) or those two lines are slightly distorted by overlap. Worth checking against the structure.
- 2.66 (3.5 H) and 1.35 (4.6 H) are not integral. The 2.85 multiplet (6 H) and the 1.35 triplet suggest overlapping CH₂/CH₃ sets; an aliphatic impurity near 1.26 would inflate the triplet. If the compound is known, re-run with the SMILES and the integrals will be scaled to the H count.

```json
{"peaks": [{"shift": 8.17, "range": [8.14, 8.19], "mult": "d", "J": [1.9], "integral": 1.0}, {"shift": 7.63, "range": [7.61, 7.65], "mult": "d", "J": [3.7], "integral": 1.0}, {"shift": 7.39, "range": [7.37, 7.43], "mult": "dd", "J": [10.5, 1.9], "integral": 1.0}, {"shift": 7.22, "range": [7.21, 7.25], "mult": "d", "J": [3.7], "integral": 1.0}, {"shift": 6.99, "range": [6.96, 7.02], "mult": "d", "J": [10.5], "integral": 1.0}, {"shift": 2.85, "range": [2.81, 2.89], "mult": "m", "J": [], "integral": 6.0}, {"shift": 2.66, "range": [2.64, 2.68], "mult": "s", "J": [], "integral": 3.5}, {"shift": 1.35, "range": [1.28, 1.45], "mult": "t", "J": [7.6], "integral": 4.6}]}
```