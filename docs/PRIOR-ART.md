# Prior-art report on the six ideas

> **Provenance.** Pre-hackathon novelty check, drafted by Claude (Opus 5) from Samuel Mansfield's
> notes on the night of 10 Dec 2026, before any code existed. Copied here unchanged except that
> one section heading addressed prospective collaborators by name and now reads "Recommendations".
> This project is **Idea 4**, which this report ranks last of six (see §2 of
> [`SUBMISSION.md`](SUBMISSION.md) for why it was picked anyway).

**Written overnight 2026-12-10 by Claude (Opus 5), for Samuel, before the Dec 11 kickoff.**
Every claim below comes from a search run tonight. Where I did not verify something, it says so.

## How to read this

I went after **one decisive question per idea**: the question whose answer determines whether the
idea is novel, not whether it is interesting. Searches were OpenAlex full-text over title and
abstract. Two caveats that matter:

- **OpenAlex is not Reaxys or SciFinder.** Chemistry coverage is good for journals and ChemRxiv,
  weaker for patents and conference work. A negative result here is weaker evidence than a positive.
- **Absence of a paper is not absence of the work.** Several of these ideas would be done inside
  companies and never published.

**The headline: two ideas got stronger tonight, one got much weaker, and one of my earlier claims
was wrong.**

---

## Idea 1 — Transition states in real time. **Verdict: the predictor is crowded. The viewer is not.**

I told you earlier that "Idea 1's novelty is the predictor, not the renderer." **That was wrong,
and tonight's search says the opposite.** Correcting it is the single most important thing in this
report, because it changes what you'd build on Friday.

The ML-transition-state field is not an opening, it's a race:

| work | what it does | signal |
|---|---|---|
| Duan, Liu, Du, … Kulik, *Nat. Mach. Intell.* **7**, 615 (2025), doi:10.1038/s42256-025-01010-0 | React-OT: optimal transport for generating TSs | **98 citations in ~18 months**, FWCI 14.8 |
| Zhao, … Jia, Duan, *Adv. Sci.* **12**, e06240 (2025), doi:10.1002/advs.202506240 | MLIPs + generative models for TS search, **with a benchmarking framework** | 48 citations, FWCI 7.3 |
| Karwounopoulos, … Heid, *Digital Discovery* **4**, 3208 (2025), doi:10.1039/d5dd00240k | graph-based barrier prediction **with on-the-fly TS prediction** | this is close to your pitch |
| Eckhoff & Reiher, *JCTC* **21**, 9641 (2025), doi:10.1021/acs.jctc.5c01127 | lifelong/continual MLIPs for reaction-network exploration | the campaign-automation angle, taken |
| Yang, Zhang, … Isayev, Roitberg, *Annu. Rev. Phys. Chem.* **75**, 371 (2024) | review of ML reactive potentials | 116 citations; the field has review coverage |

So "fast TS prediction" is a well-populated 2025 field with named competitors and a benchmark
framework already published. Building a TS predictor over a weekend puts you behind MIT, Michigan,
TU Wien and ETH simultaneously.

**What tonight opened up instead.** There is a September 2026 ChemRxiv preprint titled *"Are we
measuring the right thing? Evaluation practice for machine-learned transition states and reaction
barriers"* (doi:10.26434/chemrxiv.15009215). When a field gets a paper arguing its own metrics are
wrong, that is a sign the evaluation layer is soft. Combined with the fact that **none of the five
works above has an interactive front end**, the defensible version of Idea 1 is:

> Take an existing published TS predictor. Put it behind a real-time interface with frontier
> orbitals, AO decomposition, partial bonds and mixing along the path. Contribute the *interaction
> layer and the evaluation*, not the model.

That is a much smaller, much more finishable project, and it keeps the part you actually wanted,
which is sketching a reaction and watching it.

---

## Idea 2 — Lutidine and racemization. **Verdict: strongest novelty of the six. And there's a new twist.**

