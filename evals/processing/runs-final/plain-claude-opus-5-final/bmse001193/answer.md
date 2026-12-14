## Processing (what I did)

**Raw data** `./bmse001193/1H` — Bruker `zgcppr`, ¹H at 499.842 MHz, TD = 32768 (16384 complex), SW = 8012.8 Hz (16.03 ppm), NS = 16, solvent MeOD, GRPDLY = 67.98.

| step | setting |
|---|---|
| digital filter | group delay (67.98 pts) removed before FT |
| apodisation | exponential, LB = 0.3 Hz |
| zero-fill | 16 k → 64 k (0.122 Hz/pt) |
| FT | + spectrum reversal |
| phase | PH0 = −83.6°, PH1 = −217.5° (from a linear fit of the complex-integral phase of 6 isolated lines; residual dispersive lobes < 2 % of peak height) |
| baseline | 64-pt block-median → median filter → smoothing-spline subtraction (flat to ≲0.1 % of the tallest line) |
| referencing | TMS singlet set to 0.000 ppm (SR = −12.3 Hz). Check: residual CD₃OD quintet lands at 3.305 ppm (lit. 3.31) |
| noise / SNR | σ ≈ 3.9 × 10⁴ → SNR ≈ 2.8 × 10⁴ on the tallest line |

Spectrum saved as **`spectrum.png`** (full spectrum + expansions, integrated regions shaded). Quick inline preview (max-intensity, cube-root scale):

```
                                                              ^|^                              
                                           ^                  |||                              
                                           |                  |||                              
                                           |            ^     |||                        ^^    
                            ^              |^           |     |||                        ||    
                  ^         |      ^       ||           |     |||      ^^                ||    
       ^          |     ^   |      |       ||          ^|     |||      ||                ||    
       |          |    ^|^  |      |       ||          ||     |||      ||                ||    
       |          |    |||  |      |       ||          ||     |||      ||                ||    
       |         ^|    |||  |      |       ||          ||     |||^     ||                ||    
      ^|         ||    |||  |      |^      ||          ||    ^||||     ||^              ^||^   
     ^|| ^      |||^   ||||||| ^  ^|||^   ||||         ||    |||||     |||              ||||   
-----------------------------------------------------------------------------------------------
     10        9         8         7         6         5         4         3         2         1        0  ppm
```

The pattern is **berberine in CD₃OD** (methylenedioxy 2H singlet at 6.10 with ¹J_CH = 176 Hz, two ArOCH₃, an isolated –CH₂CH₂– at 4.92/3.25, iminium H-8 at 9.77).

## Peak table

Integrals normalised so that the mean of the six one-proton aromatic signals = 1.00 (total = 17.3 of the expected 18 H).

| δ (ppm) | region (ppm) | mult. | J (Hz) | integral | assignment |
|---|---|---|---|---|---|
| 9.769 | 9.71–9.83 | s | – | 1.06 | H-8 (iminium CH) |
| 8.690 | 8.63–8.75 | s | – | 1.01 | H-13 |
| 8.107 | 8.06–8.16 | d | 9.2 | 0.98 | H-12 ⎫ AB pair, |
| 7.991 | 7.94–8.04 | d | 9.1 | 0.98 | H-11 ⎭ clear roofing |
| 7.645 | 7.59–7.70 | s | – | 1.07 | H-1 |
| 6.957 | 6.90–7.01 | s | – | 0.88 | H-4 |
| 6.101 | 6.04–6.16 | s | – | 2.11 | O–CH₂–O (¹J_CH = 176 Hz) |
| 4.925 | 4.90–4.96 | t (app., AA′BB′) | 6.4 | 1.75\* | H-6 (N⁺CH₂) |
| 4.200 | 4.145–4.255 | s | – | 2.44 | 9-OCH₃ (¹J_CH = 144 Hz) |
| 4.101 | 4.046–4.156 | s | – | 2.92 | 10-OCH₃ (¹J_CH = 140 Hz) |
| 3.253 | 3.205–3.300 | t (app., AA′BB′) | 6.4 | 2.08 | H-5 (ArCH₂) |

\*H-6 sits on the HDO line (4.895); value from a 4-Lorentzian deconvolution (raw window sum would be 2.44).

Not analytes: HDO 4.895 (br s, 0.63), CD₃OD 3.305 (quint, J = 1.6 Hz, 1.20), TMS 0.000 (s, 0.90 ≈ 12 H).

**Caveats:** d1 = 2 s with aq = 2.0 s (≈4 s recycle) → integrals carry ~±10 % T₁ bias; that is why the two chemically equivalent OCH₃ groups come out as 2.44 and 2.92 H rather than 3.00 each, and the apparent triplets show second-order (AA′BB′) intensities rather than clean 1:2:1. A family of weak lines at 1–4 % (9.73, 8.81, 8.77, 8.52, 8.02, 7.83, 7.48, 7.12, 7.05, 6.85, 6.79, 4.02–3.93) is a minor related alkaloid/impurity plus ¹³C satellites (symmetric pairs at ±88, ±72, ±70 and ±59 Hz confirmed).

```json
{"peaks": [
  {"shift": 9.769, "range": [9.71, 9.83], "mult": "s", "J": [], "integral": 1.06},
  {"shift": 8.690, "range": [8.63, 8.75], "mult": "s", "J": [], "integral": 1.01},
  {"shift": 8.107, "range": [8.06, 8.16], "mult": "d", "J": [9.2], "integral": 0.98},
  {"shift": 7.991, "range": [7.94, 8.04], "mult": "d", "J": [9.1], "integral": 0.98},
  {"shift": 7.645, "range": [7.59, 7.70], "mult": "s", "J": [], "integral": 1.07},
  {"shift": 6.957, "range": [6.90, 7.01], "mult": "s", "J": [], "integral": 0.88},
  {"shift": 6.101, "range": [6.04, 6.16], "mult": "s", "J": [], "integral": 2.11},
  {"shift": 4.925, "range": [4.90, 4.96], "mult": "t", "J": [6.4], "integral": 1.75},
  {"shift": 4.200, "range": [4.145, 4.255], "mult": "s", "J": [], "integral": 2.44},
  {"shift": 4.101, "range": [4.046, 4.156], "mult": "s", "J": [], "integral": 2.92},
  {"shift": 3.253, "range": [3.205, 3.300], "mult": "t", "J": [6.4], "integral": 2.08}
]}
```