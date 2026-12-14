**Spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-185155/spectrum.png` (Mnova document alongside it at `processed.mnova`).

Processing (MestReNova): Advised Processing (apodization/FT/zero-fill), automatic phase (ph0 −5.0, ph1 +2.2), full-auto Whittaker baseline, referenced on the residual CHCl₃ at 7.260 ppm. That line was confirmed as solvent by its ¹³C satellites (±104.5 Hz, ¹J = 209 Hz), so the axis is trustworthy. There is an intense sharp singlet at −0.011 ppm (TMS or grease); taking it as TMS would shift the axis by only 0.011 ppm, i.e. within the solvent-reference uncertainty, so I left the solvent reference in place. 500 MHz, CDCl₃.

**Peak table** (integrals scaled to 16 H; see the note on the structure below)

| δ (ppm) | range | mult | J (Hz) | integral |
|---|---|---|---|---|
| 2.70 | 2.75–2.66 | ddd (app dt) | 15.4, 4.4, 4.4 | 1H |
| 2.48 | 2.53–2.44 | ddd | 14.7, 3.8, 2.2 | 1H |
| 2.24 | 2.30–2.18 | m (ddd, J ≈ 13.6, 3.6, 1.8) | 13.6, 3.6, 1.8 | 1H |
| 1.97 | 2.05–1.90 | m, contains a 3H allylic CH₃ singlet at 1.96 | – | 5H |
| 1.86 | 1.90–1.81 | m | – | 1H |
| 1.77 | 1.79–1.65 | br d (allylic) | 1.4 | 3H |
| 1.32 | 1.39–1.26 | dddd | 13.0, 12.0, 10.5, 4.7 | 1H |
| 0.99 | 1.03–0.95 | d | 6.2 | 3H |

Touch-ups I made to the automated output, and what to distrust:
- Mnova split off a 0.18 H "multiplet" at 1.667; it is the low-field edge/tail of the 1.77 methyl. Merging it gives that methyl a clean 3H (2.95), and the integrals then sum to 16.0.
- The 19.0 Hz component Mnova fitted inside the 2.24 multiplet is not physical for this signal (no geminal/vicinal partner of that size appears elsewhere); it comes from fitting an overlapped edge. The 15.4/14.7 Hz pair at 2.70/2.48 is a genuine reciprocal geminal coupling (α to a carbonyl).
- 1.90–2.05 is a composite: one vinylic methyl (3H) plus two ring protons. Do not quote a single multiplicity for it.

**Structure (inferred, not verified independently):** 16 H, no olefinic or aromatic protons, two methyls on a tetrasubstituted alkene (1.77 br d with 1.4 Hz allylic coupling, 1.96 s), a secondary methyl doublet (0.99, J = 6.2), and two mutually geminal protons at 2.70/2.48 α to a carbonyl. That is the pattern of pulegone (C₁₀H₁₆O, 5-methyl-2-(propan-2-ylidene)cyclohexan-1-one), which is what I used to scale the integrals. The spectrum carries no information about the absolute configuration at C5, so (R) vs (S) is not established by these data.

```json
{"peaks": [{"shift": 2.70, "range": [2.75, 2.66], "mult": "ddd", "J": [15.4, 4.4, 4.4], "integral": 1.0}, {"shift": 2.48, "range": [2.53, 2.44], "mult": "ddd", "J": [14.7, 3.8, 2.2], "integral": 1.0}, {"shift": 2.24, "range": [2.30, 2.18], "mult": "ddd", "J": [13.6, 3.6, 1.8], "integral": 1.0}, {"shift": 1.97, "range": [2.05, 1.90], "mult": "m", "J": [], "integral": 5.0}, {"shift": 1.86, "range": [1.90, 1.81], "mult": "m", "J": [], "integral": 1.0}, {"shift": 1.77, "range": [1.79, 1.65], "mult": "d", "J": [1.4], "integral": 3.0}, {"shift": 1.32, "range": [1.39, 1.26], "mult": "dddd", "J": [13.0, 12.0, 10.5, 4.7], "integral": 1.0}, {"shift": 0.99, "range": [1.03, 0.95], "mult": "d", "J": [6.2], "integral": 3.0}]}
```