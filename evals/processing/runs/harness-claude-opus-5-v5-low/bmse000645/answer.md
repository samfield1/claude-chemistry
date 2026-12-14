**Spectrum** (processed in MestReNova: Advised Processing → auto phase (ph0 −3.1, ph1 0.2) → full‑auto Whittaker baseline → referenced on the TMS singlet at 0.000 ppm; DMSO‑d6, 400 MHz):

![plot] `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-183653/spectrum.png`

Checks: TMS present (S/N 640) and the axis is set on it; the residual DMSO quintet at 2.50 and the water line at 3.35 confirm DMSO‑d6, matching the header. No structure was supplied, so integrals are relative (normalised to ≈1H for the one‑proton aromatic signals) rather than absolute.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral |
|---|---|---|---|---|
| 9.94 | 9.97–9.92 | s | – | 1.0 |
| 8.29 | 8.32–8.26 | s (br) | – | 1.0 |
| 8.10 | 8.13–8.06 | dd | 7.2, 1.6 | 1.0 |
| 7.52 | 7.55–7.47 | ddd (m) | 8.3, 7.2, 1.6 | 1.0 |
| 7.24 | 7.31–7.18 | m (2 overlapping H) | ~7.2, 1.3 | 2.5 |
| 3.35 | 3.42–3.29 | s | – | – (H₂O) |
| 2.51 | 2.52–2.49 | quint | 1.9 | – (DMSO‑d₆) |
| 0.00 | 0.01–−0.01 | s | – | – (TMS) |

Notes: the 7.24 region is two overlapping aromatic protons (Mnova's "dtd, 17.7 Hz" is an artefact of fitting two multiplets as one — do not quote that J). The 8.29 singlet is broad and exchangeable‑looking (NH/NH₂ or OH type); 9.94 is an aldehyde‑region singlet. Integrals of the overlapped region are ±0.2 H.

```json
{"peaks": [{"shift": 9.94, "range": [9.92, 9.97], "mult": "s", "J": [], "integral": 1.0}, {"shift": 8.29, "range": [8.26, 8.32], "mult": "s", "J": [], "integral": 1.0}, {"shift": 8.10, "range": [8.06, 8.13], "mult": "dd", "J": [7.2, 1.6], "integral": 1.0}, {"shift": 7.52, "range": [7.47, 7.55], "mult": "ddd", "J": [8.3, 7.2, 1.6], "integral": 1.0}, {"shift": 7.24, "range": [7.18, 7.31], "mult": "m", "J": [], "integral": 2.5}]}
```