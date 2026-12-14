## Spectrum

Processed in MestReNova (Advised Processing → autophase ph0 −0.7/ph1 0.2 → full-auto Whittaker baseline → reference), 400 MHz, D2O, TE register 306 K, zg, NS = 1.

- Mnova plot (correct axis): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-174600/spectrum.png`
- My own labelled plot, full + vertical expansion: `/tmp/chem-eval-zzvlphn3/bmse000134_1H.png`

Two things I had to decide, because the automation got them half right:

1. **Axis direction.** Mnova's orientation is the correct one. My independent nmrglue pipeline without `rev` gave the mirror image (reflected about the carrier, which sits exactly on HDO), which would have put a 1:2:1 triplet with J = 7.4 Hz at 8.46 ppm and a 1:3:3:1 quartet at 7.16 ppm — chemically impossible. In the Mnova orientation those become a 3H CH3 triplet at 1.06 and a 2H quartet at 2.37, with a 3.00:2.03 integral ratio. I rebuilt my axis to match and the two processings then agree to ≤0.01 ppm on every line.
2. **Reference.** There is one sharp singlet (w½ ≈ 1.4 Hz intrinsic) that I set to 0.000 = DSS/TSP, per the usual BMRB convention; its area is 0.05 H relative to the analyte, i.e. ~0.5 mM DSS against ~50 mM analyte, which is the right order for a 9H standard. Caveat: HDO then falls at 4.822 ppm, which corresponds to a sample near 22 °C, not the 306 K setpoint (which would predict 4.67). If you prefer HDO-referencing at 306 K, subtract 0.15 ppm from every shift. Mnova's own "solvent = CDCl3, 7.251 with 209 Hz satellites" check is a false positive — that line is the compound's 7.26 doublet, and the "satellites" are the other half of an AB pattern.

Mnova's automatic multiplet analysis skipped all eight signals and left the integrals unscaled, so the table below is mine: areas by trapezoidal integration of the regions given, normalised to CH3 = 3.00 H; J from line positions at 0.037 Hz/point digital resolution.

## Peak table

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 7.26 | 7.300–7.230 | d | 8.6 | 1.03 → 1 |
| 6.91 | 6.945–6.875 | d | 8.7 | 1.03 → 1 |
| 6.08 | 6.112–6.050 | br s (w½ 4.5 Hz) | – | 1.01 → 1 |
| 5.70 | 5.730–5.665 | br s (w½ 3.5 Hz) | – | 1.00 → 1 |
| 4.82 | 4.95–4.70 | s | – | HDO, not compound (24.8 H equiv.) |
| 4.62 | 4.660–4.585 | s | – | 2.07 → 2 |
| 2.37 | 2.420–2.315 | q | 7.4 | 2.03 → 2 |
| 1.06 | 1.115–1.015 | t | 7.4 | 3.00 → 3 |
| 0.00 | 0.05–−0.05 | s | – | DSS reference (0.05 H equiv.) |

Notes on the table:
- Total compound H = 11.2 → 11 H, pattern 3:2:2:1:1:1:1.
- The 6.91/7.26 pair is a mutually coupled AB (J 8.64 ± 0.04 reciprocal; inner/outer line intensity ratio 1.13, matching J/Δν = 8.6/136 Hz), not two independent doublets.
- 5.70 and 6.08 are broadened by unresolved small couplings (geminal/allylic, ~1–1.5 Hz); 6.08 showed a 0.8 Hz splitting at 0.3 Hz line broadening. With 1 Hz LB they are reported as broad singlets.
- Excluded from the compound list: weak lines at 1.00/1.13 and 2.30/2.43 (±25 Hz about the main peaks, spinning sidebands, ~3%), 0.905/1.22 (±63 Hz, 13C satellites of the CH3, ~1%), and a 0.01 H line at 2.92.
- Fragments the data support (no structure was supplied, so this is inference, not an assignment): an ethyl on a quaternary/sp2 carbon (1.06 t / 2.37 q), an isolated O- or N-CH2 at 4.62, a 1,1-disubstituted alkene =CH2 (5.70/6.08), and one ortho- or cis-coupled CH=CH / ArH pair (J 8.6). I did not identify the compound.

```json
{"peaks": [{"shift": 7.26, "range": [7.23, 7.30], "mult": "d", "J": [8.6], "integral": 1.0}, {"shift": 6.91, "range": [6.875, 6.945], "mult": "d", "J": [8.7], "integral": 1.0}, {"shift": 6.08, "range": [6.05, 6.112], "mult": "br s", "J": [], "integral": 1.0}, {"shift": 5.70, "range": [5.665, 5.73], "mult": "br s", "J": [], "integral": 1.0}, {"shift": 4.62, "range": [4.585, 4.66], "mult": "s", "J": [], "integral": 2.0}, {"shift": 2.37, "range": [2.315, 2.42], "mult": "q", "J": [7.4], "integral": 2.0}, {"shift": 1.06, "range": [1.015, 1.115], "mult": "t", "J": [7.4], "integral": 3.0}]}
```