## Processing

One pass in MestReNova: Advised Processing (FT with the acquisition's group delay/window), automatic phase (ph0 −0.7, ph1 +0.2), full‑auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis.

Spectrum (400 MHz, D2O): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-183155/spectrum.png`
Processed document: `…/1H-mnova-183155/processed.mnova`

**Referencing decision.** The header says D2O and the spectrum backs that up: a 21 H‑equivalent HDO line at 4.82 and a sharp 3‑H‑type singlet at 0.000 (DSS/TSP, S/N 48). Because HDO drifts with temperature, the axis is referenced to the internal standard at 0.000 (a +0.031 ppm shift relative to the solvent reference). The automatic check also flagged a singlet at 7.251 with ~209 Hz satellites, i.e. trace CHCl3 sitting under the 7.26 multiplet — I kept D2O as the solvent (HDO + DSS outweigh it) and treat 7.251 as an impurity overlapping a genuine coupled signal, since the 7.26 line is a dd whose 8.6 Hz coupling is reciprocated at 6.91.

## Peak table

Integrals scaled so the 1.07 triplet is 3H; the set then comes out as 1:1:1:1:2:2:3 (11 H total), which is self‑consistent to ±3%.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 7.26 | 7.30–7.23 | dd | 8.6, 0.9 | 1.0 |
| 6.91 | 6.94–6.88 | dd | 8.6, 0.9 | 1.0 |
| 6.08 | 6.10–6.05 | d | 1.3 | 1.0 |
| 5.70 | 5.72–5.67 | d | 1.3 | 1.0 |
| 4.62 | 4.64–4.60 | s | – | 2.0 |
| 2.37 | 2.42–2.32 | q | 7.5 | 2.0 |
| 1.07 | 1.11–1.02 | t | 7.4 | 3.0 |

Not from the compound: δ 4.82 (HDO, huge), 0.00 (DSS/TSP reference), ~7.25 (trace CHCl3 singlet under the 7.26 dd).

Touch‑ups I made to Mnova's automatic output: the 1.066 "td (1.0, 7.4)" is a clean triplet (the 1.0 Hz is a GSD fitting artefact, possibly weak allylic coupling); the 7.26/6.91 couplings were returned as 8.5 and 8.8 and are one and the same coupling, averaged to 8.6; the 4.82 line was removed from the compound list as HDO. The 4.62 singlet sits on the flank of the water resonance, so its integral is the least trustworthy number in the table (±20%).

Interpretation, offered as inference rather than fact: the 6.08/5.70 pair with ~1.3 Hz coupling plus a 2.37 q / 1.07 t ethyl is a CH2=C(–CH2CH3)– unit; the 7.26/6.91 dd pair (J = 8.6) is an ortho‑coupled aromatic or ring‑olefinic pair. Whether all seven signals belong to one species or to two in near‑equimolar amounts cannot be settled from a 1H spectrum alone — a 13C/HSQC or COSY would decide it. I did not attempt to name the compound from the BMRB accession.

```json
{"peaks": [{"shift": 7.26, "range": [7.23, 7.30], "mult": "dd", "J": [8.6, 0.9], "integral": 1.0}, {"shift": 6.91, "range": [6.88, 6.94], "mult": "dd", "J": [8.6, 0.9], "integral": 1.0}, {"shift": 6.08, "range": [6.05, 6.10], "mult": "d", "J": [1.3], "integral": 1.0}, {"shift": 5.70, "range": [5.67, 5.72], "mult": "d", "J": [1.3], "integral": 1.0}, {"shift": 4.62, "range": [4.60, 4.64], "mult": "s", "J": [], "integral": 2.0}, {"shift": 2.37, "range": [2.32, 2.42], "mult": "q", "J": [7.5], "integral": 2.0}, {"shift": 1.07, "range": [1.02, 1.11], "mult": "t", "J": [7.4], "integral": 3.0}]}
```