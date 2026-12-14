## Processing

| step | what I did |
|---|---|
| read | Bruker `fid`, TD = 19478 (9739 complex), SW = 6493.5 Hz (12.99 ppm), SFO1 = 499.8423 MHz, NS = 16, `zgcppr` (water presat), D₂O, 298 K |
| group delay | DSP group delay GRPDLY = 67.986 corrected **in the frequency domain** (exact fractional shift) rather than by point-chopping – this is what makes the phase ramp linear |
| window / ZF | exponential, LB = 0.5 Hz; zero-fill to 128 k; FT, reverse |
| phase | PH0 = +80.9°, PH1 = +129.3°. Obtained by fitting the *local* phase of 7 isolated multiplets vs. frequency (residuals < 3°, i.e. truly linear) and refining by minimising the negative-lobe area → ✔ flat, pure-absorption lines |
| baseline | signal regions masked (incl. the presat hole 4.4–5.3 ppm), broad median+boxcar baseline subtracted; residual baseline = 0.0 ± 1σ of noise in blank windows |
| reference | sharp isolated singlet at the high-field end set to 0.00 ppm (internal DSS/TSP) → global shift +0.148 ppm from the lock-based axis. Water is fully presaturated (no residual HDO line, so it can't be used as reference) |

Spectrum (saved as **`spectrum.png`** – full spectrum with shaded integral regions + 7 zoomed multiplet insets). Text preview:

```
                                                                ^
                                                                |
                                                                |          3.759 (NCH3)
                                                                |
                                                                |      ^
                    ^                                           |      |
     ^              |                                           |      |      ^
     |              |                                 ^         |      | ^    |
     |              |                                 |        ^|     ^| ||  |||
     |^             |                                 |       ^|| ^  ^|||||  |||                                 ^|
  ^^ ||^^^       ^^^|^^^      ^                     ^^|^^ ^  ^|||^|  ||||||^^|||^^    ^ ^^^^     ^^      ^^     ^||
^^||^|||||^^^^^^^|||||||^^^^^^|^^^^^^^^^^^^^^^^^^^^^|||||^|^^||||||^^|||||||||||||^^^^|^||||^^^^^||^^^^^^||^^^^^|||^^^
--------+------------+------------+-------------+------------+------------+-------------+------------+------------+---
       8             7            6            5            4             3            2            1             0  ppm
    8.164         7.057                                4.484        3.21/3.03     2.678                        0.00(ref)
```

## Peaks, multiplicities, couplings, integrals

Integrals are area-normalised to 12 H total (window-independent to ±0.01 H); *J* from line spacings refined by Lorentzian multiplet fits.

| δ (ppm) | region (ppm) | mult. | J (Hz) | integral | ≈ H | assignment (consistent with anserine, β‑alanyl‑N‑methyl‑L‑histidine) |
|---|---|---|---|---|---|---|
| 8.164 | 8.10–8.23 | s (br, fwhm 4.0 Hz) | – (unresolved ⁴J ≈ 1.3) | 0.84 | 1 | imidazole H‑2 |
| 7.057 | 7.00–7.12 | s (br, fwhm 4.1 Hz) | – (unresolved ⁴J ≈ 1.3) | 0.94 | 1 | imidazole H‑5 |
| 4.484 | 4.44–4.54 | dd | 8.9, 5.0 | 0.79 | 1 | α‑CH (sits in the presat shoulder → low) |
| 3.759 | 3.735–3.79 | s | – (¹J(C,H) = 142.3 from ¹³C satellites at 3.900/3.615) | 2.96 | 3 | N–CH₃ |
| 3.21 | 3.175–3.255 | m (overlapping dd + t) | 15.7, 5.1 (dd, 1H); ≈6.7 (t, 2H) | 3.28 | 3 | β‑CH₂ (one H) + N–CH₂ of β‑alanyl |
| 3.027 | 2.985–3.07 | dd | 15.7, 9.1 | 1.08 | 1 | β‑CH₂ (other H) |
| 2.678 | 2.595–2.755 | m (AA′BB′, 9 lines, t‑like) | ≈6.7 (apparent) | 2.11 | 2 | CH₂–CO of β‑alanyl |

Notes
- Geminal 15.7 Hz and vicinal 8.9/5.0 Hz are fully self-consistent between the α‑CH dd and the two β‑CH₂ dd's; the 3.18–3.26 ppm window is a genuine overlap (1H dd + 2H triplet) so it is reported as one integral region.
- H‑2/H‑5 (0.84/0.94 H) and α‑CH (0.79 H) are slightly under-integrated – expected here: d1 = 2 s with aq = 1.5 s (slow-relaxing aromatic CH) and water presaturation bleeding onto the 4.48 ppm multiplet. Peak *areas* are otherwise reliable (SNR > 10⁴).
- Also present: internal reference singlet at 0.00 ppm, and ~1 % impurity lines at 3.713/3.723/3.734 and 3.164 ppm (not integrated).

```json
{"peaks": [{"shift": 8.164, "range": [8.10, 8.23], "mult": "s", "J": [], "integral": 0.84}, {"shift": 7.057, "range": [6.995, 7.12], "mult": "s", "J": [], "integral": 0.94}, {"shift": 4.484, "range": [4.44, 4.535], "mult": "dd", "J": [8.9, 5.0], "integral": 0.79}, {"shift": 3.759, "range": [3.735, 3.79], "mult": "s", "J": [], "integral": 2.96}, {"shift": 3.21, "range": [3.175, 3.255], "mult": "m", "J": [15.7, 6.7, 5.1], "integral": 3.28}, {"shift": 3.027, "range": [2.985, 3.07], "mult": "dd", "J": [15.7, 9.1], "integral": 1.08}, {"shift": 2.678, "range": [2.595, 2.755], "mult": "m", "J": [6.7], "integral": 2.11}]}
```