**Processing.** One pass in MestReNova on `./bmse000626/1H`: Advised Processing (FT with the acqus parameters, window, zero-fill), automatic phase (ph0 −1.5, ph1 +0.2), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis. 500 MHz, header solvent D2O.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-174649/spectrum.png` (Mnova document in the same folder).

**Checks / caveats, stated rather than hidden**
- The header says D2O but no HDO line at ~4.79 is present — the residual water was almost certainly suppressed or removed, so the sample is still consistent with D2O. I did not re-reference off a solvent line; the axis is on the 0.000 ppm line already present (DSS/TSP-type reference), which is the standard for this kind of aqueous dataset.
- Mnova skipped multiplet (J) analysis on every signal: the picked regions are only 0.02–0.03 ppm wide, i.e. the lines are not resolved into countable components at this digital resolution/linewidth. I therefore cannot give honest J values from this data. Any J I wrote down would be invented. If you want couplings, the fix is more zero-filling plus mild resolution enhancement (or the original higher-resolution acquisition), not more processing of this table.
- No structure was supplied, so integrals are relative. I normalised to the smallest aromatic signal = 1 H; the three upfield signals (3.76, 2.81, 2.72) then come out non-integral (≈3.8, 2.7, 2.7 H), which suggests either overlap at 3.76 or that this is not a single pure compound. I did not assign a structure.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (rel., arom. H = 1) |
|---|---|---|---|---|
| 10.63 | 10.65–10.62 | br s / unresolved | n.d. | 1.1 |
| 7.21 | 7.24–7.21 | unresolved m | n.d. | 1.0 |
| 7.09 | 7.09–7.07 | unresolved m | n.d. | 1.0 |
| 7.00 | 7.00–6.98 | unresolved m | n.d. | 1.1 |
| 6.72 | 6.73–6.70 | unresolved m | n.d. | 0.9 |
| 3.76 | 3.77–3.74 | unresolved m | n.d. | 3.8 |
| 2.81 | 2.83–2.78 | unresolved m | n.d. | 2.7 |
| 2.72 | 2.74–2.70 | unresolved m | n.d. | 2.7 |
| 1.36 | 1.39–1.32 | unresolved m | n.d. | 1.0 |

The 1.36 and 10.63 signals are sharp and isolated; treat them as possible impurity/exchangeable lines until a structure is on the table.

```json
{"peaks": [{"shift": 10.633, "range": [10.65, 10.62], "mult": "br s", "J": [], "integral": 1.1}, {"shift": 7.214, "range": [7.24, 7.21], "mult": "m", "J": [], "integral": 1.0}, {"shift": 7.085, "range": [7.09, 7.07], "mult": "m", "J": [], "integral": 1.0}, {"shift": 6.995, "range": [7.00, 6.98], "mult": "m", "J": [], "integral": 1.1}, {"shift": 6.721, "range": [6.73, 6.70], "mult": "m", "J": [], "integral": 0.9}, {"shift": 3.760, "range": [3.77, 3.74], "mult": "m", "J": [], "integral": 3.8}, {"shift": 2.807, "range": [2.83, 2.78], "mult": "m", "J": [], "integral": 2.7}, {"shift": 2.721, "range": [2.74, 2.70], "mult": "m", "J": [], "integral": 2.7}, {"shift": 1.355, "range": [1.39, 1.32], "mult": "m", "J": [], "integral": 1.0}]}
```