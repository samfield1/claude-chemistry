## Processing

**Acquisition** (from `acqus`): 1H on a 500 MHz Bruker (SFO1 = 499.842349 MHz, BF1 = 499.84), CDCl₃, `zgcppr`, TD = 32768 (16384 complex), SW = 8012.82 Hz (16.03 ppm), GRPDLY = 67.98, NS = 32, D1 = 2 s, AQ = 2.04 s.

**Pipeline**
1. **Group-delay removal** – instead of truncating the first 68 points (which leaves a ~0.98-point residual shift → ~350° of first-order phase), I applied the exact *fractional* circular shift of 67.984 points in the time domain via FFT. The FID was essentially zero for the first 5 points and decayed to ~0.4 % of max by the end, so no truncation wiggle correction was needed.
2. **Apodization / zero-fill / FT** – 0.3 Hz exponential (lines are only ~0.8–1 Hz wide, so minimal broadening), zero-fill 16384 → 65536 (0.122 Hz/pt), complex FT.
3. **Phasing** – automatic. Autophase (ACME / peak-minima) landed in the right basin but disagreed by tens of degrees, so I refined on a 2-D grid minimising the *sub-baseline* (negative-lobe) energy with a floating polynomial baseline. Sharp minimum at **PHC0 = 81.5°, PHC1 = 181°**; final spectrum has min/max = −0.04 %, i.e. essentially no dispersive or negative character. (Note: naive "antisymmetry" phasing on single lines is unreliable here — a ½-point error in the peak centre of a 1 Hz line fakes ~80° of phase.)
4. **Baseline** – iterative σ-clipped 9th-order polynomial, then a second pass of a locally-smoothed baseline interpolated through signal-free points (~79 % of the spectrum). Residual noise σ = 1.7×10⁵ ⇒ dynamic range ≈ 9000:1.
5. **Referencing** – TMS line set to 0.000 ppm (apex by parabolic interpolation). CDCl₃ then falls at 7.2639 ppm ✓.
6. For integration I Lorentz-fitted and subtracted the two solvent lines that sit inside sample multiplets: **CDCl₃ 7.2639 (FWHM 0.87 Hz)** and **H₂O 1.580 (FWHM 6.7 Hz)**.

## Spectrum

Full plot written to **`spectrum.png`** (full trace with shaded integral regions + 6 expansion panels). Text overview:

```
   sqrt-intensity, 7.8 -> -0.3 ppm
                                                                                                   ^   ^                 
                                                                                                   |   |                 
                                                                                                   |   |                 
                                                                                                   |   |                 
                                                                                                   |^  |                 
                                                                                                   ||  |            ^    
                                                                                                   ||  |            |   TMS
                                                                                                   ||  |            |    
          ^                                                                                        ||  |            |    
          |                                                                                        ||  |            |    
          |                                                                                        ||  |            |    
         ^|                                                                        ^         ^     ||  |            |    
         ||^             ^                                                       ^ |   ^     |     ||  |            |    
         |||             |                                                  ^    | |  ^|     | ^   ||  |            |    
         |||             |                                                  |   ^|^|  || ^   | |   ||  |            |    
         |||             |                                                  |  ^||||  ||^|  ^|^|   ||  |            |    
         |||             |                                                  |  |||||  ||||  ||||  ^||  |^           |    
         |||             |                                                  |  |||||  |||| ^||||^ |||^ ||           |    
        ^|||            ^|                                                  |^ |||||  ||||^||||||^||||^||^          |    
      ^^||||^^^ ^   ^ ^^|| ^^^^^  ^           ^ ^           ^^ ^      ^ ^^^^||^|||||^^||||||||||||||||||||^^      ^^|^^  
   ^^^|||||||||^|^^^|^||||^|||||^^|^^^^^^^^^^^|^|^^^^^^^^^^^||^|^^^^^^|^||||||||||||||||||||||||||||||||||||^^^^^^|||||^^
              +              +             +              +             +              +              +             +    
              7              6             5              4             3              2              1             0    
```

## Peak table

Integrals normalised so the clean, baseline-resolved quartet at 2.746 = 1.00 H. Total integrated intensity = **30.9 H**.

| δ (ppm) | range (ppm) | mult. | J (Hz) | integral |
|---|---|---|---|---|
| 7.366 | 7.425–7.340 | m (app. t) | 1.6 | 0.66 |
| 7.237 | 7.252–7.210 | m (br) | – | 0.59 |
| 6.278 | 6.340–6.255 | m (br) | – | 0.73 |
| 2.746 | 2.800–2.690 | q | 6.7 | 1.00 |
| 2.539 | 2.598–2.493 | m | – | 1.08 |
| 2.438 | 2.493–2.363 | m (incl. dd) | 13.8, 3.6 | 2.24 |
| 2.302 | 2.363–2.229 | t (dd, Jₐ≈J_b) | 13.8 | 1.16 |
| 2.024 | 2.074–1.998 | dd | 14.0, 3.6 | 1.08 |
| 1.967 | 1.998–1.917 | m | – | 1.01 |
| 1.872 | 1.917–1.817 | m | – | 1.12 |
| 1.785 | 1.817–1.740 | m | – | 0.09 |
| 1.621 | 1.740–1.525 | m | – | 2.19 |
| 1.461 | 1.525–1.410 | m | – | 2.69 |
| 1.388 | 1.410–1.357 | m | – | 0.09 |
| 1.322 | 1.357–1.297 | m | – | 0.10 |
| 1.234 | 1.297–1.215 | m | – | 0.57 |
| 1.189 | 1.215–1.165 | s | – | 3.75 |
| 1.156 | 1.165–1.145 | m | – | 0.15 |
| 1.121 | 1.145–1.095 | d | 6.6 | 3.17 |
| 1.053 | 1.095–0.990 | m | – | 0.35 |
| 0.961 | 0.990–0.935 | m | – | 0.10 |
| 0.904 | 0.935–0.892 | s | – | 3.30 |
| 0.880 | 0.892–0.855 | s | – | 3.27 |
| 0.804 | 0.855–0.684 | m | – | 0.41 |

