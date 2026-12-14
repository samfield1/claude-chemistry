## Processing

| step | what I did |
|---|---|
| read | Bruker `fid` + `acqus`: TD 32768 (16384 complex), SW 7002.8 Hz (14.01 ppm), SFO1 499.84235 MHz, NS 4, `zgpr`, AQ 2.34 s |
| digital filter | removed Bruker DSP group delay (DECIM 24 / DSPFVS 12) |
| window / ZF / FT | EM, LB = 0.3 Hz; first point ×0.5; zero‑fill 16 k → 64 k; FT, reverse |
| phase | PH0 = −90.2°, PH1 = −49.3°. Determined by fitting the local absorption‑phase of 8 isolated multiplets vs. index — the local phases were perfectly linear (−95.5° at 10.2 ppm → −127° at 1.24 ppm), residual dispersion < 1e‑5 |
| baseline | signal regions masked (6σ + dilation), Whittaker/penalised‑LSQ smooth baseline fitted through signal‑free points only (unbiased, unlike asymmetric‑LSQ). Residual baseline medians now ≈ 0 ± 30 in blank windows; noise σ = 710 (S/N ≈ 3500 for the tallest line) |
| referencing | a sharp 1.9 Hz singlet sits at 0.0034 ppm (TMS) → axis shifted by −0.0034 ppm; this also puts the solvent quintet at 2.504 and HDO at 3.339 ✔ |

Spectrum saved as **`spectrum.png`** (full view + expansions of each multiplet). Inline overview (√‑scaled intensity):

```
                                                                             #                                        
                                                                             #                                        
                                  #                                          #                                        
        #                         #       #                                  #
        #     #                   #       #                                  #
        #     #                   #       # #                                #
        #     #                   #       ###                                ##       #            #
       ##     #                  ###     ####                                ##       #            #
######################################################################################################################
|---------|---------|---------|---------|---------|---------|---------|---------|---------|---------|---------|-------
11        10        9         8         7         6         5         4         3         2         1         0  ppm
```

**Note on the sample:** `acqus` says `SOLVENT=D2O`, but the data say otherwise — a 1:2:3:2:1 quintet at 2.504 (J = 1.84 Hz, residual DMSO‑d5), HDO at 3.339, TMS at 0.000, and an exchangeable 1 H singlet at 10.20 ppm. This is a **DMSO‑d6** sample. The six analyte multiplets sum to **8.04 H**, and the pattern (CHO d 7.9 / trans‑CH=CH 15.8 / AA′BB′ 8.4) is **4‑hydroxycinnamaldehyde (p‑coumaraldehyde, C9H8O2, 8 H)**.

## Peak table

Integrals are region sums, normalised to the CHO doublet = 1.00 H.

| δ (ppm) | region (ppm) | mult. | J (Hz) | integral (H) | assignment |
|---|---|---|---|---|---|
| 10.198 | 10.13–10.27 | s | – | 1.01 | Ar–O**H** |
| 9.584 | 9.52–9.66 | d | 7.9 | 1.00 | C**H**O |
| 7.621 | 7.53–7.70 * | d | 15.7 | 1.05 | ArC**H**= |
| 7.601 | 7.53–7.70 * | d | 8.4 | 1.94 | H‑2′,6′ |
| 6.844 | 6.775–6.915 | d | 8.3 | 1.98 | H‑3′,5′ |
| 6.660 | 6.595–6.735 | dd | 15.8, 7.9 | 1.07 | =C**H**–CHO |
| 3.339 | 3.26–3.43 | s | – | 1.62 | H2O (solvent) |
| 2.508 | 2.45–2.56 | quint | 1.8 | 0.26 | DMSO‑d5 |
| 1.236 | 1.185–1.295 | s | – | 0.15 | impurity |

\* The 7.53–7.70 window contains two overlapping doublets; the raw window integrates to 3.56 H, which Lorentzian deconvolution resolves into 1.05 H (d, 15.7) + 1.94 H (d, 8.4) + ~0.58 H of a broad (9 Hz) unresolved hump. A similar small broad component (~0.4 H, 28 Hz) underlies the 6.66 multiplet, which is why that window reads 1.07 rather than 1.00.

Trace signals (0.005–0.016 H each, not in the table): 9.755 (s), 7.760 (d), 7.444, 7.005, 3.513, 2.287, 0.851 — the 9.755/7.76/7.00 set is consistent with ~1 % 4‑hydroxybenzaldehyde; 0.003 ppm is TMS.

```json
{"peaks": [
  {"shift": 10.198, "range": [10.13, 10.27], "mult": "s", "J": [], "integral": 1.01},
  {"shift": 9.584, "range": [9.52, 9.66], "mult": "d", "J": [7.9], "integral": 1.00},
  {"shift": 7.621, "range": [7.53, 7.70], "mult": "d", "J": [15.7], "integral": 1.05},
  {"shift": 7.601, "range": [7.53, 7.70], "mult": "d", "J": [8.4], "integral": 1.94},
  {"shift": 6.844, "range": [6.775, 6.915], "mult": "d", "J": [8.3], "integral": 1.98},
  {"shift": 6.660, "range": [6.595, 6.735], "mult": "dd", "J": [15.8, 7.9], "integral": 1.07},
  {"shift": 3.339, "range": [3.26, 3.43], "mult": "s", "J": [], "integral": 1.62},
  {"shift": 2.508, "range": [2.45, 2.56], "mult": "quint", "J": [1.8], "integral": 0.26},
  {"shift": 1.236, "range": [1.185, 1.295], "mult": "s", "J": [], "integral": 0.15}
]}
```