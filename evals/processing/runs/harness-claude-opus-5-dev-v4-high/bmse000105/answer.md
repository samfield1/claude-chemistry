# Processed spectrum

**1H, 400 MHz (BF1 = 400.13), D2O, 306 K, zg, NS = 1.** Advised Processing → autophase (ph0 −0.7, ph1 0.3) → full-auto Whittaker baseline → referenced on the sharp internal-standard singlet (DSS/TSP) at 0.000 ppm. HDO sits at 4.83, which confirms the D2O header.

Plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-170320/spectrum.png`
Mnova document (for hand touch-up): `.../1H-mnova-170320/processed.mnova`

Two notes on how I got the table:

- Mnova's automatic multiplet analysis **declined to fit J** for 7 of the 10 signals, so I measured the line positions in each multiplet myself from an independently reprocessed copy (digital-filter correction, 0.5 Hz exponential, 128 k zero-fill, ACME phase on the non-water regions, S/N 300–950 per multiplet, 0.3 Hz digital resolution). My line centres agree with Mnova's shifts to ±0.001 ppm for every signal, so the two processings are consistent and the J values below are measured, not assumed.
- Integrals are self-normalising: six signals come out at 0.95–0.99 of a common unit, so that unit is 1 H. On that scale the set is 1,1,1,1,1,1,2,3,3 = **14 H**, i.e. C10H14N2 — the data are those of **nicotine** with the pyrrolidine N protonated (N-CH3 at 2.75, H2′ at 4.42; the pyridine ring is essentially neutral, so a pH ≈ 5 sample). The dataset carries no title, so the ID is my inference from the spectrum; the table does not depend on it.

## Peak table

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) | assignment |
|---|---|---|---|---|---|
| 8.66 | 8.69–8.645 | d | 2.1 | 1 | py H2 |
| 8.63 | 8.645–8.60 | dd | 4.9, 1.4 | 1 | py H6 |
| 8.04 | 8.07–8.03 | ddd (app. dt) | 8.1, 1.9, 1.7 | 1 | py H4 |
| 7.60 | 7.62–7.58 | dd | 8.0, 5.0 | 1 | py H5 |
| 4.42 | 4.44–4.39 | dd | 9.9, 7.8 | 1 | H2′ (N–CH) |
| 3.80 | 3.84–3.77 | ddd (app. quint) | 12.2, 6.1, 6.1 | 1 | H5′a (N–CH2) |
| 3.33 | 3.35–3.27 | ddd (app. td) | 11.6, 8.6, 8.6 | 1 | H5′b (N–CH2) |
| 2.75 | 2.77–2.72 | s | – | 3 | N–CH3 |
| 2.59 | 2.64–2.55 | m | ~12.5, 8.1, 5.3 (partly resolved) | 1 | H3′a |
| 2.33 | 2.45–2.23 | m | – | 3 | H3′b + H4′a,b |

Internal consistency checks that passed: J(5,6) = 4.9–5.0 Hz appears in both H5 and H6; J(4,5) = 8.0–8.1 Hz appears in both H4 and H5; the geminal coupling of the N-CH2 pair is 11.6/12.2 Hz from the two partners (same coupling, ±0.6 Hz measurement spread). H2′ is a clean dd, which requires a CH with exactly two neighbours — consistent with the pyrrolidine C2′.

Excluded from the compound list: residual HDO at 4.83 (Mnova also reported a 0.09 H "signal" at 4.87, which is the foot of the water line), and the reference singlet at 0.00.

Caveats: this is a single-scan spectrum, so the 2.59 multiplet (1 H with four coupling partners) is not cleanly first-order-resolvable — I report it as m rather than invent a dddd. The 2.33 envelope is three overlapping protons and no J should be quoted from it.

```json
{"peaks": [
  {"shift": 8.66, "range": [8.69, 8.645], "mult": "d", "J": [2.1], "integral": 1.0},
  {"shift": 8.63, "range": [8.645, 8.60], "mult": "dd", "J": [4.9, 1.4], "integral": 1.0},
  {"shift": 8.04, "range": [8.07, 8.03], "mult": "ddd", "J": [8.1, 1.9, 1.7], "integral": 1.0},
  {"shift": 7.60, "range": [7.62, 7.58], "mult": "dd", "J": [8.0, 5.0], "integral": 1.0},
  {"shift": 4.42, "range": [4.44, 4.39], "mult": "dd", "J": [9.9, 7.8], "integral": 1.0},
  {"shift": 3.80, "range": [3.84, 3.77], "mult": "ddd", "J": [12.2, 6.1, 6.1], "integral": 1.0},
  {"shift": 3.33, "range": [3.35, 3.27], "mult": "ddd", "J": [11.6, 8.6, 8.6], "integral": 1.0},
  {"shift": 2.75, "range": [2.77, 2.72], "mult": "s", "J": [], "integral": 3.0},
  {"shift": 2.59, "range": [2.64, 2.55], "mult": "m", "J": [], "integral": 1.0},
  {"shift": 2.33, "range": [2.45, 2.23], "mult": "m", "J": [], "integral": 3.0}
]}
```