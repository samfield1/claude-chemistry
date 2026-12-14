# NMR benchmark curation

Rebuild of the compound sets from Anthropic's white paper "Making Claude a chemist" (5 Jun 2026).
Sources are the four ChemRxiv preprints and SIs the paper cites (local copies only). Every record
was pulled from pypdf text of the SI and parsed by a script, then checked by `verify.py`.

**Status:** forward.jsonl (test, 20), dev.jsonl (prompt tuning, 12) and inverse.jsonl (15) are all
written. `uv run python evals/nmr/data/verify.py` passes with 0 failures and 14 documented
exceptions, listed below.

| Class | DOI | Preprint |
|---|---|---|
| P1 | 10.26434/chemrxiv.15002316/v1 | Kordubailo et al., fused chloropyridazines (SI is inline) |
| P2 | 10.26434/chemrxiv.15002423/v1 | Heymans, Evano et al., maleimides from ynamides |
| P3 | 10.26434/chemrxiv-2025-59lfh | Strong, Stoltz et al., Pd-enolate Michael spirocyclization |
| P4 | 10.26434/chemrxiv.15002274/v1 | Leitch, Wang et al., α-silylation of sulfonyl compounds |

## Forward set (test): first 5 per preprint in SI order

| id | SI | compound |
|---|---|---|
| F01–F05 | P1 5a, 5b, 5c, 5d, 5e | NH-fused chloropyridazines, DMSO-d6 |
| F06–F10 | P2 S1, 15c, 8aBoc, 8bBoc, 8gBoc | 2 N-Boc ynamides, then 3 Boc-N-aryl maleimides |
| F11–F15 | P3 8a, 8b, 8c, 8d, 8e | spiroketones with phenacyl or acetonyl side chains, stereo from the SI names |
| F16–F20 | P4 2b, 2c, 2d, 3a, 3b | α-silyl N-benzyl-N-methyl methanesulfonamides |

Why I trust this selection:
- **13C: 225 lines exactly**, which matches the paper's denominator of 225.
- **1H: 406 H** by summed integration (with the 2b fix below; it would be 407 as printed). The paper
  says 401, a gap of 5. Five also happens to be the number of P1 NH protons (one each in 5a–5e).
  That fits a scheme that drops them, but the paper explicitly scores the NH (6.8–7.9 ppm window),
  so I did not drop them. I cannot reconcile the difference from the paper alone.
- Each representative structure in Figure 1 is in the set: 5d, 8bBoc, 8a and 2c.
- In every preprint, the inverse targets are exactly the compounds that come right after the
  forward five in SI order: P1 5f/5g = Q6/Q7, P2 8hBoc = Q10, P3 8f/8g = Q11/Q12, P4 3d/4/5 =
  Q13/Q14/Q15. That pattern supports "the first five" as the forward rule.
- No SI uses the word "rotamer", so the rotamer exclusion removed nothing.
- On "novel": 5a and 5d are literature compounds (the preprint cites BMS and other prior routes),
  but the paper evidently kept them. 5d is its Figure 1 example, and 5f/5g come next as inverse
  targets. So I followed SI order rather than filtering for novelty. In P2, compounds the SI marks
  "previously reported" all come after the picks.

## Dev set (prompt tuning): the next 3 per preprint

These skip the inverse compounds and are disjoint from both other sets. verify.py checks this by SI
label and by stereo-blind InChIKey skeleton.

| id | SI | notes |
|---|---|---|
| D01–D03 | P1 5h, 5i, 5j | |
| D04–D06 | P2 8sBoc, 8aTs, 8aAlk | |
| D07–D09 | P3 8h d1, 8h d2, 8i d1 | P3 p. S12 repeats 8a (made from substrate 9) and is skipped as a duplicate. d1 and d2 are diastereomers separated by chromatography. For 8h d2 the SI says the absolute configuration was not determined. I wrote d2 as the C2 epimer of d1 (documented exception `stereo`) |
| D10–D12 | P4 7, 8, 9 | P4 compound 6 is skipped because it is reported as a 2:1 mixture of diastereomers. The SI does not give cis/trans for 9, so its SMILES has no stereo |

Dev H = 230, dev 13C lines = 147.