**The novelty check came back essentially empty, which is the result you want.** A search for
machine-learned prediction of epimerization or racemization in peptide coupling returned
`api_total: 1`, and that one hit is a review of phosphorus coupling reagents, not a predictive
model. Nobody has built this.

Mechanistic DFT prior art exists but is narrower than the idea:

- **de Castro, Batista, dos Santos & Amarante, *ACS Omega* 3, 3507 (2018)**,
  doi:10.1021/acsomega.8b00060 — *"Theoretical Study on the Epimerization of Azlactone Rings:
  Keto–Enol Tautomerism or Base-Mediated Racemization?"* This is the closest prior art and you
  should read it before pitching. It computes how an **already-formed** azlactone racemizes, and
  adjudicates between two mechanisms. It does **not** model the branch that forms the azlactone,
  and it does not predict condition effects. Your two-barrier framing (formation, then partition)
  survives it, and the paper arguably supplies the second barrier for free.

**The new twist, and it is directly on your question.** I found the post-Nature preprint:

> Ajiro, Yamamiya, Sugisawa, Uchida, … *"Base-Enabled Organic Solubilization Unlocks Rapid Peptide
> Synthesis Using C,N-Terminal-Free Amino Acids"*, ChemRxiv 2026, doi:10.26434/chemrxiv.15013082.
> One-flow multicomponent coupling of unprotected amino acids via mixed carbonic anhydrides in
> under one minute, 3- to 16-residue peptides, gram scale.

Their mechanistic claim is the interesting part for you. **They attribute the organic base's role
to solubilizing free amino acids in MeCN by shifting proton-transfer equilibria** — a speciation
and solubility effect, not a conformational one. Merck invoked noncovalent association and
conformational change. These are two different published explanations for what an added organic
base is doing in nearly the same chemistry.

That gives Idea 2 something better than a gap: **a live disagreement with two named positions.**
Add it to your hypothesis list as hypothesis 5, speciation and solubility, and note that it makes a
distinguishable prediction. A solubility-driven effect should track base basicity and the solubility
of the amino-acid salt, and should be largely insensitive to *ortho* substitution. Your steric
hypothesis predicts the opposite. Merck's own data, where 2,6-lutidine beats pyridine and DMAP makes
things worse, already leans against pure solubilization, which is a point in your favor and worth
making out loud.

**Also worth knowing:** *"Racemisation of Amino Acids: From Synthetic Challenge to Biological
Significance"*, ChemBioChem 2026, doi:10.1002/cbic.70409 — a current review to mine for the
reference list rather than rebuild.

---

## Idea 3 — Flexible-molecule assignment. **Verdict: largely scooped. This is the bad news.**

The insight from the thvr diagnosis, that the limiting error is thermal and vibrational rather than
electronic, is correct. **It is also, as of 2026, published by other people, with a model and a
dataset attached.**

> Adams, Wagen, Wolford, Sak, Saurí, … *"Chemical Shift Prediction Beyond the Electronic Structure
> Limit"*, ChemRxiv 2026, doi:10.26434/chemrxiv.15005989.
> Their framing, nearly verbatim: existing shift prediction methods **have reached the electronic
> structure limit**, and the accuracy plateau is overcome by **explicitly modeling rovibrational
> effects and solute–solvent interactions**. They ship MagNET, a family of equivariant neural
> networks, and release what they call the largest collection of computed shieldings ever
> assembled, millions of solutes and solvated poses.

Rovibrational effects are the same physics as your per-frame bond and angle noise, approached from
the opposite side: they average it correctly rather than removing it. Your chain of MD snapshot →
MLIP restrained relaxation → ML shift predictor is a different implementation of an idea that now
has a preprint, a model and a dataset.

And the fast-predictor-for-flexible-molecules niche is also taken:

> Ohlinger, Klunzinger, Hehre, … Hehre, *"Practical Machine Learning Strategies. 5. Rapid, Accurate
> Prediction of ¹H and ¹³C NMR Shifts in Conformationally Flexible Organic Molecules"*, ChemRxiv
> 2026, doi:10.26434/chemrxiv.15001441. MLHF-NMR: **2.23 ppm average RMS over 8.2k ¹³C shifts from
> 420 predominantly flexible natural products**, 1.73 ppm on DELTA50, two to three orders of
> magnitude faster than QM.

