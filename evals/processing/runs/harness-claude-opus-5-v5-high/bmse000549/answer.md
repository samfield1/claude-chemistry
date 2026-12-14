# Processing

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-184129/spectrum.png`
Mnova document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-184129/processed.mnova`

- 500 MHz, Advised Processing (apodisation/zero-fill/FT), automatic phase (ph0 −0.9, ph1 +0.1), full-auto Whittaker baseline, GSD peak picking + automatic multiplets.
- **Solvent correction.** The acqus header says D2O, but there is no HDO line at 4.79. The dominant line at 2.05 with the water line at 2.84 is acetone‑d6. I reprocessed with `solvent = acetone`; referencing moved 2.067 → 2.050 ppm (a −0.017 ppm correction to the original axis). Every shift below is on the corrected axis.
- Integrals are scaled to 22 H (C18H22O2).

The data are consistent with **estrone** in acetone‑d6: phenol OH singlet at 7.95, a 1,3,4‑trisubstituted ring A (d 8.5 / dd 8.4, 2.7 / d 2.7), the C18 methyl singlet at 0.89, and the C16 H2 next to the C17 ketone at 2.40. This is an identification from the spectrum, not from the file metadata.

# Peak table

| δ (ppm) | Range (ppm) | Mult | J (Hz) | Int (H) | Assignment |
|---|---|---|---|---|---|
| 7.95 | 7.97–7.93 | br s | – | 1 | ArOH (exchangeable; raw integral 0.6) |
| 7.10 | 7.13–7.07 | d | 8.5 | 1 | H1 |
| 6.60 | 6.63–6.57 | dd | 8.4, 2.7 | 1 | H2 |
| 6.54 | 6.57–6.52 | d | 2.7 | 1 | H4 |
| 2.82 | 2.89–2.75 | m | – | 2 | H6ab (overlaps H2O at 2.84) |
| 2.40 | 2.48–2.31 | m | – | 2 | H16ab |
| 2.20 | 2.24–2.17 | m | ~9 | 1 | H9 |
| ~2.00 | 2.12–1.90 | m | – | ~3 | H12/H15 — **obscured by acetone‑d6 residual** |
| 1.83 | 1.89–1.78 | m | – | 1 | H7 or H11 |
| 1.59 | 1.71–1.47 | m | – | 3 | ring C/D CH, CH2 |
| 1.40 | 1.47–1.33 | m | – | 3 | ring C/D CH, CH2 |
| 0.89 | 0.91–0.87 | s | – | 3 | C18 H3 |

Touch-ups I made to the automated output: Mnova fitted 6.54 as "t, 1.8" — it is the meta doublet of H4 (J = 2.7, matching the 2.7 Hz in the 6.60 dd); the 1.47 (0.27 H) and 1.29 (0.10 H) entries are GSD shoulders of the 1.33–1.71 envelope and are merged into it; 2.03 is solvent.

Caveats worth knowing before you use these integrals: ~3 H in the 1.90–2.12 window sit under the acetone‑d6 quintet and cannot be integrated honestly (I listed them as ~3 H by difference to 22 H), and the 2.82 multiplet includes residual H2O (raw scaled value 3.98 vs 2 H expected). The OH integrates low (0.6 H) from exchange broadening.

```json
{"peaks": [{"shift": 7.95, "range": [7.93, 7.97], "mult": "br s", "J": [], "integral": 1.0}, {"shift": 7.10, "range": [7.07, 7.13], "mult": "d", "J": [8.5], "integral": 1.0}, {"shift": 6.60, "range": [6.57, 6.63], "mult": "dd", "J": [8.4, 2.7], "integral": 1.0}, {"shift": 6.54, "range": [6.52, 6.57], "mult": "d", "J": [2.7], "integral": 1.0}, {"shift": 2.82, "range": [2.75, 2.89], "mult": "m", "J": [], "integral": 2.0}, {"shift": 2.40, "range": [2.31, 2.48], "mult": "m", "J": [], "integral": 2.0}, {"shift": 2.20, "range": [2.17, 2.24], "mult": "m", "J": [], "integral": 1.0}, {"shift": 2.00, "range": [1.90, 2.12], "mult": "m", "J": [], "integral": 3.0}, {"shift": 1.83, "range": [1.78, 1.89], "mult": "m", "J": [], "integral": 1.0}, {"shift": 1.59, "range": [1.47, 1.71], "mult": "m", "J": [], "integral": 3.0}, {"shift": 1.40, "range": [1.33, 1.47], "mult": "m", "J": [], "integral": 3.0}, {"shift": 0.89, "range": [0.87, 0.91], "mult": "s", "J": [], "integral": 3.0}]}
```