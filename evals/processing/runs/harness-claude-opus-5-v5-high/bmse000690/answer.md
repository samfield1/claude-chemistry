## Processing

One pass in MestReNova: Advised Processing (FT, window, zero-fill), automatic phase (ph0 −1.2, ph1 +0.6), full-auto Whittaker baseline, then reference. The sample has TMS (sharp singlet, S/N 8751) sitting at +0.028 ppm after solvent referencing, so the axis was moved −0.028 ppm to put TMS at exactly 0.000. Peak picking by GSD, multiplets by Mnova's automatic analysis.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-184637/spectrum.png` (processed document `processed.mnova` in the same folder).

Solvent is consistent with the header (EtOD / ethanol-d6): the 1.11 line is a quintet with J = 1.8 Hz, which is the residual CH3 coupled to two deuteriums (J_HD ≈ J_HH/6.5), and 3.56 is the residual methylene. Those two are solvent, not compound.

## Peak table

Integrals are relative; I normalised the aromatic region to 7 H (see note below).

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) | assignment |
|---|---|---|---|---|---|
| 8.08 | 8.11–8.06 | d | 8.2 | 1.0 | Ar‑H (peri) |
| 7.80 | 7.87–7.72 | m | — | 2.0 | Ar‑H (2 overlapping d, J ≈ 8) |
| 7.47 | 7.57–7.37 | m | — | 4.0 | Ar‑H |
| 5.33 | 5.35–5.28 | s (br) | — | 14.3 | exchangeable: EtOD OD/HDO |
| 5.07 | 5.11–5.04 | s | — | 2.0 | Ar‑CH2‑O |
| 4.59 | 4.63–4.56 | s (br) | — | 1.2 | exchangeable (residual water / OH) |
| 3.56 | 3.59–3.53 | m | — | 1.1 | solvent, ethanol-d6 residual CH2/CHD |
| 1.11 | 1.14–1.08 | quint | 1.8 | 1.3 | solvent, ethanol-d6 residual CH3 (H–D coupling) |

What I verified: the processing, the referencing on TMS, the peak positions, the J values, and the relative areas as Mnova measured them.

What I inferred: the 7 H aromatic normalisation and the assignments. The pattern — one downfield d (J = 8.2, a peri proton), 2 H near 7.80, 4 H near 7.45, and a clean 2 H singlet at 5.07 — is a 1‑substituted naphthalene bearing an ArCH2–O group (naphthalen‑1‑ylmethanol fits the shifts and the 7:2 ratio). I did not confirm the identity of the sample independently, and the hydroxyl is not observable separately in EtOD. The 4.59 line is exchangeable-looking and does not integrate to a whole proton; treat it as water/exchange rather than a compound signal unless a 13C or a CDCl3 re-run says otherwise.

```json
{"peaks": [{"shift": 8.08, "range": [8.06, 8.11], "mult": "d", "J": [8.2], "integral": 1.0}, {"shift": 7.80, "range": [7.72, 7.87], "mult": "m", "J": [], "integral": 2.0}, {"shift": 7.47, "range": [7.37, 7.57], "mult": "m", "J": [], "integral": 4.0}, {"shift": 5.33, "range": [5.28, 5.35], "mult": "br s", "J": [], "integral": 14.3}, {"shift": 5.07, "range": [5.04, 5.11], "mult": "s", "J": [], "integral": 2.0}, {"shift": 4.59, "range": [4.56, 4.63], "mult": "br s", "J": [], "integral": 1.2}, {"shift": 3.56, "range": [3.53, 3.59], "mult": "m", "J": [], "integral": 1.1}, {"shift": 1.11, "range": [1.08, 1.14], "mult": "quint", "J": [1.8], "integral": 1.3}]}
```