## What the sample is

The spectrum is four lines in a 9:2:2:2 ratio — a 9H singlet at exactly 0.00, two triplets (J ≈ 8) and a quintet. That is DSS, sodium 3‑(trimethylsilyl)propane‑1‑sulfonate, C6H15NaO3SSi (MW 218.33, InChIKey HWEXKRHYVOGVDA‑UHFFFAOYSA‑M), i.e. the aqueous reference compound is the analyte here, not an additive.

That matters for the automated run: `nmr_process` (MestReNova, Advised Processing → autophase → Whittaker baseline → reference) processed and referenced the data correctly, but its classifier assumes DSS lines are an internal standard and filed 2.91/1.75/0.63 under "impurities", leaving only residual HDO in the "compound" table. The processing was fine; the bookkeeping was not. So I kept Mnova's processing verdict and did the peak picking and integration myself (nmrglue), and I'm saying so because the instructions ask me to flag that.

One correction to my own work: my first manual FT came out mirrored (Bruker quadrature sense; needed the conjugate). The corrected version agrees with Mnova line for line — DSS singlet at 0.000 with HDO then falling at 4.798 ppm, two independent references agreeing to 0.01 ppm.

## Processing applied

Acquisition from `acqus`: 500 MHz (SFO1 499.8423), D2O, `zgpr` (water presaturation), SW 14.01 ppm, TD 32768, NS 4.
Processing: digital-filter/group-delay removal, 0.5 Hz exponential apodization, zero-fill to 64k, FT, phase correction essentially zero (ph0 +0.8°, ph1 0° — Mnova independently found ph0 0, ph1 1.2), automatic baseline correction, axis referenced to the DSS singlet = 0.000 ppm. Linewidths 1.5–3.3 Hz. Integrals from local linear-baseline region integration, normalized to the 9H singlet.

Spectrum (full plot + 0.4–3.1 ppm expansion): `/tmp/chem-eval-emz3b4mo/spectrum_annotated.png`
Mnova's own plot and document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-191614/spectrum.png`, `processed.mnova`

## Peak table

1H NMR (500 MHz, D2O, DSS 0.00 ppm)

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) | raw integral | assignment |
|---|---|---|---|---|---|---|
| 2.91 | 2.96–2.85 | t | 8.0 | 2 | 2.12 | CH2SO3− |
| 1.76 | 1.82–1.70 | quint | 8.2 | 2 | 2.07 | CH2 (central) |
| 0.63 | 0.69–0.57 | t | 8.5 | 2 | 2.19 | SiCH2 |
| 0.00 | 0.30–−0.30 | s | – | 9 | 9.00 (ref) | Si(CH3)3 |

J values come from line spacings in Hz: 7.69/8.23 for the 2.91 triplet, 8.44/8.66 for the 0.63 triplet; the quintet's resolvable lines (1.774, 1.757, 1.741) give 8.2 ± 0.5. The outer quintet lines (1:4:6:4:1) are at the noise level — only 4 scans — so the quintet assignment rests on the pattern plus the two triplet couplings rather than on five resolved lines. Integral precision is about ±10% for the same reason (raw 2.07–2.19 for nominal 2H).

Not compound lines, excluded from the table:
- 4.80 ppm, residual HDO, presaturated and phase-distorted (Mnova split it into its 4.80/4.72 "multiplets" with one negative integral — that pair is the solvent, not signal).
- 5.37 ppm, sharp singlet, 0.4H relative, FWHM 1.8 Hz. A genuine line (same width as the DSS lines), not a spike, not a quadrature image (its mirror about the carrier at 4.23 ppm is empty) and not a presaturation sideband. Unassigned impurity.

```json
{"peaks": [{"shift": 2.91, "range": [2.85, 2.96], "mult": "t", "J": [8.0], "integral": 2.0}, {"shift": 1.76, "range": [1.70, 1.82], "mult": "quint", "J": [8.2], "integral": 2.0}, {"shift": 0.63, "range": [0.57, 0.69], "mult": "t", "J": [8.5], "integral": 2.0}, {"shift": 0.00, "range": [-0.30, 0.30], "mult": "s", "J": [], "integral": 9.0}]}
```