Not in the table (removed/excluded): **CDCl₃ 7.264 (s)**, **H₂O 1.580 (br s)**, **TMS 0.000 (s)**, plus the spectral-edge roll-off beyond ±12.6 / −3.3 ppm.

**Reading of the data:** a β-(3-furyl) group (7.366 / 7.237 / 6.278, 1 H each), four methyls — three singlets (1.189, 0.904, 0.880) and one doublet (1.121, J = 6.6) whose partner methine is the clean quartet at 2.746 (J = 6.7, so that CH has no other H neighbours) — and ~14 H of CH/CH₂ between 1.2 and 2.6 ppm. Nothing between 2.8 and 6.2 ppm, i.e. no O–CH, OCH₃ or isolated olefinic H. Consistent with a furanoterpenoid (~C₂₀, 30–31 H).

**Caveats worth knowing:** (i) the three furan protons integrate 0.59–0.73 instead of 1.00 — they are 1 H each, but with D1 + AQ ≈ 4 s they are partially saturated relative to the fast-relaxing methyls (and they are the broadest lines, 3.3 Hz, so some wing intensity is absorbed by the baseline); the spectrum is not quantitative for slow-relaxing protons. (ii) 1.189 reads 3.75 because the methyl singlet sits on an overlapping CH₂ multiplet; a Lorentz fit gives 2.9–3.0 H. (iii) 1.62, 1.46, 2.44, 2.54 are heavily overlapped envelopes — "m" is the honest answer; the J values I quote there come from sub-patterns I could resolve, and a 2-D set (COSY/HSQC) would be needed to split them properly.

```json
{"peaks": [{"shift": 7.366, "range": [7.34, 7.425], "mult": "m", "J": [1.6], "integral": 0.66}, {"shift": 7.237, "range": [7.21, 7.252], "mult": "m", "J": [], "integral": 0.59}, {"shift": 6.278, "range": [6.255, 6.34], "mult": "m", "J": [], "integral": 0.73}, {"shift": 2.746, "range": [2.69, 2.8], "mult": "q", "J": [6.7], "integral": 1.0}, {"shift": 2.539, "range": [2.493, 2.598], "mult": "m", "J": [], "integral": 1.08}, {"shift": 2.438, "range": [2.363, 2.493], "mult": "m", "J": [13.8, 3.6], "integral": 2.24}, {"shift": 2.302, "range": [2.229, 2.363], "mult": "t", "J": [13.8], "integral": 1.16}, {"shift": 2.024, "range": [1.998, 2.074], "mult": "dd", "J": [14.0, 3.6], "integral": 1.08}, {"shift": 1.967, "range": [1.917, 1.998], "mult": "m", "J": [], "integral": 1.01}, {"shift": 1.872, "range": [1.817, 1.917], "mult": "m", "J": [], "integral": 1.12}, {"shift": 1.785, "range": [1.74, 1.817], "mult": "m", "J": [], "integral": 0.09}, {"shift": 1.621, "range": [1.525, 1.74], "mult": "m", "J": [], "integral": 2.19}, {"shift": 1.461, "range": [1.41, 1.525], "mult": "m", "J": [], "integral": 2.69}, {"shift": 1.388, "range": [1.357, 1.41], "mult": "m", "J": [], "integral": 0.09}, {"shift": 1.322, "range": [1.297, 1.357], "mult": "m", "J": [], "integral": 0.1}, {"shift": 1.234, "range": [1.215, 1.297], "mult": "m", "J": [], "integral": 0.57}, {"shift": 1.189, "range": [1.165, 1.215], "mult": "s", "J": [], "integral": 3.75}, {"shift": 1.156, "range": [1.145, 1.165], "mult": "m", "J": [], "integral": 0.15}, {"shift": 1.121, "range": [1.095, 1.145], "mult": "d", "J": [6.6], "integral": 3.17}, {"shift": 1.053, "range": [0.99, 1.095], "mult": "m", "J": [], "integral": 0.35}, {"shift": 0.961, "range": [0.935, 0.99], "mult": "m", "J": [], "integral": 0.1}, {"shift": 0.904, "range": [0.892, 0.935], "mult": "s", "J": [], "integral": 3.3}, {"shift": 0.88, "range": [0.855, 0.892], "mult": "s", "J": [], "integral": 3.27}, {"shift": 0.804, "range": [0.684, 0.855], "mult": "m", "J": [], "integral": 0.41}]}
```