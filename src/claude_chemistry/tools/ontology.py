"""RSC ontology lookup (RXNO named reactions, CHMO methods, MOP processes, ChEBI) via EBI OLS4.

NETWORK: this is the one tool that leaves the machine. It sends only the search term (a
reaction or method name such as "Suzuki coupling") to https://www.ebi.ac.uk/ols4, a public
read-only service. Never pass a structure, SMILES, compound code or anything from unpublished
work as the term; the tool refuses SMILES-looking input for that reason.
"""

from __future__ import annotations

import json
import re
import urllib.parse
import urllib.request
from typing import Any

from claude_agent_sdk import tool

OLS = "https://www.ebi.ac.uk/ols4/api"
ONTOLOGIES = {"rxno": "named reactions", "chmo": "methods and instruments",
              "mop": "molecular processes", "chebi": "chemical entities and roles"}
_SMILES_LIKE = re.compile(r"[=#@\[\]\\/]|\(.*\)|^[A-Za-z0-9()=#@+\-\[\]\\/%.]{12,}$")


def _get(url: str) -> dict:
    req = urllib.request.Request(url, headers={"Accept": "application/json",
                                               "User-Agent": "claude-chemistry"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.load(r)


def search(term: str, ontology: str, rows: int = 5) -> list[dict]:
    q = urllib.parse.urlencode({"q": term, "ontology": ontology, "rows": rows,
                                "fieldList": "obo_id,label,description,iri,synonym"})
    docs = _get(f"{OLS}/search?{q}")["response"]["docs"]
    return [d for d in docs if d.get("obo_id", "").split(":")[0].lower() == ontology] or docs


def ancestors(iri: str, ontology: str) -> list[str]:
    enc = urllib.parse.quote(urllib.parse.quote(iri, safe=""), safe="")
    d = _get(f"{OLS}/ontologies/{ontology}/terms/{enc}/hierarchicalAncestors?size=50")
    terms = d.get("_embedded", {}).get("terms", [])
    return [f"{t['obo_id']} {t['label']}" for t in terms
            if t.get("obo_id") and not t["obo_id"].startswith("BFO")]


def lookup_table(term: str, ontology: str = "rxno", rows: int = 5) -> str:
    ontology = ontology.lower()
    if ontology not in ONTOLOGIES:
        raise ValueError(f"ontology must be one of {', '.join(ONTOLOGIES)}")
    hits = search(term, ontology, rows)
    if not hits:
        return f"No {ontology.upper()} term matches {term!r}. Try a broader or more standard name."
    lines = [f"{ontology.upper()} ({ONTOLOGIES[ontology]}) matches for {term!r}:"]
    for i, h in enumerate(hits):
        desc = (h.get("description") or [""])[0]
        lines.append(f"  {h.get('obo_id', '?'):<14} {h.get('label', '')}")
        if desc:
            lines.append(f"  {'':<14} {desc[:220]}")
        if i == 0 and h.get("iri"):
            try:
                anc = ancestors(h["iri"], ontology)
                if anc:
                    lines.append(f"  {'':<14} parents: {' < '.join(anc[::-1])}")
            except Exception as e:  # ancestors are a nicety; the hit list still stands
                lines.append(f"  {'':<14} (parents unavailable: {type(e).__name__})")
    lines.append("Report the most specific term the chemistry actually supports, and its parent.")
    return "\n".join(lines)


@tool(
    "ontology_lookup",
    "Resolve a reaction or method name to a stable Royal Society of Chemistry ontology term: "
    "RXNO (named reactions, e.g. 'Suzuki coupling' -> RXNO:0000140), CHMO (analytical and "
    "synthetic methods and instruments), MOP (molecular processes), or ChEBI (reagent and "
    "solvent roles). Returns ID, label, definition and the parent chain of the best hit. Use "
    "it to name or classify a reaction step precisely, or to tag methods in an SI or route "
    "table. Sends only the term to EBI OLS4 over the network; never pass a structure. "
    "ontology: rxno (default), chmo, mop, chebi.",
    {"type": "object", "properties": {"term": {"type": "string"},
                                      "ontology": {"type": "string"},
                                      "rows": {"type": "integer"}},
     "required": ["term"]},
)
async def ontology_lookup(args: dict[str, Any]) -> dict[str, Any]:
    term = (args.get("term") or "").strip()
    if not term or _SMILES_LIKE.search(term):
        return {"content": [{"type": "text", "text":
                "ERROR: pass a reaction or method name in words, not a structure. Structures "
                "never go to outside services."}], "is_error": True}
    try:
        text = lookup_table(term, args.get("ontology") or "rxno", int(args.get("rows") or 5))
        return {"content": [{"type": "text", "text": text}]}
    except Exception as e:
        return {"content": [{"type": "text", "text": f"ERROR: {type(e).__name__}: {e}"}],
                "is_error": True}
