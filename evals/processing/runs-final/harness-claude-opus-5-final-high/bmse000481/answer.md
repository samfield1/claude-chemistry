## Processing

One `nmr_process` run plus one corrective re-reference. Pipeline: Advised Processing (window, zero-fill, FT), automatic phase (ph0 0.7, ph1 0.2), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis. 500 MHz (SFO1 499.842, `zgpr`, TD 32768, TE 300 K).

Spectrum plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-192937/spectrum.png`
Processed document: `.../1H-mnova-192937/processed.mnova`

Two things I had to settle, both checked rather than assumed:

- **Solvent: CDCl3, not the D2O in the header.** The sample contains a line at 7.25 carrying ±104.5 Hz 13C satellites (1J = 209 Hz = CHCl3), a small 1.56 line (H2O in CDCl3), and nothing at all in the 4.6–4.8 window (no residual HDO, not even a presat hole). The `zgpr` pulse program and the `SOLVENT= D2O` entry are leftovers in the parameter set.
- **Reference: the sharp 0 ppm singlet (TMS, S/N 885) set to 0.000.** Mnova's solvent autoreference had latched onto a compound line. With TMS at 0.000 the CHCl3 line falls at 7.249, i.e. 0.011 ppm from 7.26 — the two independent references agree, so the axis is good to about ±0.01 ppm. (A side note: my own diagnostic FT came out mirrored because nmrglue needs `rev` for Bruker data; after reversing, my line list matches Mnova's to 0.001 ppm.)

The data are **phenyl acetate** (C8H8O2): a 3H acetyl singlet at 2.29 (db median for an acetate CH3: 2.27, r = 5) plus a monosubstituted ring with the donor-type ordering meta > para > ortho, 2H:1H:2H. Literature CDCl3 values for phenyl acetate (7.37 t, 7.22 t, 7.08 d, 2.29 s) reproduce the observed spectrum line for line. The identity is inferred from the spectrum, not from a registry lookup.

## Peak table

1H NMR (500 MHz, CDCl3, TMS = 0.00)

| δ (ppm) | range (ppm) | mult | J (Hz) | integral | assignment |
|---|---|---|---|---|---|
| 7.37 | 7.41–7.32 | t | 7.9 | 2H | meta CH |
| 7.22 | 7.27–7.18 | t | 7.4 | 1H | para CH (region overlaps residual CHCl3 at 7.25) |
| 7.08 | 7.12–7.03 | d | 8.1 (each line further split ~1.1) | 2H | ortho CH |
| 2.29 | 2.32–2.27 | s | – | 3H | CH3 |

Raw integrals from the resolved lines, scaled to 8 H, were 1.88 / 1.07 / 1.79 / 3.25; I rounded to whole protons. The 1.07 for the para triplet is inflated by the overlapping CHCl3 singlet (~0.3 H of area in that window). Mnova labelled the CH3 "d, J = 1.2" — that is a GSD shoulder artefact; it is a singlet. J values above are measured from line positions (7.9 and 7.4 Hz from the two triplets, 8.1 Hz plus a 0.85–1.1 Hz meta/para splitting on the ortho doublet).

Lines that are **not** the compound, kept out of the table: 7.25 (CHCl3), 2.16 and 2.42 (13C satellites of the acetyl CH3, 1J = 130 Hz, 0.55% each), 1.56 (H2O), 1.26 (~0.05 H, grease/alkane), 0.00 (TMS). Three small lines I cannot name and therefore only flag: 2.26 (0.14 H), 2.08 (0.10 H, shift consistent with AcOH from ester hydrolysis), and 7.42–7.49 (0.12 H, minor aromatic impurity).

```json
{"peaks": [{"shift": 7.37, "range": [7.32, 7.41], "mult": "t", "J": [7.9], "integral": 2.0}, {"shift": 7.22, "range": [7.18, 7.27], "mult": "t", "J": [7.4], "integral": 1.0}, {"shift": 7.08, "range": [7.03, 7.12], "mult": "d", "J": [8.1, 1.1], "integral": 2.0}, {"shift": 2.29, "range": [2.27, 2.32], "mult": "s", "J": [], "integral": 3.0}]}
```