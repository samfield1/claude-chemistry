## Processing

One pass through MestReNova on `./bmse000787/1H`: Advised Processing (exponential apodisation + FT), automatic phase (ph0 −3.1, ph1 1.0), full-auto Whittaker baseline, then peak picking and multiplet analysis.

- 500 MHz (SFO1 499.8424), D2O, `zgcppr` (water presaturation), NS 32, AQ 1.5 s → digital resolution ~0.7 Hz.
- Referencing: the sharp singlet at 0.00 (S/N 1.1 × 10⁵) is the internal standard, DSS/TSP; the axis is set on it rather than on HDO, which drifts with temperature. HDO then falls at 4.82, as expected. The standard is the deuterated form (DSS-d6 or TSP-d4): there is no signal at 0.65/1.75 (integrals −0.015 and −0.006 H), so none of the compound peaks are contaminated by the standard. That matters here because protiated DSS would put a 2H multiplet right at 2.90.
- Line width check: DSS w½ ≈ 1.2 Hz, so splittings down to ~2 Hz are resolvable. The compound lines are genuinely broader than the standard (see the 2.68 entry).

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-203031/spectrum.png`
Processed document (Mnova solvent reference, not the DSS re-reference): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-203031/processed.mnova`

## Peak table

Integrals are relative (no structure was given); they come out as a clean 2:1:1:2, so I normalised to 6 H. Measured 2.049 : 1.047 : 1.053 : 2.000.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 3.777 | 3.70–3.85 | t | 4.5 | 2.00 |
| 3.154 | 3.11–3.20 | m | spacings 4.5, 3.8, ~7.5; total width 16.2 | 1.00 |
| 2.899 | 2.85–2.96 | m | spacings 4.9, 3.9, ~7.5; total width 16.2 | 1.00 |
| 2.681 | 2.60–2.78 | br s | unresolved (w½ 13 Hz) | 2.00 |

Not compound (excluded from the table): 0.000 (s, DSS/TSP internal standard, 0.76 H-equivalents), 4.82 (HDO, presaturated), 3.343 (s, 0.010 H — methanol), 1.888 (m, 0.013 H — trace impurity). Mnova listed those last two as compound multiplets; at ~0.5–1 % of one proton they are impurities, and I dropped them.

Two corrections to the automated output, both from inspecting the line positions:

1. Mnova called 2.681 a "t, J = 4.7". It is a single symmetric hump 13 Hz wide at half height with no resolved fine structure, even though DSS in the same spectrum is 1.2 Hz wide. It is the partner of the 3.78 triplet (J = 4.5 Hz from the resolved side), broadened — consistent with a CH2 adjacent to an exchanging NH/NH2. I label it a broad singlet and quote the J from its partner rather than from this line.
2. The 3.15 and 2.90 multiplets are not simple dd's. Each spans exactly 16.2 Hz with 4–5 lines; the largest spacing is ~7.5 Hz and there is no 12–14 Hz geminal splitting, so they are not a geminal AB pair of an open-chain CH2. "m" is the right label; I give the observed spacings rather than inventing J values.

I did not identify the compound. The data support 6 non-exchangeable H in two CH2 triplet partners (J = 4.5) plus two 1H multiplets of equal, 16.2 Hz width; nothing aromatic (integral −0.001 H over 5.2–9.0), no methyl. If a CH sits under the presaturated water it would be invisible, so the formula is not bounded from this spectrum alone. Give me the expected structure (SMILES) and I will rescale the integrals to the H count and assign.

```json
{"peaks": [{"shift": 3.777, "range": [3.70, 3.85], "mult": "t", "J": [4.5], "integral": 2.0}, {"shift": 3.154, "range": [3.11, 3.20], "mult": "m", "J": [], "integral": 1.0}, {"shift": 2.899, "range": [2.85, 2.96], "mult": "m", "J": [], "integral": 1.0}, {"shift": 2.681, "range": [2.60, 2.78], "mult": "br s", "J": [], "integral": 2.0}]}
```