## Processing

One pass in MestReNova was enough: Advised Processing (FT with the acqus group delay, window, zero-fill), automatic phase (ph0 1.3°, ph1 1.7°), full-auto Whittaker baseline, then reference. 500 MHz, DMSO‑d6.

Reference checks both came out clean and agreeing:
- TMS present as a sharp singlet, S/N 1963; axis set on it (+0.011 ppm applied).
- Solvent confirmed independently as DMSO‑d6 from the CHD₂ quintet at 2.511 (J = 1.9 Hz) — matches the header, so no solvent override was needed.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-185426/spectrum.png` (processed document in the same folder).

## Peak table

No structure was given, so integrals are scaled to the three aromatic CH = 1H each (Mnova's relative values divided by 0.81).

| δ (ppm) | Range (ppm) | Mult | J (Hz) | Integral |
|---|---|---|---|---|
| 12.25 | 12.31–12.18 | s (br, exch.) | – | 1.0 |
| 12.11 | 12.18–12.04 | s (br, exch.) | – | 0.6 |
| 10.26 | 10.33–10.21 | s (br, exch.) | – | 0.9 |
| 7.58 | 7.62–7.55 | d | 8.8 | 1 |
| 6.87 | 6.89–6.83 | d | 2.0 | 1 |
| 6.76 | 6.79–6.73 | dd | 8.8, 2.1 | 1 |
| 3.82 | 3.87–3.75 | t (br) | ~8.7 | 2 |
| 3.13 | 3.20–3.06 | t | 8.7 | 2 |
| 2.67 | 2.69–2.61 | s | – | 3 |

Not compound: 3.41 (HDO, rel. int. 7.4 — dominates 3.47–3.36), 2.51 (DMSO‑d6 CHD₂ quintet), 2.71 and 1.06 (trace impurities, <0.1H), 0.00 (TMS).

Touch-ups I made to Mnova's automatic output:
- 3.82 was left as "m". Its partner at 3.13 is a clean t with J = 8.7, so by reciprocity this is the other end of an isolated CH₂CH₂; I call it a broadened triplet. The 3.87–3.75 window is wider than a 17 Hz triplet, so there may be minor unresolved structure or a shoulder there.
- 2.67 was labelled "d, J = 1.2". 1.2 Hz is below any real coupling for this signal at this linewidth; it is a singlet (3H). If it were an N‑CH₃ coupled to NH you would see J ≈ 4.8, and that is not present.
- 6.76/6.87/7.58 J values are mutually consistent (8.8 and 2.0–2.1), so the aromatic ring is 1,2,4‑trisubstituted, with H at 7.58 ortho to an electron-withdrawing group and the other two shielded by donors.
- The 12.25/12.11/10.26 singlets are exchangeable; their integrals (1.0/0.6/0.9) are not reliable stoichiometry, and the 0.6 one is likely partly exchanged with the HDO.

Two caveats worth stating: a compound CH₂ could be hidden under the water peak at 3.3–3.45 and would not be visible in this integration, and the 12.25/12.11 pair could equally be two different exchangeable protons of one compound or evidence of a minor second species. A D₂O shake would settle both.

```json
{"peaks": [{"shift": 12.25, "range": [12.31, 12.18], "mult": "s", "J": [], "integral": 1.0}, {"shift": 12.11, "range": [12.18, 12.04], "mult": "s", "J": [], "integral": 0.6}, {"shift": 10.26, "range": [10.33, 10.21], "mult": "s", "J": [], "integral": 0.9}, {"shift": 7.58, "range": [7.62, 7.55], "mult": "d", "J": [8.8], "integral": 1.0}, {"shift": 6.87, "range": [6.89, 6.83], "mult": "d", "J": [2.0], "integral": 1.0}, {"shift": 6.76, "range": [6.79, 6.73], "mult": "dd", "J": [8.8, 2.1], "integral": 1.0}, {"shift": 3.82, "range": [3.87, 3.75], "mult": "t", "J": [8.7], "integral": 2.0}, {"shift": 3.13, "range": [3.20, 3.06], "mult": "t", "J": [8.7], "integral": 2.0}, {"shift": 2.67, "range": [2.69, 2.61], "mult": "s", "J": [], "integral": 3.0}]}
```