**What survives, and it is not nothing.** Look hard at that 2.23 ppm. Your measured
inter-diastereomer spread is roughly 1 ppm. **The best published fast method for flexible natural
products still has an error more than twice the signal it would need to resolve.** So the
*prediction* problem has moved, but the *decision* problem has not: nobody has shown that any of
this is accurate enough to assign stereochemistry on a macrocyclic peptide. Your error-cancellation
question, whether correlated errors across diastereomers rescue a scaled relative comparison, is
still unanswered and is now answerable against someone else's model instead of your own.

Supporting material if you take this route: DELTA50 (*Molecules* 2023, doi:10.3390/molecules28062449,
53 citations) is the benchmark everyone uses; *"Are we still chasing molecules that were never
there?"* (Front. Nat. Prod. 2024, doi:10.3389/fntpr.2023.1321043) is a review of NMR-driven
structure revisions and is the obvious starting list for your reassignment benchmark; and
*"May the Force (Field) Be with You"* (Mar. Drugs 2022, doi:10.3390/md20110699) is on conformational
search quality in shift prediction.

**My read:** Idea 3 drops from "build the method" to "test whether anyone's method is good enough to
decide." That is still a real paper and a clean negative result, but it is no longer the ambitious
project it looked like yesterday.

---

## Idea 4 — Claude Chemist. **Verdict: weakest. The benchmark space is occupied.**

- *"Augmenting large language models with chemistry tools"* (ChemCrow), *Nat. Mach. Intell.* 2024,
  doi:10.1038/s42256-024-00832-8 — **2,591 citations.**
- *"What can Large Language Models do in chemistry? A comprehensive benchmark on eight tasks"*,
  NeurIPS 2023 — 471 citations.
- *"A review of large language models and autonomous agents in chemistry"*, *Chem. Sci.* 2025,
  doi:10.1039/d4sc03921a — 543 citations.
- *"Evaluating large language model agents for automation of atomic force microscopy"*,
  *Nat. Commun.* 2025, doi:10.1038/s41467-025-64105-7 — instrument-grounded agent evaluation exists.

A general chemistry-agent benchmark is not whitespace. The *specific* thing I proposed, grading on
**valid data points per dollar in a real QM campaign**, I did not find anywhere, and that remains
the only defensible core. But it is one metric, not a project, and it is better used as the
measurement layer inside whichever idea you pick.

---

## Idea 5 — Revenant. **Verdict: unresolved. My search was bad and I am not going to pretend otherwise.**

Querying for formalized selection of strategically abandoned drug programs returned 17 results, of
which the relevant-looking ones were about antibiotic discovery economics generally, and the rest
were noise about forestry and housing policy. That is a failed query, not a finding. The concept may
well be unclaimed, as the bag says, but **tonight produced no evidence either way.** Treat the
novelty claim as still unverified, and if someone asks tomorrow, say that.

---

## Idea 6 — Retrosynthesis scored for analog platforms. **Verdict: probably open. Moderate confidence.**

No hit describes a retrosynthesis objective function built on divergence, shared intermediates or
analog-library yield. The nearest neighbours are adjacent but different:

- *"Margin-calibrated Classifier Guidance for Property-driven Synthesis Planning"*, arXiv 2026,
  doi:10.48550/arxiv.2605.13101 — steers synthesis planning toward **molecular properties**. Still
  one target at a time; not a platform objective.
- *"Synthetic Framework Evolution: A Scaffold-Centric Perspective on Iterative Chemical Space
  Expansion"*, *Acc. Chem. Res.* 2026, doi:10.1021/acs.accounts.6c00382 — scaffold-centric chemical
  space expansion, conceptually adjacent, worth reading before you pitch.
