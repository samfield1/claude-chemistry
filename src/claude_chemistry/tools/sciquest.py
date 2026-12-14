"""Turn a route's leaves into a SciQuest shopping list.

Retrosynthesis searches against the public ZINC in-stock set, which answers "is this a known
building block", not "can Scripps order it, for how much, by when". That second question is a
SciQuest (Jaggaer) search behind Entra SSO, so it belongs to the ``sciquest`` skill and its
browser. What this tool does is everything up to that point, in one call: deduplicate the
leaves, name each one, and hand back the search terms in the order worth searching.

NETWORK: off by default. ``resolve_cas`` makes one PubChem lookup per leaf to get a CAS
number, because supplier names disagree and CAS is what actually finds a product. That sends
the leaf SMILES to https://pubchem.ncbi.nlm.nih.gov, a public read-only service. Use it for
catalog building blocks, which are published compounds by definition; a leaf that comes back
unknown to PubChem has still been sent, so leave it off for anything unpublished and search by
the offline name instead.
"""

from __future__ import annotations

import json
import re
import urllib.parse
import urllib.request
from typing import Any

from claude_agent_sdk import tool
from rdkit import Chem
from rdkit.Chem import Descriptors, rdMolDescriptors

from claude_chemistry import sidecar

PUBCHEM = "https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound"
_CAS = re.compile(r"^\d{2,7}-\d\d-\d$")


def _post(path: str, data: dict[str, str]) -> dict:
    req = urllib.request.Request(
        f"{PUBCHEM}/{path}", data=urllib.parse.urlencode(data).encode(),
        headers={"Accept": "application/json", "User-Agent": "claude-chemistry"})
    with urllib.request.urlopen(req, timeout=25) as r:
        return json.load(r)


def _get(path: str) -> dict:
    req = urllib.request.Request(f"{PUBCHEM}/{path}",
                                 headers={"Accept": "application/json",
                                          "User-Agent": "claude-chemistry"})
    with urllib.request.urlopen(req, timeout=25) as r:
        return json.load(r)


def cas_for(smiles: str) -> tuple[str | None, list[str], int | None]:
    """(best CAS, other CAS numbers, PubChem CID). Network."""
    try:
        cids = _post("smiles/cids/JSON", {"smiles": smiles})["IdentifierList"]["CID"]
    except Exception:  # noqa: BLE001 - no CID, a 404, or no network: all mean "unresolved"
        return None, [], None
    cid = cids[0] if cids and cids[0] else None
    if not cid:
        return None, [], None
    try:
        syn = _get(f"cid/{cid}/synonyms/JSON")["InformationList"]["Information"][0]["Synonym"]
    except Exception:  # noqa: BLE001
        return None, [], cid
    nums = [s for s in syn if _CAS.fullmatch(s)]
    return (nums[0] if nums else None), nums[1:6], cid


@tool(
    "sciquest_check",
    "Prepare a commercial-availability check for the leaves of a route: deduplicates them, names "
    "each one offline (Orthonym), and returns the search terms sorted by how likely they are to "
    "be the expensive step. resolve_cas true adds a CAS number per leaf from PubChem (network; "
    "catalog building blocks only). It does NOT search SciQuest and never orders anything: take "
    "the terms to the sciquest skill, which drives the browser, for supplier, pack size and "
    "price. ZINC in-stock is not the same as orderable at Scripps.",
    {"smiles": str, "resolve_cas": bool},
)
async def sciquest_check(args: dict[str, Any]) -> dict[str, Any]:
    raw = [x.strip() for x in args["smiles"].strip().splitlines() if x.strip()]
    if not raw:
        return {"content": [{"type": "text", "text": "ERROR: no leaves given"}], "is_error": True}
    seen: dict[str, str] = {}
    bad: list[str] = []
    for s in raw:
        mol = Chem.MolFromSmiles(s)
        if mol is None:
            bad.append(s)
            continue
        seen.setdefault(Chem.MolToSmiles(mol), s)
    if not seen:
        return {"content": [{"type": "text", "text": f"ERROR: no parsable SMILES in {len(raw)} "
                                                     f"line(s)"}], "is_error": True}
    canon = list(seen)
    names: dict[str, str] = {}
    try:
        r = await sidecar.run("names", {"op": "name", "smiles": canon}, timeout=300)
        for x in r["results"]:
            if x.get("name"):
                names[x["smiles"]] = x["name"]
    except Exception as exc:  # noqa: BLE001 - a name is a convenience, not the answer
        names["_error"] = str(exc)
    rows = []
    for smi in canon:
        mol = Chem.MolFromSmiles(smi)
        rows.append({"smiles": smi, "mw": Descriptors.MolWt(mol),
                     "formula": rdMolDescriptors.CalcMolFormula(mol),
                     "heavy": mol.GetNumHeavyAtoms(),
                     "name": names.get(smi, ""), "cas": None, "alt": [], "cid": None})
    if args.get("resolve_cas"):
        for row in rows:
            row["cas"], row["alt"], row["cid"] = cas_for(row["smiles"])
    rows.sort(key=lambda r: -r["heavy"])  # the big leaf is where the money goes
    out = [f"{len(canon)} distinct leaf/leaves from {len(raw)} line(s)"
           + (f"; {len(bad)} unparsable: {', '.join(bad[:3])}" if bad else "")]
    for i, r in enumerate(rows, 1):
        out.append(f"\n{i}. {r['smiles']}")
        out.append(f"   {r['formula']}  MW {r['mw']:.1f}  {r['heavy']} heavy atoms")
        if r["name"]:
            out.append(f"   name: {r['name']}")
        if args.get("resolve_cas"):
            if r["cas"]:
                alt = f" (also {', '.join(r['alt'])})" if r["alt"] else ""
                out.append(f"   CAS {r['cas']}{alt}  PubChem CID {r['cid']}")
            elif r["cid"]:
                out.append(f"   PubChem CID {r['cid']}, no CAS in its synonyms")
            else:
                out.append("   not found in PubChem: likely not a catalog compound")
        out.append(f"   search SciQuest for: {r['cas'] or r['name'] or r['smiles']}")
    if names.get("_error"):
        out.append(f"\n(names unavailable: {names['_error']})")
    out.append("\nNext step is not automatic: load the sciquest skill and search these terms in "
               "the browser for supplier, part number, pack size and price. Read-only, no carts.")
    return {"content": [{"type": "text", "text": "\n".join(out)}]}


SCIQUEST_TOOLS = [sciquest_check]
