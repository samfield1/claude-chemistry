## Processing

One point needed fixing: the acqus header says **D2O**, but the residual solvent line carries 13C satellites at ±104.5 Hz (J = 209 Hz) — that is CHCl3, not HDO. Reprocessed as CDCl3 and referenced the satellite-confirmed line to 7.26 ppm. TMS then lands at 0.013 ppm, which confirms the axis independently.

Pipeline: Advised Processing (window/FT/zero-fill) → automatic phase (ph0 0.9, ph1 0.2) → full-auto Whittaker baseline → reference on CHCl3 7.26 → GSD peak picking + multiplet analysis. 500 MHz.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-192419/spectrum.png`
Mnova document: `…/1H-mnova-192419/processed.mnova`

## Peak table

| δ (ppm) | Range (ppm) | Mult. | J (Hz) | Integral (H) |
|---|---|---|---|---|
| 8.19 | 8.25–8.13 | br s | – | 1 (0.9 raw) |
| 7.60 | 7.63–7.56 | d (fine meta) | 7.9, 0.9 | 1 |
| 7.41 | 7.44–7.34 | d (fine meta) | 8.2, 0.9 | 1 |
| 7.23 | 7.30–7.16 | m | – | 3 (3.4 raw; includes residual CHCl3) |
| 3.85 | 3.87–3.81 | s (fine, 0.9) | – | 2 (2.4 raw) |

Not compound: 1.60 (H2O in CDCl3, 0.09), 0.01 (TMS, 0.17). I moved both out of the compound list.

Notes on the touch-ups I made to the automated output:
- Mnova's "dq 0.9, 7.9" and "dt 0.9, 8.2" are the two benzo doublets with unresolved meta coupling; a chemist writes them as d (J ≈ 8) with a ~1 Hz fine splitting.
- Mnova's "d, J = 1.1" at 3.85 is the long-range benzylic coupling to the ring CH; report it as a singlet (or fine d).
- Integrals: the two clean aromatic doublets are the reliable 1H anchors. On that scale the NH integrates 0.87 (normal for a broad exchangeable line) and the CH2 2.37 — ~18% high, from the overlapping baseline/water foot in that window. Rounded to whole H the set is 1:1:1:3:2 = 8 H observed; the COOH proton is not seen (broad/exchanged).

The pattern — NH 8.19 br s, two ortho-coupled benzo H at 7.60/7.41, a 3H envelope at 7.16–7.30 (H2, H5, H6), and a 2H singlet at 3.85 with no other aliphatic signal — is consistent with **indole-3-acetic acid** in CDCl3. That is my inference from the spectrum, not a database identification.

```json
{"peaks": [{"shift": 8.19, "range": [8.13, 8.25], "mult": "br s", "J": [], "integral": 1.0}, {"shift": 7.60, "range": [7.56, 7.63], "mult": "d", "J": [7.9], "integral": 1.0}, {"shift": 7.41, "range": [7.34, 7.44], "mult": "d", "J": [8.2], "integral": 1.0}, {"shift": 7.23, "range": [7.16, 7.30], "mult": "m", "J": [], "integral": 3.0}, {"shift": 3.85, "range": [3.81, 3.87], "mult": "s", "J": [], "integral": 2.0}]}
```