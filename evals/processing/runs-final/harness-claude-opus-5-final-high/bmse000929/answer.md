## Processing

One pass in MestReNova: Advised Processing (FT, window, zero-fill), automatic phase (ph0 1.5, ph1 1.7), full-auto Whittaker baseline, then peak picking and multiplet analysis. 500 MHz, D₂O.

Referencing: the sharp, very intense singlet (S/N 12760) sits at −0.086 ppm on the HDO-referenced axis, and it is accompanied by lines at 0.63 / 1.75 / 2.91 — the CH₂ ladder of DSS. DSS is the internal standard here, so I re-referenced it to exactly 0.000 ppm (+0.086 ppm applied to the axis) rather than trusting HDO, which drifts with temperature.

Spectrum (PNG): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-204209/spectrum.png`
Processed document: `.../1H-mnova-204209/processed.mnova`

## Peak table

Integrals are the relative values from the automatic analysis (0.91 : 0.80 : 0.93 : 2.84 : 2.02), i.e. ~0.9 per proton, rounded to whole H.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral |
|---|---|---|---|---|
| 6.97 | 7.00–6.95 | d | 2.0 | 1H |
| 6.91 | 6.93–6.88 | d | 8.0 | 1H |
| 6.82 | 6.86–6.79 | dd | 8.1, 2.0 | 1H |
| 3.87 | 3.90–3.85 | s | – | 3H |
| 3.25 | 3.30–3.19 | t | 7.3 | 2H |
| ~2.93 | 2.98–2.88 | t | ~7.3 | (2H, obscured) |

Notes on what I changed from the automated output:

- Mnova labelled the 2.93 multiplet "DSS". That position coincides with the DSS −CH₂SO₃⁻ triplet, but a triplet near 2.9 with J ≈ 7.3 Hz is also the expected partner of the 3.25 triplet (an Ar–CH₂–CH₂–N unit). I have listed it as compound-plus-standard overlap; its integral is not usable, and the 3.25 t at 2.0H is the reliable member of the pair. A spectrum run without DSS, or a D₂O run with TSP instead, would settle it.
- The "multiplet" at 0.000 ppm is the DSS trimethylsilyl singlet (9H), not a compound signal; likewise 1.75 and 0.63. All four are excluded from the table.
- Residual HDO is at 4.79 ppm; exchangeable OH/NH protons are not observed in D₂O.

The aromatic set (d, 2.0; d, 8.0; dd, 8.1/2.0) is a clean 1,2,4-trisubstituted ring, and with one OCH₃ singlet plus a CH₂CH₂ pair this is consistent with a 3-methoxy-4-hydroxyphenethylamine (3-methoxytyramine) type structure — but that identification is inferred from the spectrum, not verified against the BMRB entry metadata, which I did not read.

```json
{"peaks": [{"shift": 6.97, "range": [7.00, 6.95], "mult": "d", "J": [2.0], "integral": 1.0}, {"shift": 6.91, "range": [6.93, 6.88], "mult": "d", "J": [8.0], "integral": 1.0}, {"shift": 6.82, "range": [6.86, 6.79], "mult": "dd", "J": [8.1, 2.0], "integral": 1.0}, {"shift": 3.87, "range": [3.90, 3.85], "mult": "s", "J": [], "integral": 3.0}, {"shift": 3.25, "range": [3.30, 3.19], "mult": "t", "J": [7.3], "integral": 2.0}, {"shift": 2.93, "range": [2.98, 2.88], "mult": "t", "J": [7.3], "integral": 2.0}]}
```