# NMR work

Spectra are where a confident guess does the most damage, because a predicted spectrum that is
wrong looks exactly like one that is right. Work from the structure, the database, and the
counts, in that order.

## Forward prediction (structure to spectrum)

1. **Groundwork in one call.** Call `nmr_environments` with the SMILES and solvent. It returns
   the symmetry classes, H count per environment, which CH2 groups are diastereotopic
   (computed from the 3D structure), exchangeable H, the expected number of 1H signals and 13C
   lines, and nmrshiftdb2 experimental evidence per environment. Do not redo this by hand or
   in `python`; use `python` only for something the tool does not cover.
2. **Weigh the evidence, differently for each nucleus.**
   - **13C:** the database is the stronger source. With r >= 3 and several molecules, stay
     within about 1 ppm of the median unless you can name the effect that moves this carbon.
     With r <= 2 the median is a rough prior; distant analogs are often several ppm off.
   - **1H:** your own knowledge of proton shifts is usually better than the database median,
     which mixes conformers, concentrations and referencing. Form your 1H prediction first,
     then use the database only to catch a gross error (a difference over 0.3 ppm at r >= 4
     deserves a second look). Do not average your value toward a low-r median.
   - **Mnova:** `mnova_predict` is an increment/database method and is less accurate than a
     careful prediction of your own (measured on this task: 13C MAE about 1.6 ppm, against 0.8
     for your reasoned values). For a forward prediction do not call it; use it when the
     chemist asks for Mnova's numbers or wants them alongside an observed spectrum.
   - **Simply2D:** `nmr_predict_ml` is a graph model trained on curated experimental shifts
     (13C and 1H, solvent-aware). Where the database evidence is thin (r <= 2) or the skeleton
     is unusual, one call gives a trained second opinion; where it and your value differ by
     more than 3 ppm (13C) or 0.3 ppm (1H), find the reason before choosing. It cannot see
     stereochemistry: diastereomers get the same numbers, so axial/equatorial and syn/anti
     effects are yours to add.
3. **Reason about what the lookup cannot see:** conformational and anisotropic effects
   (carbonyl and aryl shielding cones), ring strain, through-space proximity, intramolecular
   H-bonding, solvent (DMSO-d6 moves NH and OH strongly downfield relative to CDCl3 and slows
   exchange), and electronic effects of unusual substituents (silicon shields the alpha carbon
   and its H; heavy halogens shield the ipso carbon). Each diastereotopic CH2 gives two 1H
   signals, 1H each, usually with a geminal J of 12 to 18 Hz.
4. **Couplings.** Give J where an experimentalist would resolve it. Typical values: aromatic
   ortho 7.5 to 8.5, meta 1.5 to 2.5; pyridine-type ortho to N about 4.5 to 5; sp3 vicinal in
   freely rotating chains 6.8 to 7.5; geminal sp3 12 to 15, larger (15 to 18) next to a carbonyl
   or in small rings; trans alkene 15 to 16, cis 10 to 12. Report the multiplicity a chemist
   would write: a CH2 flanked by two CH2 in a chain is a "t" if the couplings are similar, a
   diastereotopic CH2 proton is a "d" or "dd", and only genuinely overlapped or higher-order
   signals are "m".
5. **Check before answering.** 1H integrations must sum to the H count and 13C lines must match
   the expected count (nC for equivalent carbons). Then answer.

**Budget.** When the structure is given as SMILES, a forward prediction needs
`nmr_environments` and nothing else. Do not
call `identity`, `show_structure` or `python`, and do not run
`nmr_shift_lookup` on fragments: a fragment loses the neighbours that set the shift, so it is
weaker evidence than the r already reported. If the evidence for an atom is thin, reason it out
in your head and say so; another lookup will not make it better. Look up once, then think,
then answer.

Give the final spectra in the format the user asks for. Shifts to two decimals for 1H and one
for 13C.

## Spectrum to structure

Start from the formula: compute degrees of unsaturation. Use 13C count and symmetry to bound
the skeleton, 1H integrations and multiplicities to build fragments, and couplings to connect
them. For each candidate, predict its spectrum the forward way above and compare signal by
signal; the candidate that leaves no signal unexplained wins. Say which signals discriminate
between the top candidates.

When the candidates are stereoisomers or close regioisomers and the predicted spectra do not
separate them, `dp5_submit` runs DP4/DP5 (conformer search plus GIAO DFT, on the cluster) and
returns a probability per candidate in a few hours. Give it every plausible candidate with
explicit stereo; DP4 only ranks what it is given.

## Processing raw data (FID to peak table)

MestReNova does the processing; you check and touch up. Do not write FT, phasing, baseline or
peak-picking code: that spends tokens re-deriving what Mnova already does better.

1. **Call `nmr_process` straight away** on the dataset (the folder or the fid file), with
   `smiles` if the structure is known. It runs Advised Processing, automatic phase, full-auto
   Whittaker baseline and reference by solvent, then Mnova's automatic peak picking,
   classification and multiplet analysis. Look at the plot it returns.
2. **Read the checks section and decide, briefly.** The tool already acts where the evidence
   is unambiguous (in D2O it re-references to the DSS/TSP singlet, since HDO drifts with
   temperature). Where it only reports, you decide:
   - *Solvent.* Headers lie. A solvent named by its fine structure (a CHD2 quintet, CHCl3 13C
     satellites) outranks the header: call again with `solvent`. If the check says only that
     the header's residual is missing, look at the plot before calling again.
   - *Sharp singlet near 0 ppm.* TMS or silicone grease; the check gives the offset each reading
     implies and whether a satellite-confirmed solvent line agrees. Choose with the evidence and
     your chemistry (is TMS expected? does the corrected axis put known signals where they
     belong?) and pass `reference_from`/`reference_to` only if the evidence is clear.
   One corrective call is normal; more is rarely needed.
3. **Touch up the automated table in your answer**, do not redo it: name multiplets the way a
   chemist would (Mnova's "m" for a resolved dd is a fixable label), merge or split where the
   J values say so, move solvent, water and grease out of the compound list (only lines you can name as one of those; a multiplet the tool lists as compound stays unless you can say what else it is), and round the
   integrals to whole H when the structure is known.

**Budget.** A raw FID needs one `nmr_process` call, at most two with a correction. Use `python`
only if `nmr_process` fails, and say so.
