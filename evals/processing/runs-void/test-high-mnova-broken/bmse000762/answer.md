## What I did

`nmr_process` (MestReNova) did the primary processing: Advised Processing → automatic phase (ph0 1.0, ph1 2.4) → full-auto Whittaker baseline → solvent reference. The sharp singlet it found at 0.000 ppm is DSS, confirmed by its CH2 multiplets at 2.91/1.75/0.63, so the axis is referenced to DSS, not to HDO (pulse program is `zgcppr`, i.e. presaturation on the water at 4.79 ppm; 500 MHz, D2O, D1 2 s, AQ 1.5 s).

Mnova's **automatic multiplet analysis was skipped on all six compound signals** (no J values, ranges truncated to 0.02–0.04 ppm), so I re-derived multiplicities, J and integrals myself with nmrglue — I am telling you this because it is outside the normal one-call workflow. Two things had to be handled by hand:

- My own FT left ~364° of first-order phase (residual 0.99-point group delay after digital-filter removal); I fitted and removed it. The aromatic region still carries ~+50° of zero-order roll relative to the aliphatic region.
- Because of that roll, the aromatic integrals are **not** trapezoid areas. All integrals below come from complex-Lorentzian deconvolution with the local phase as a fit parameter (absorptive area = πAw/2). Accuracy ≈ ±5–10 %; the two lines of the 7.389 doublet came out within 7 % of each other, which is the internal check on that.

Spectrum: `bmse000762_1H.png` (full spectrum with aromatic and aliphatic insets) and Mnova's own plot at `…/spectra/1H-mnova-180307/spectrum.png`. The Mnova document is at `…/processed.mnova`.

## Peak table

δ referenced to DSS = 0.000. Integrals normalised so that the 7.389 doublet = 1.00 H.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral |
|---|---|---|---|---|
| 7.767 | 7.740–7.790 | dd | 8.5, 2.6 | 1.04 (1H) |
| 7.697 | 7.666–7.725 | m (2 overlapped H) | contains a 2.6 Hz doublet | 1.92 (2H) |
| 7.389 | 7.360–7.420 | d | 8.4 | 1.00 (1H) |
| 3.667 | 3.645–3.690 | s | – | 11.2 |
| 3.149 | 3.130–3.170 | s | – | 3.10 (3H) |
| 3.006 | 2.985–3.025 | s | – | 3.12 (3H) |

Line positions behind the J values (Hz, deconvoluted): 3887.87 / 3885.25 / 3879.35 / 3876.72 for the dd (J = 8.52, 2.62, reciprocal within 0.01 Hz) and 3697.31 / 3688.95 for the doublet (J = 8.36). The 8.5/8.4 pair is reciprocal, so those two protons are ortho neighbours. The 7.697 envelope deconvolutes to five lines (3853.6, 3852.0, 3849.5, 3845.6, 3836.9 Hz) with a 2.6 Hz spacing in it — consistent with a meta-coupled doublet partnering the dd, overlapped by a second proton. I would not quote a J for it; "m, 2H" is the honest label.

Not compound signals, excluded above: DSS at 0.000 (s, 9H), 2.91 (m), 1.76 (m), 0.63 (m); HDO at 4.79, presaturated. Trace singlets at 3.81, 3.52, 3.29 and 2.96 ppm, each < 0.1 H on this scale.

## One thing you should look at

The integrals are not self-consistent for a single compound. The 3.667 singlet is a single sharp Lorentzian (FWHM 2.1 Hz, narrower than the 3.149/3.006 lines at 2.45 Hz) with 3.60× the area of each of the 3 H methyl singlets, i.e. ~11 H. T1 bias cannot explain it: at D1 + AQ = 3.5 s a long-T1 sharp singlet would be *under*-integrated, not over. So 3.667 is almost certainly a separate, more concentrated component (a sharp 2-line-free singlet at 3.67 in D2O is typical of ethylene glycol, PEG or a similar additive), while the 1:2:1 aromatic pattern plus two 3 H singlets 0.144 ppm apart (classic hindered amide N(CH3)2) belongs to the analyte. If you tell me the compound I will re-normalise the integrals to its H count and reassign.

```json
{"peaks": [{"shift": 7.767, "range": [7.740, 7.790], "mult": "dd", "J": [8.5, 2.6], "integral": 1.04}, {"shift": 7.697, "range": [7.666, 7.725], "mult": "m", "J": [], "integral": 1.92}, {"shift": 7.389, "range": [7.360, 7.420], "mult": "d", "J": [8.4], "integral": 1.00}, {"shift": 3.667, "range": [3.645, 3.690], "mult": "s", "J": [], "integral": 11.2}, {"shift": 3.149, "range": [3.130, 3.170], "mult": "s", "J": [], "integral": 3.10}, {"shift": 3.006, "range": [2.985, 3.025], "mult": "s", "J": [], "integral": 3.12}]}
```