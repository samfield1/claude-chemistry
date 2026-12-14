## Processing

One pass in MestReNova: Advised Processing (FT with window + zero-fill), automatic phase (ph0 −0.4°, ph1 +0.2°), full-auto Whittaker baseline, referenced on the DMSO residual (2.512 → 2.500 ppm). 600 MHz, DMSO‑d6 (header and residual peaks agree; no TMS line, so no re-referencing needed).

Spectrum plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-213050/spectrum.png`
Processed document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-213050/processed.mnova`

## Peak table

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 7.54 | 7.58–7.49 | d | 15.8 | 2 |
| 7.32 | 7.37–7.25 | d | 2.0 | 2 |
| 7.15 | 7.21–7.10 | dd | 8.2, 2.0 | 2 |
| 6.82 | 6.89–6.79 | d | 8.1 | 2 |
| 6.75 | 6.79–6.69 | d | 15.8 | 2 |
| 6.06 | 6.12–6.01 | s | – | 1 |
| 3.83 | 3.89–3.76 | s | – | 6 |

Changes I made to Mnova's automatic output:
- Removed the 3.39 ppm "multiplet" (relative integral 19.2, which Mnova's multiplet analysis itself skipped): that is HDO in DMSO‑d6, not compound.
- Removed the 2.50 ppm line: DMSO‑d6 residual.
- Rounded integrals to whole protons. Mnova's relative values (1.84, 2.01, 1.92, 1.94, 1.97, 0.94, 6.42) already sit on a 1H scale, so no rescaling was applied.
- The 8.1 (d at 6.82) and 8.3 (dd at 7.15) Hz values are the same ortho coupling measured on two multiplets; I quote 8.2 Hz for the dd.

## What it looks like

17 H accounted for: an AB pair with J = 15.8 Hz (E‑alkene, 2H each), a 1,2,4‑trisubstituted aromatic set (d 2.0 / dd 8.2, 2.0 / d 8.1, 2H each), one vinyl/methine singlet, and 6H of OMe. That symmetry (everything doubled) plus the 6.06 singlet is the enolised 1,3‑diketone of curcumin, drawn above.

Caveat: no peaks were picked downfield of 7.6 ppm. Curcumin's two phenolic OH (~9.7, s) and the enol OH (~16.4, very broad) are expected there; they are either broadened out, exchanged, or outside the plotted/processed region. I did not verify that region independently — if you want them, re-plot the processed document out to 18 ppm.

```json
{"peaks": [{"shift": 7.54, "range": [7.49, 7.58], "mult": "d", "J": [15.8], "integral": 2.0}, {"shift": 7.32, "range": [7.25, 7.37], "mult": "d", "J": [2.0], "integral": 2.0}, {"shift": 7.15, "range": [7.10, 7.21], "mult": "dd", "J": [8.2, 2.0], "integral": 2.0}, {"shift": 6.82, "range": [6.79, 6.89], "mult": "d", "J": [8.1], "integral": 2.0}, {"shift": 6.75, "range": [6.69, 6.79], "mult": "d", "J": [15.8], "integral": 2.0}, {"shift": 6.06, "range": [6.01, 6.12], "mult": "s", "J": [], "integral": 1.0}, {"shift": 3.83, "range": [3.76, 3.89], "mult": "s", "J": [], "integral": 6.0}]}
```