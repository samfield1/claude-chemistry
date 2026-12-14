**Spectrum** (500 MHz, CDCl₃; FT with Advised Processing, auto phase ph0 0.8/ph1 0.1, Whittaker auto baseline, referenced on the CDCl₃ singlet at 7.260 ppm — confirmed by its ¹³C satellites, ±104.5 Hz):

![plot] /home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-183402/spectrum.png

Reference note: there is a sharp singlet at −0.014 ppm (TMS/grease). The satellite-confirmed solvent line already puts the axis right, so I did **not** shift to the 0.00 reading; the residual −0.014 is within normal lineshape/referencing error.

**Peak table** (integrals normalised to the vinylic CH at 6.74 = 1.00 H; no structure was supplied, so these are relative)

| δ (ppm) | range | mult | J (Hz) | integral |
|---|---|---|---|---|
| 6.74 | 6.77–6.69 | m (br, allylically coupled) | ~5.7, 2.9, 1.5 | 1.0 |
| 4.79 | 4.82–4.76 | br s (p, allylic) | 1.6 | 0.7 |
| 4.75 | 4.76–4.73 | br s | – | 0.4 |
| 2.67 | 2.73–2.61 | ddd | 14.4, 10.7, 4.1 | 1.0 |
| 2.57 | 2.61–2.51 | dd (br) | 16.0, 3.7 | 1.2 |
| 2.43 | 2.48–2.38 | ddd (br) | 18.3, 6.0, 4.5 | 1.3 |
| 2.29 | 2.38–2.21 | m | – | 2.5 |
| 1.76 | 1.81–1.70 | br s (2 × allylic CH₃ overlapped) | – | 6.9 |

Touch-ups I made to Mnova's automatic output: merged its 1.694 sliver into the 1.76 methyl envelope; kept 4.79/4.75 as the two lines of an isopropenyl =CH₂ (together ~1.1 of the normalised scale, i.e. 2H on a 14H-molecule scale); relabelled the "ddq"/"dddt"/"p" fits as broad allylic multiplets, since those extra small J's are allylic couplings, not resolvable splittings a chemist would quote. The −0.01 ppm singlet is TMS/grease and is excluded.

Verified: 1→ processing and referencing are from Mnova. Inferred: the pattern (one β-vinylic H ~6.74, isopropenyl =CH₂ at 4.75/4.79, two allylic methyls ~1.75, five ring H between 2.2 and 2.7, total 14 H) is that of carvone. I did not confirm this against a structure you gave me.

```json
{"peaks": [
 {"shift": 6.74, "range": [6.69, 6.77], "mult": "m", "J": [5.7, 2.9, 1.5], "integral": 1.0},
 {"shift": 4.79, "range": [4.76, 4.82], "mult": "br s", "J": [1.6], "integral": 0.7},
 {"shift": 4.75, "range": [4.73, 4.76], "mult": "br s", "J": [], "integral": 0.4},
 {"shift": 2.67, "range": [2.61, 2.73], "mult": "ddd", "J": [14.4, 10.7, 4.1], "integral": 1.0},
 {"shift": 2.57, "range": [2.51, 2.61], "mult": "dd", "J": [16.0, 3.7], "integral": 1.2},
 {"shift": 2.43, "range": [2.38, 2.48], "mult": "ddd", "J": [18.3, 6.0, 4.5], "integral": 1.3},
 {"shift": 2.29, "range": [2.21, 2.38], "mult": "m", "J": [], "integral": 2.5},
 {"shift": 1.76, "range": [1.70, 1.81], "mult": "br s", "J": [], "integral": 6.9}
]}
```