## Processing

| step | what I did |
|---|---|
| read | `ng.bruker.read` → 16 384 complex pts, TD 32768, SW 8012.82 Hz, SFO1 499.8424 MHz, CD₃OD, `zgcppr`, NS 8 |
| digital filter | removed the Bruker group delay **exactly** in the frequency domain (GRPDLY = 67.984 pts → linear phase ramp), instead of truncating whole points — this is what leaves a clean, almost-flat first-order phase |
| window | exponential, LB = 0.3 Hz (lines are ~1.8–1.9 Hz wide, so this is gentle) |
| zero-fill / FT | 16 k → 64 k complex, first point halved, `fft` + reverse |
| phase | PH0 = **+81.4°**, PH1 = **+174.6°** (ramp referenced to left edge). Fitted from the peak-top phases of the four strongest narrow lines, then refined by fitting absorption+dispersion to the TMS, 7.35 and 3.31 lines (residual dispersion now < 3°) |
| baseline | peak regions masked (5σ on a smoothed trace, dilated), binned medians of the signal-free points fitted with a smoothing spline, subtracted. Flat to ±4·10⁻⁴ of full height |
| referencing | TMS line set to 0.0000 ppm (SR = −0.0158 ppm). Sanity check: residual CD₃OD then falls at **3.314 ppm** (lit. 3.31) ✔ |
| S/N | ≈ 7900 on the 7.35 line |

Plot written to **`spectrum.png`** (full spectrum + 4 insets). Text rendering:

```
full spectrum, x20 vertical zoom
       #          ## #             ##                  #                       #              #
       #          ## #             ##                  #                       #              #
       #          ## #             ##                  #                       #              #
       #          ## #             ##                 ##                      ##              #
       #          ## #             ##                 ##                      ###             #
       #          ## #             ##                 ##                      ###  #          #
       ##         ## #         #   ##              #  ###        # # ##   ##  ###  #          #
     # ###   ##   ## ###       #   #####           #  ###    #   ###### #### ######## #       ##
####################################################################################################
8.0--------------------------------------------ppm----------------------------------------------0.5
     7.35        6.39 6.19      HDO 4.94        CD3OD 3.31    EtOH/lipid 1.3-1.2   TMS 0.00

6.46 ───────────────── 6.13   (the two meta-coupled doublets, J = 2.0 Hz)
                  ##                                                     #
                  ##                                                     ###
                 ###                                                     ###
                 ####                                                   ####
                 #####                                                  #####
                #######                                                ########
##########################################################################################
```

## Peak table

Integrals normalised so the two 1-proton doublets = 1.00 H. Multiplicities/J from a Lorentzian deconvolution of each multiplet (and cross-checked on a resolution-enhanced, Lorentz→Gauss transform of the same FID).

| δ (ppm) | range (ppm) | mult | J (Hz) | integral | note |
|---|---|---|---|---|---|
| 7.348 | 7.300–7.400 | s | – | 2.25 | sharp singlet, FWHM 1.91 Hz → 2 equivalent ArH |
| 6.391 | 6.348–6.432 | d | 2.0 | 1.00 | meta-coupled pair with 6.188 |
| 6.188 | 6.146–6.230 | d | 2.0 | 1.00 | |
| 4.944 | 4.840–5.060 | br s | – | 2.25 | HDO / exchangeable OH |
| 3.604 | 3.565–3.645 | q | 7.0 | 0.05 | ethanol CH₂ (trace) |
| 3.314 | 3.240–3.390 | m (unres. quintet) | ~1.7 | 1.59 | residual CHD₂OD |
| 1.317 | 1.298–1.372 | m (br) | – | 0.48 | aliphatic impurity (grease/lipid CH₂) |
| 1.270 | 1.238–1.298 | m (br) | – | 0.59 | aliphatic impurity (CH₂)ₙ |
| 1.181 | 1.156–1.207 | t | 7.0 | 0.13 | ethanol CH₃ (trace) |
| 0.894 | 0.860–0.932 | m | ~7 | 0.17 | chain CH₃ of the aliphatic impurity |
| 0.000 | −0.045–0.045 | s | – | 0.95 | TMS reference (12 H, internal std) |

Trace lines (<0.5 % height, not integrated): 7.53, 7.20, 6.89, 6.76, 6.04, 5.35, 4.68, 3.24, 2.78, 2.48, 2.29, 2.08, 1.80, 1.67, 1.62 ppm.

**Interpretation:** the solute pattern — 2 H singlet at 7.35 plus two 1 H doublets at 6.39 and 6.19 with J = 2.0 Hz (classic 5,7-dioxygenated A-ring *meta* coupling, H-8/H-6) and nothing in the aliphatic region — is that of a flavonol with a symmetric 3′,4′,5′-trisubstituted B-ring, i.e. **myricetin in CD₃OD** (4 observable CH; the OH protons are exchanged). The 2.25 vs 2.00 for the 7.35 singlet is the integration error you get from its Lorentzian tails riding on the broad hump at 7.2–7.3.

```json
{"peaks": [{"shift": 7.348, "range": [7.300, 7.400], "mult": "s", "J": [], "integral": 2.25}, {"shift": 6.391, "range": [6.348, 6.432], "mult": "d", "J": [2.0], "integral": 1.0}, {"shift": 6.188, "range": [6.146, 6.230], "mult": "d", "J": [2.0], "integral": 1.0}, {"shift": 4.944, "range": [4.840, 5.060], "mult": "br s", "J": [], "integral": 2.25}, {"shift": 3.604, "range": [3.565, 3.645], "mult": "q", "J": [7.0], "integral": 0.05}, {"shift": 3.314, "range": [3.240, 3.390], "mult": "m", "J": [], "integral": 1.59}, {"shift": 1.317, "range": [1.298, 1.372], "mult": "m", "J": [], "integral": 0.48}, {"shift": 1.270, "range": [1.238, 1.298], "mult": "m", "J": [], "integral": 0.59}, {"shift": 1.181, "range": [1.156, 1.207], "mult": "t", "J": [7.0], "integral": 0.13}, {"shift": 0.894, "range": [0.860, 0.932], "mult": "m", "J": [], "integral": 0.17}, {"shift": 0.0, "range": [-0.045, 0.045], "mult": "s", "J": [], "integral": 0.95}]}
```