## Inverse set (Figure 9)

Conditions and success counts are read from Figure 9. Green (`spectra_only`): Q1–Q5, Q9, Q10, Q14.
Blue (`with_sm`): Q6–Q8, Q11–Q13, Q15. This matches the paper's text.

| Q | source | starting material in `sm_smiles` |
|---|---|---|
| Q6 | P1 5f | 3,6-dichloro-1,2,4,5-tetrazine + hept-6-yn-1-amine (used as the HCl salt; free base given) |
| Q7 | P1 5g | tetrazine + 2-[2-(prop-2-yn-1-yloxy)ethoxy]ethan-1-amine. The SI never names this amine; I inferred it from the product ring and Scheme 3 |
| Q10 | P2 8hBoc | – |
| Q11 | P3 8f | 7f |
| Q12 | P3 8g | 7g |
| Q13 | P4 3d | N-benzyl-N-methylmethanesulfonamide. The silyl source (BnMe2SiH/HNTf2) is in `sm_note` only |
| Q14 | P4 4 | – |
| Q15 | P4 5 | N-benzyl-N-methyl-1-phenylmethanesulfonamide (Et3SiH/HNTf2 is in `sm_note`) |

**Not found (Q1–Q5, Q8, Q9; `source_found: false`).** These seven compounds are absent from all four
preprints and SIs:
- the 2-anilino-4-chloropyrimidines (Q1–Q5)
- (2-iodophenyl)(2,2-dimethyl-1,3-oxazinan-3-yl)methanone (Q8)
- 3-(2-iodobenzoyl)oxazolidin-2-one (Q9)

I searched the text of every local PDF for pyrimidin, oxazin, oxazolid, iodo and benzoyl. The paper
says they come "from the same ChemRxiv preprint pool", which must include preprints it does not
cite. Their SMILES are transcribed from the Figure 9 drawings, and they have no NMR, HRMS or
starting material. Q8 is a blue (`with_sm`) target with no starting material, so **it cannot be run
as specified.** Finding these seven needs the uncited source preprints, which means a web search I
did not do.

## Documented exceptions and corrections

- **F02 (5b):** the SI's 1H line reads "δ .7.42"; I stored the shift as 7.42. The SI's 13C list has 8
  lines (both 51.8 and 51.7) for a 7-carbon compound. I kept it verbatim (`c13_count`).
- **F09 (8bBoc):** the SI's HRMS formula "C21H23N2O3 [M+NH4]+" is a typo. Its calcd m/z, 367.1652,
  matches C21H23N2O4. I stored the neutral formula as C21H19NO4 (`hrms_formula`).
- **F16 (2b):** the SI prints "2.47 (s, 3H)" for SiCH2SO2. It must be 2H: 2c and 2d report the same
  signal as 2H, and 3H would give 28 H on a C15H27 compound. I stored `nH: 2` alongside
  `nH_reported: 3`.
- **D10 (P4 7) and D11 (P4 8):** the SI's HRMS ion formulas do not fit the named structures. The
  calcd values match M−H (7) and [M−Et]+ (8), so the SI mislabels the ion. The NMR integrations fit
  the structures, and I stored the formula from the structure (`hrms_formula`, `hrms_mass`). If you
  want strict "self-consistent HRMS" filtering, replace them with P4 10 and 11.
- **D11:** the SI's 13C header is split across lines ("1 / 3CNMR"); I normalised it to "13C NMR".
- **D08:** see the dev table above (`stereo`).
- P3 compounds are about 92–94% ee. Their SMILES carry the configuration named in the SI. Inverse
  scoring in the paper ignores stereo.

## Format notes

- `h1[].range` holds the SI's reported multiplet range, and `shift` is null when a range is given.
  `J` is in Hz, in SI order. `mult` is verbatim ("br. s", "nonuplet", "obs. m").
- `c13[].nC` is set from "(2C)"-style annotations. C–F and C–F3 splittings are kept in `note`.
- `raw_1h` and `raw_13c` are pypdf text with line breaks joined. verify.py re-parses them and checks
  that they match the structured lists.
- `formula` is the neutral molecular formula: the HRMS ion minus the adduct, except where corrected
  as above.
