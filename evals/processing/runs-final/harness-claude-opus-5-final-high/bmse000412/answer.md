## Processing

One pass through MestReNova: Advised Processing (FT with the acquisition-derived window/zero-fill), automatic phase (ph0 0.9, ph1 0.1), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis. 500 MHz.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-191337/spectrum.png`
(Mnova document, if you want to touch it up by hand: `.../processed.mnova`)

**Referencing / solvent — one thing to be aware of.** The header says D2O, and the tool's automatic check flagged "looks like CDCl3" from a singlet at 7.206 with satellites. I am overriding that check: the spectrum contains the full **DSS** pattern — 0.000 (SiMe3, 9H), 0.643 (CH2–Si), 2.892 (CH2–SO3), with the 1.76 multiplet unpicked — which is the standard internal reference for aqueous (BMRB-style) metabolite samples, not a CDCl3 sample. The axis is referenced to the DSS silyl singlet at 0.000 ppm (+0.011 ppm applied), which is the correct zero for D2O. The residual HDO (~4.70–4.79) and the DSS lines are excluded from the compound table below. No corrective re-processing was needed.

## Peak table (compound lines only)

Integrals normalised to 8 H, which is what the raw relative values already come to (1.09 : 1.01 : 1.86 : 2.91 : 2.84).

| δ (ppm) | Range (ppm) | Mult | J (Hz) | Integral |
|---|---|---|---|---|
| 7.22 | 7.24–7.19 | dd | 7.5, 1.7 | 1H |
| 7.16 | 7.19–7.13 | td | 7.7, 1.7 | 1H |
| 6.92 | 6.97–6.87 | m (overlapping dd + td) | — | 2H |
| 2.84 | 2.88–2.81 | t | 7.4 | 2H |
| 2.48 | 2.52–2.45 | t | 7.4 | 2H |

Excluded as non-compound: 2.892 (DSS CH2SO3), 0.643 (DSS CH2Si), 0.000 (DSS SiMe3), and the HDO line near 4.7–4.8.

Changes I made to Mnova's automatic output: dropped the three DSS lines from the compound list, labelled the 6.92 signal as an overlap of two aromatic multiplets (Mnova's bare "m" at 1.86 H is two protons, not a real single multiplet), and rounded integrals to whole H.

Structurally the pattern is self-consistent: a 1,2-disubstituted benzene (one dd with only ortho+meta coupling, one td, two more H overlapped at 6.92) plus an isolated Ar–CH2–CH2–C(=O) unit (mutually coupled triplets, J 7.4 Hz, 2H each), 8 non-exchangeable H with the acidic/phenolic H exchanged into HDO. I did not run an identification against a database, so treat the skeleton as inferred from the spectrum, not confirmed.

```json
{"peaks": [{"shift": 7.22, "range": [7.19, 7.24], "mult": "dd", "J": [7.5, 1.7], "integral": 1.0}, {"shift": 7.16, "range": [7.13, 7.19], "mult": "td", "J": [7.7, 1.7], "integral": 1.0}, {"shift": 6.92, "range": [6.87, 6.97], "mult": "m", "J": [], "integral": 2.0}, {"shift": 2.84, "range": [2.81, 2.88], "mult": "t", "J": [7.4], "integral": 2.0}, {"shift": 2.48, "range": [2.45, 2.52], "mult": "t", "J": [7.4], "integral": 2.0}]}
```