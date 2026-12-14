**Processed in one pass (MestReNova):** Advised Processing → autophase (ph0 −3.1, ph1 +0.2) → full‑auto Whittaker baseline → referenced on the DMSO‑d6 residual (2.508 → 2.500 ppm). 400 MHz, DMSO‑d6. Checks came back clean: the header solvent (DMSO) agrees with the residual septet seen at 2.50, and there is no TMS/grease singlet near 0 to argue with.

Plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-163336/spectrum.png`
Processed document (open to inspect/adjust by hand): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-163336/processed.mnova`

Peak table (integrals normalized to the 8.09 dd = 1H, since no structure was supplied):

| δ (ppm) | Range (ppm) | Mult | J (Hz) | Integral |
|---|---|---|---|---|
| 9.94 | 9.96–9.91 | s | – | 0.9 (1H) |
| 8.29 | 8.31–8.26 | s (br) | – | 1.1 (1H) |
| 8.09 | 8.13–8.06 | dd | 7.2, 1.6 | 1.00 (1H) |
| 7.51 | 7.55–7.48 | m (≈ddd) | ~7.3, ~1.5 | 1.1 (1H) |
| 7.24 | 7.30–7.17 | m (2 overlapping ddd) | – | 2.6 (2H) |
| 3.34 | 3.37–3.32 | s | – | 0.3 — HDO, not compound |

Touch‑ups I made to Mnova's automatic output, and why:
- Mnova reported the 7.17–7.30 envelope as a single "dtd, J = 1.3, 7.2, 17.7 Hz". A 17.7 Hz coupling is not physical for aromatic CH's here; it is a fitting artifact from two overlapping ortho‑coupled multiplets. Reported as m, 2H.
- 7.51 is labelled m; it is almost certainly a d with unresolved meta coupling (ddd, J ≈ 7.3, 1.5 Hz), but I did not resolve it from the automatic fit.
- 3.34 is water in DMSO‑d6; moved out of the compound list.
- Integrals are relative. The 9.94 singlet reads low (0.9) and the 8.29 singlet high (1.1), which is the usual consequence of a broad exchangeable/aldehydic line plus baseline at the region edges.

Two things worth flagging rather than hiding:
- The aromatic/aldehyde pattern (1 + 1 + 1 + 2 CH with one ortho‑disubstituted‑benzo ring, plus a downfield singlet at 9.94 and a sharp singlet at 8.29) is consistent with an indole‑3‑carbaldehyde type compound in DMSO‑d6, but I have not verified the identity against a structure and you did not give one, so take that as a suggestion only.
- No peak was picked downfield of 9.94. If the sample has a broad NH/OH near 11–12 ppm it is too broad for GSD to pick at this threshold; check the plot in that window before you report "no NH".

```json
{"peaks": [{"shift": 9.94, "range": [9.91, 9.96], "mult": "s", "J": [], "integral": 1.0}, {"shift": 8.29, "range": [8.26, 8.31], "mult": "s", "J": [], "integral": 1.0}, {"shift": 8.09, "range": [8.06, 8.13], "mult": "dd", "J": [7.2, 1.6], "integral": 1.0}, {"shift": 7.51, "range": [7.48, 7.55], "mult": "m", "J": [], "integral": 1.0}, {"shift": 7.24, "range": [7.17, 7.30], "mult": "m", "J": [], "integral": 2.0}]}
```