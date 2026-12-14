---
name: rsc-ontologies
description: Resolve chemistry terms to the Royal Society of Chemistry ontologies — RXNO (named reactions), CHMO (chemical/analytical methods and instruments), MOP (molecular processes) — via the ontology_lookup tool (EBI OLS4). Use when tagging reactions or methods with stable IDs (e.g. Suzuki-Miyaura → RXNO:0000140, 1H NMR → CHMO), classifying a reaction type, normalizing method names in an SI/ELN/route table, or walking a reaction/method hierarchy.
---

# RSC ontologies (RXNO / CHMO / MOP) via OLS4

The three RSC-maintained OBO ontologies are hosted in EBI OLS4. In Claude Chemistry use the
native `ontology_lookup` tool (term + ontology), which returns ID, definition and parent chain.
Only the term goes over the network; never a structure.

| ontologyId | Covers | Size (2026-10) | CURIE |
|---|---|---|---|
| `rxno` | Named reactions and reaction classes (Suzuki, Wittig, aldol, …) | ~1,000 | `RXNO:0000140` |
| `chmo` | Methods: spectroscopy, chromatography, synthesis/purification techniques, instruments, sample prep | ~3,300 | `CHMO:0000593` |
| `mop` | Molecular processes underlying reactions (cyclization, oxidation, coupling, …); RXNO classes are subclasses of MOP terms | ~3,700 | `MOP:0000543` |

## How to query

- `ontology_lookup(term="Suzuki coupling", ontology="rxno")`; ontology is one of rxno, chmo,
  mop, chebi. Always scope it: unscoped search drowns in ChEBI/GO hits.
- The best hit comes with its parent chain, so the hierarchy needs no second call.
- If lab slang misses ("Buchwald"), retry with the formal name ("Buchwald-Hartwig amination").

## Notes

- RXNO is reaction-*name* granular (e.g. "bromo Suzuki coupling" is a child of Suzuki-Miyaura);
  report the most specific term that is actually supported by the substrates, and its parent.
- CHMO separates *method* from *instrument* (`… spectrometer` vs `… spectroscopy`) — pick the one
  the context means.
- Pair with ChEBI (same server, `ontologyId="chebi"`) for reagents/solvents to get a fully
  ontology-tagged reaction record.
