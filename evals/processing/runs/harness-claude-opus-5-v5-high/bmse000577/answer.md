## Processing

One pass in MestReNova on `./bmse000577/1H` (Bruker, zgpr presaturation, 500 MHz, D2O, 300 K, NS = 4, TD 32768, SW 14.01 ppm):

- Advised Processing (window + zero-fill + FT)
- Automatic phase: ph0 −1.4°, ph1 +0.1° (essentially in phase already)
- Full-auto Whittaker baseline
- Referencing: the sharp singlet at 0.000 ppm with its partner lines at 2.91 and 0.63 ppm is **DSS**, so the axis is set on DSS (+0.027 ppm applied) rather than on HDO, which drifts with temperature. HDO then falls at 4.79.
- GSD peak picking → classification → automatic multiplet analysis

Spectrum (PNG): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-184110/spectrum.png`
Processed document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-184110/processed.mnova`

Everything below is Mnova's automatic multiplet table, with my touch-ups. Integrals are normalised so that the two one-proton aromatic multiplets (7.78, 7.51) average 1.00 H; there is no structure supplied, so this is a relative scale.

## Peak table

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) | comment |
|---|---|---|---|---|---|
| 8.49 | 8.54–8.44 | m (two overlapping: ~d, J ≈ 2 and ~dd, J ≈ 5, 1.6) | – | 1.7 (≈2H) | α-pyridine H2 + H6 |
| 7.78 | 7.81–7.75 | dt | 8.0, 2.0 | 1.00 | pyridine H4 |
| 7.51 | 7.54–7.47 | ddd | 8.0, 5.0, 0.9 | 0.98 | pyridine H5 |
| 4.83 | 4.84–4.82 | m (obscured) | – | 0.2 | on the HDO foot, attenuated by the zgpr presaturation; intensity not quantitative |
| 2.61 | 2.72–2.49 | m (composite — contains at least one sharp singlet plus CH2 multiplets) | – | 7.3 | Mnova lumped this region; do not quote it as one multiplet |
| 1.94 | 2.01–1.88 | m | – | 1.3 | |

Excluded as non-compound: 4.79 (HDO), and the DSS internal standard at 0.00 (s, 9H), 2.91, 1.75, 0.63.

Two things worth your eye on the raw plot:
- The 2.49–2.72 lump is the weak point of the automatic analysis. Its integral (≈7 H against 1 H aromatic) and its width say it is a singlet (looks like an N–CH3) sitting on top of two or three CH2 multiplets. If you need those separately, deconvolute that window by hand in the saved .mnova.
- The 4.83 signal sits inside the presaturated water region, so its integral is meaningless as printed.

Inferred, not verified: the aromatic pattern (2H near 8.49, dt 7.78 with J = 8/2, ddd 7.51 with J = 8/5/0.9) is a textbook **3-monosubstituted pyridine**; together with a CH near 4.83, an N-CH3-like singlet in the 2.6 region and CH2 envelopes at 2.6/1.94, the sample is consistent with a cotinine-type 1-methyl-5-(3-pyridyl)pyrrolidinone. I did not confirm that from a reference spectrum and the acquisition files carry no sample title, so treat the identity as a hypothesis, not an assignment.

Method note: the processing and the numbers above are MestReNova's. I also ran a quick independent nmrglue FT as a cross-check; it gave an internally inconsistent frequency axis, so I discarded it rather than reconcile it — the Mnova result stands on its own (correct solvent/DSS referencing, flat baseline, in-phase lines).

```json
{"peaks": [{"shift": 8.49, "range": [8.44, 8.54], "mult": "m", "J": [], "integral": 1.7}, {"shift": 7.78, "range": [7.75, 7.81], "mult": "dt", "J": [8.0, 2.0], "integral": 1.0}, {"shift": 7.51, "range": [7.47, 7.54], "mult": "ddd", "J": [8.0, 5.0, 0.9], "integral": 0.98}, {"shift": 4.83, "range": [4.82, 4.84], "mult": "m", "J": [], "integral": 0.2}, {"shift": 2.61, "range": [2.49, 2.72], "mult": "m", "J": [], "integral": 7.3}, {"shift": 1.94, "range": [1.88, 2.01], "mult": "m", "J": [], "integral": 1.3}]}
```