- *"From nature to synthetic analogues: recent advances in the design and synthesis of natural
  product-based libraries"*, *Org. Chem. Front.* 2026, doi:10.1039/d6qo00727a — the chemistry side
  of what you'd be optimizing for, with no algorithm attached.
- *"Natural Product Synthesis in the 21st Century: Beyond the Mountain Top"*, *ACS Cent. Sci.* 2024,
  doi:10.1021/acscentsci.3c01518, 66 citations — the strategic argument that synthesis should
  deliver platforms rather than summits. **Cite this as the motivation; it makes the case for you.**

Caveat on confidence: this is exactly the kind of idea that may exist inside a company, or inside the
CASP literature under vocabulary I did not guess. But the plain-language search for it comes back
empty, and the pieces you'd assemble it from are all public.

---

## Idea 7 — Gram-negative accumulation. **Verdict: crowded on prediction. Possibly open on the inverse problem.**

- **Hergenrother's own group already did the predict-then-make version.** *"Computational
  identification of a systemic antibiotic for Gram-negative bacteria"*, *Nat. Microbiol.* 2022,
  doi:10.1038/s41564-022-01227-4 — **167 citations.** This is the eNTRy-rules-to-new-antibiotic
  story, and it is the thing any judge who knows the field will immediately name.
- *"Machine Learning Algorithm Identifies an Antibiotic Vocabulary for Permeating Gram-Negative
  Bacteria"*, *JCIM* 2020, doi:10.1021/acs.jcim.0c00352.
- **A 2026 paper arguing the field's ceiling:** *"Physicochemical Determinants of Gram-Negative
  Penetration and the Limits of Machine Learning in Antibacterial [discovery]"*,
  doi:10.68854/30eqee28. Obscure venue, so verify it before leaning on it, but a limits-of-ML paper
  is useful ammunition either way.
- **A genuinely new asset:** *"Measurement and prediction of small molecule retention by
  Gram-negative bacteria based on a large-scale LC/MS [dataset]"*, *Sci. Rep.* 2025,
  doi:10.1038/s41598-025-10208-6. A large-scale accumulation dataset published last year. If you do
  anything in this space, this is the data.

My influx/efflux deconvolution query returned only 2 results, which means the query was wrong rather
than the field being empty. **Unverified.** The inverse-design framing I pitched, proposing minimal
edits that fix accumulation while preserving potency, produced no direct hits, but I did not search
it hard enough to call it open.

---

## Recommendations

**Ranked by what survived tonight:**

1. **Idea 2 (lutidine).** Novelty check came back empty, the validation data is held out in a
   Nature SI, and there is now a live two-sided mechanistic disagreement to adjudicate. This is the
   only idea that got unambiguously stronger.
2. **Idea 6 (analog-platform retrosynthesis).** Probably open, big day-0 head start, and *Beyond the
   Mountain Top* hands you the motivation section.
3. **Idea 1, rescoped.** Not a TS predictor. An interaction and evaluation layer on someone else's
   predictor, which is a weekend-sized project that ends in something you can show.
4. **Idea 3, rescoped.** Not a new method. A measurement of whether published methods are accurate
   enough to decide stereochemistry on flexible molecules, which the 2.23 ppm figure suggests they
   are not.
5. **Idea 5.** Unchanged, because I learned nothing. Still the biggest head start.
6. **Idea 4.** Fold its one good metric into whatever you pick.

**The cross-cutting observation.** Ideas 2 and 6 are the two where the chemistry is the hard part
and the ML is the easy part. Ideas 1, 3 and 4 are the reverse, and all three are the ones where I
found 2025–2026 competitors moving fast. That pattern is not a coincidence, and it is the argument
for picking a chemistry-first project at an AI hackathon.

## What I did not check

- Patents, SciFinder, Reaxys. OpenAlex only.
- Idea 5's novelty question, properly.
- Idea 7's inverse-design framing, properly.
- Whether the Merck Nature SI's S3 and S5 tables can actually be parsed into clean dose–response
  data. This is a prerequisite for Idea 2 and nobody has looked at it yet.
- Any of the 2026 preprints beyond their abstracts.
