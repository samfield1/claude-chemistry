# Three Anthropic chemistry papers, replicated and measured

Written overnight 12-13 Dec 2026. Every number traces to a scorer output under `evals/*/runs*/`;
none is copied by hand. Full working: `docs/EVAL-LOG.md`.

Read the caveat column. It is not boilerplate — two of the three rows are partial, and the one
clean win is also the one where our pipeline is not what the paper described.

| paper | what we measured | result | the caveat that matters |
|---|---|---|---|
| **Aug — raw-FID processing** | harness vs the paper's plain setting, identical spectra | **harness wins on every axis**: 99% vs 89% protons found, 0.40 vs 0.51 H integral error, 59% vs 40% within 0.1 H, 0.7 vs 5.0 spurious peaks, 3.1 vs 19.0 min, $0.38 vs $2.52 | n = **31** of a planned 120, and those 31 are solvent-skewed (16 CDCl3 / 12 D2O / 3 DMSO-d6) because the plain arm works through ids in order. **These numbers are as of 23:20 with the plain arm still running — re-cut before quoting them.** Also: the path is **nmrglue, not Mnova** — 354 `nmr_process` calls and zero `mnova_predict` across 225 runs — so this is not the Mnova spec. |
| **Jun — NMR prediction** | harness + a trained predictor vs the bare model | **beats the bare model and the predictor alone, on both nuclei.** 13C MAE **0.56** vs 0.76 (model) and 0.650 (Simply2D alone); 1H MAE **0.055** vs 0.059 and 0.072. 13C within 1 ppm **83.0%** vs 78.7%. | Only true when the tool is **mandated**: with it merely available the model called it **once in 60 attempts** and scored 0.76, identical to not having it. So the winning arm carries a prompt the others do not — this is a comparison of prompts as much as of tools. F04 dropped from every arm (Simply2D training contamination); all rows are the same 19 compounds x 3 reps. |
| **Nov — total synthesis** | 13 new targets of our own, split by training cutoff | partial; see `evals/synthesis/GRADES.md` | **Bedrock refuses this task outright** — 13 attempts, 13 refusals — so the headline synthesis result is *not* on AWS. On `claude-code` refusals are per-target instead. |

## The finding we did not go looking for

**A tool that is merely available is a tool that does not get used.** Simply2D was wired into the
harness, named in the NMR prompt, and more accurate than the model on 13C. Across 20 compounds x
3 replicates the model called it **once**. Its 13C MAE was 0.76 — identical to the arm without
the tool. One sentence of prompt later, the same tool and the same model gave 0.56.

The cause is in our own prompt. `nmr.md` ends the forward-prediction section with a budget rule:
*"a forward prediction needs `nmr_environments` and nothing else."* That rule wins over the
paragraph two screens earlier that offers Simply2D as a second opinion. The model was following
instructions; we had written the wrong ones.

So the honest claim for this harness is narrower than "it has good tools". It is: *the tools it
reaches for are the ones the prompt tells it to reach for, and getting that wiring right is the
work.* The gap between the same tool ignored and the same tool mandated — 0.76 to 0.56 ppm — is
larger than any other intervention measured in this project.

The second half is that **the combination beat both of its parts**: better 13C than Simply2D
alone, better 1H than the model alone. Simply2D is stereo-blind and weaker on protons; the model
supplies what it cannot see. Neither component alone would have produced this row.

## What we fixed by running it rather than reading it

The retrosynthesis path had never produced a single route end to end. Three real bugs:

1. The ZINC in-stock set is **InChIKeys, not SMILES** — all 17,422,831 entries failed to parse
   and the first `MolToSmiles(None)` killed the run.
2. `RetroStarSearch` requires a `value_function`; the constant-0 evaluator had been passed as
   `or_node_cost_fn` instead.
3. AiZynthFinder's environment was broken by a transitive `pyarrow` 26, which needs numpy >= 2
   against aizynthfinder's numpy 1.26 pin.

After the fixes both engines solved a test biaryl and independently put the Suzuki coupling
first. **None of this was visible from reading the code**, which is the argument for the
verification discipline this project is actually about.

## Where this is weakest

- **The synthesis benchmark's images are RDKit depictions, not crops of the papers' schemes.**
  Reproducible from the JSON alone, but an easier read than the paper's protocol, and for cage
  structures like lugdunomycin the 2D depiction is cramped.
- **Two of 13 targets rest on PubChem alone** (`arnicenone`, `pseudolaric_acid_b`); the other 11
  are cross-checked against the formula the paper's own SI states. `aogacillin_b`'s PubChem
  entry leaves two ring stereocentres undefined.
- **The 2025 "likely-seen" control may have n = 0** if the queue does not reach it. The
  contamination contrast is the interesting half of that design and it is the half most likely
  to be missing.
- **ZINC is not SciQuest.** Purchasability here is against the public in-stock set, so it is
  comparable to published benchmarks but says nothing about what Scripps can order.
