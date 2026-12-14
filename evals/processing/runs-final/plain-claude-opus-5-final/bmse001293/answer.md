## Processing

**Raw data:** `./bmse001293/1H` — Bruker, 500 MHz (SFO1 = 499.8423 MHz), CDCl₃, TD = 32768 (16384 complex pts), SW = 8012.8 Hz (16.03 ppm), NS = 32, pulprog `zgcppr`, D1 = 2 s, GRPDLY = 67.98.

Pipeline actually applied:

1. **Read FID** (int32, BYTORDA = 0, NC scaling) → 16384 complex points.
2. **Digital-filter / group-delay removal** — exact (non-truncated) frequency-domain shift of 67.98 pts (`remove_digital_filter`).
3. **Apodization** 0.5 Hz exponential (natural LW ≈ 1 Hz, so negligible broadening), **zero-fill** 16k → 64k (0.122 Hz/pt), first point halved, **FT**, reversed.
4. **Phasing** — instead of blind autophase (ACME gave a poor fit), I fitted complex Lorentzians to 7 isolated lines spread over the spectrum, took each line's phase, and least-squares-fitted phase vs. frequency: **PH0 = +78.0°, PH1 = +193.2°** (residuals < 2° over the whole sweep → no residual dispersion).
5. **Baseline** — peak regions masked (6σ + 300-pt dilation, 58 % of points left as baseline), 9th-order Chebyshev fit to the signal-free points, subtracted. Residual baseline ≈ ±5·10⁻⁵ of the tallest peak; noise σ gives S/N ≈ 1.5·10⁵ on the 3.573 line.
6. **Referencing** — TMS line set to 0.000 ppm (CHCl₃ then falls at 7.271, i.e. 0.011 ppm from its nominal 7.26 — fine).
7. Peak picking (`find_peaks`, >1 % of local max), multiplet analysis by constrained multi-Lorentzian fitting (free vs. 1:2:1 vs. 1:1:1:1 vs. 1:3:3:1 models), integration by summation over the regions below.

**Spectrum saved to `spectrum.png`** (full view with shaded integral regions + 8 zoom panels). Text preview:

```
                                                        |                                               
                                                    ^   |               ^                               
                                                    |   |               |                               
                                                    |   |               |     ^                         
                                                    |   |               |     |                  ^      
            ^  ^                                   ^|   |           ^   |     |                  |      
            |  |                                   ||   |           |^  |     |                  |      
            |  |                                   ||   |           ||  |^    |                  |      
            | ^|                                   ||   |           ||  ||   ^|                  |      
            | ||                                  ^||^ ^|^^         || ^||^  ||^  ^^            ^|      
         ^^^|^||^^                                ||||^||||^ ^     ^||^||||^^|||^^||^^^^^^     ^||^     
^^^^^^^^^|||||||||^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^||||||||||^|^^^^^|||||||||||||||||||||||^^^^^||||^^^^^
      8           7          6          5           4          3          2          1           0   ppm
```

## Peak table

Integrals normalised so that the 3.573 ppm singlet = 3.00 H (this makes the whole set come out at 20 H).

| δ (ppm) | region integrated (ppm) | mult. | J (Hz) | integral (H) | LW (Hz) | note |
|---|---|---|---|---|---|---|
| 7.510 | 7.46 – 7.57 | s | – | 0.76 (≈1) | 1.9 | slightly broad (NH or Ar‑H with unresolved long‑range J) |
| 4.014 | 3.994 – 4.080 | t | 7.0 | 2.36 (≈2) | 3.5 (per line) | O/N–CH₂; lines broadened by unresolved further coupling |
| 3.987 | 3.940 – 3.994 | s | – | 2.90 (≈3) | 1.5 | CH₃ (sits 14 Hz from the t, region split at 3.994) |
| 3.573 | 3.530 – 3.630 | s | – | 3.00 (ref) | 1.2 | CH₃ |
| 2.506 | 2.440 – 2.570 | t | 6.9 | 2.16 (≈2) | 3.3 (per line) | CH₂ |
| 2.147 | 2.090 – 2.210 | s | – | 2.68 (≈3) | 1.4 | CH₃ |
| 1.690 | 1.620 – 1.770 | m | – | 5.86 (≈6) | – | unresolved envelope (≥5 lines: 1.687, 1.693, 1.700, 1.710, 1.721) |
| 7.271 | 7.235 – 7.310 | s | – | 0.43 | 1.0 | **CHCl₃** (solvent) |
| 0.000 | −0.030 – 0.030 | s | – | 0.77 | 1.0 | **TMS** (reference) |

Caveats worth knowing: (i) the recycle time is short (D1 = 2 s + AQ = 2 s), so integrals are mildly saturation-biased — the 7.510 ppm H reads 0.76 instead of 1.0, which is typical for a slowly relaxing single aromatic/NH proton; (ii) the 4.01 and 2.51 "triplets" have 3–3.5 Hz lines vs. 1.0–1.5 Hz for the true singlets, i.e. they are ~triplets (J ≈ 7 Hz) with additional unresolved coupling — a 1:1:1:1 or 1:3:3:1 model fits much worse (rms 11 % vs. 3 %); (iii) several trace signals (3.46, 3.75, 3.88, 2.05, 1.29, 0.90 ppm, each < 1 % of the main peaks, ~0.05–0.08 H) are impurities/residual solvents and are not tabulated.

```json
{"peaks": [{"shift": 7.510, "range": [7.46, 7.57], "mult": "s", "J": [], "integral": 0.76}, {"shift": 4.014, "range": [3.9945, 4.080], "mult": "t", "J": [7.0], "integral": 2.36}, {"shift": 3.987, "range": [3.940, 3.9945], "mult": "s", "J": [], "integral": 2.90}, {"shift": 3.573, "range": [3.530, 3.630], "mult": "s", "J": [], "integral": 3.00}, {"shift": 2.506, "range": [2.440, 2.570], "mult": "t", "J": [6.9], "integral": 2.16}, {"shift": 2.147, "range": [2.090, 2.210], "mult": "s", "J": [], "integral": 2.68}, {"shift": 1.690, "range": [1.620, 1.770], "mult": "m", "J": [], "integral": 5.86}, {"shift": 7.271, "range": [7.235, 7.310], "mult": "s", "J": [], "integral": 0.43}, {"shift": 0.000, "range": [-0.030, 0.030], "mult": "s", "J": [], "integral": 0.77}]}
```