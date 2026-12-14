## Processing

One pass in MestReNova: Advised Processing (exponential apodization + zero-fill, FT), automatic phase (ph0 −1.3, ph1 +0.2), full-auto Whittaker baseline, GSD peak picking and multiplet analysis. 500 MHz, 32768 points, AQ 2.34 s.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-200647/spectrum.png`
Processed document: `.../processed.mnova`

Two corrections to the automated output, both verified:

- **Solvent: DMSO-d6, not D2O as the acqus header says.** The header's HDO line at 4.79 is absent; instead there is a quintet at 2.50 and a water line at 3.35. Re-referenced on the DMSO-d6 residual (2.507 → 2.500 ppm). The re-referenced axis puts the aromatics at 7.83/6.84, which is where 4-hydroxyacetophenone sits in DMSO — independent support for the reference choice.
- **J values for the two "m" signals.** Mnova left them unassigned. I measured the line separations off the FT at 0.5, 1.0 and 2.0 Hz line broadening: 8.71, 8.66, 8.55 Hz, identical in both multiplets → **J = 8.7 Hz**, reciprocal. They are clean AA'BB' doublets (ortho coupling of a 1,4-disubstituted ring), not multiplets. My first quick FT showed 2–5 Hz "lines" under both signals; those are truncation ripple, not couplings.

The data are consistent with 4-hydroxyacetophenone (C8H8O2): OH 1H, two 2H aromatic doublets, acetyl CH3 3H.

## Peak table (compound)

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) | assignment |
|---|---|---|---|---|---|
| 10.33 | 10.36–10.29 | s (br) | – | 1H (obs. 0.88) | ArOH |
| 7.83 | 7.88–7.79 | d | 8.7 | 2H | H2/H6 (ortho to C=O) |
| 6.84 | 6.87–6.80 | d | 8.7 | 2H | H3/H5 (ortho to OH) |
| 2.47 | 2.49–2.44 | s | – | 3H | COCH3 |

Not compound: 3.35 (H2O in DMSO-d6, 0.25H), 2.50 (residual DMSO-d6 quintet, 0.09H; its outer line clips the low-field edge of the CH3 region, which is why that integral reads ~3.2–3.5 rather than 3.0). Integrals were normalized on the aromatic doublets at 2H each; the OH integrates low (0.8H) as expected for a broad exchangeable proton.

```json
{"peaks": [{"shift": 10.33, "range": [10.36, 10.29], "mult": "s", "J": [], "integral": 1.0}, {"shift": 7.83, "range": [7.88, 7.79], "mult": "d", "J": [8.7], "integral": 2.0}, {"shift": 6.84, "range": [6.87, 6.80], "mult": "d", "J": [8.7], "integral": 2.0}, {"shift": 2.47, "range": [2.49, 2.44], "mult": "s", "J": [], "integral": 3.0}]}
```