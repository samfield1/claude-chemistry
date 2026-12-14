"""RDKit-backed structure tools, exposed to the agent as an in-process MCP server.

Every tool here is deterministic, offline, and cheap. The point is that the model never has to
recall a formula, a mass, an InChIKey, or a stereodescriptor: it asks.

Nothing in this module sends a structure anywhere. Unpublished structures stay local.
"""

from __future__ import annotations

from typing import Any

import numpy as np
from claude_agent_sdk import create_sdk_mcp_server, tool
from rdkit import Chem, RDLogger
from rdkit.Chem import AllChem, Descriptors, rdCIPLabeler, rdMolDescriptors

RDLogger.DisableLog("rdApp.*")


def _parse(smiles: str) -> Chem.Mol:
    mol = Chem.MolFromSmiles(smiles)
    if mol is None:
        raise ValueError(f"RDKit could not parse SMILES: {smiles!r}")
    return mol


def _text(body: str) -> dict[str, Any]:
    return {"content": [{"type": "text", "text": body}]}


def _error(exc: Exception) -> dict[str, Any]:
    return {"content": [{"type": "text", "text": f"ERROR: {exc}"}], "is_error": True}


@tool(
    "identity",
    "Canonicalize a SMILES and report formula, molecular weight, exact mass, and InChIKey. "
    "Use this before stating any of those values.",
    {"smiles": str},
)
async def identity(args: dict[str, Any]) -> dict[str, Any]:
    try:
        mol = _parse(args["smiles"])
        hbd = rdMolDescriptors.CalcNumHBD(mol)
        hba = rdMolDescriptors.CalcNumHBA(mol)
        lines = [
            f"canonical SMILES : {Chem.MolToSmiles(mol)}",
            f"formula          : {rdMolDescriptors.CalcMolFormula(mol)}",
            f"molecular weight : {Descriptors.MolWt(mol):.2f}",
            f"exact mass       : {Descriptors.ExactMolWt(mol):.5f}",
            f"InChIKey         : {Chem.MolToInchiKey(mol)}",
            f"heavy atoms      : {mol.GetNumHeavyAtoms()}",
            f"rings            : {rdMolDescriptors.CalcNumRings(mol)}",
            f"rotatable bonds  : {rdMolDescriptors.CalcNumRotatableBonds(mol)}",
            f"HBD / HBA        : {hbd} / {hba}",
            f"TPSA             : {rdMolDescriptors.CalcTPSA(mol):.1f}",
        ]
        return _text("\n".join(lines))
    except Exception as exc:  # noqa: BLE001 - surfaced to the model as a tool error
        return _error(exc)


@tool(
    "stereocenters",
    "List every stereocenter and stereo double bond with its CIP descriptor, flagging any that "
    "are unassigned. Use this instead of reading @/@@ out of a SMILES.",
    {"smiles": str},
)
async def stereocenters(args: dict[str, Any]) -> dict[str, Any]:
    try:
        mol = _parse(args["smiles"])
        Chem.AssignStereochemistry(mol, cleanIt=True, force=True, flagPossibleStereoCenters=True)
        rdCIPLabeler.AssignCIPLabels(mol)

        rows: list[str] = []
        for idx, label in Chem.FindMolChiralCenters(
            mol, includeUnassigned=True, useLegacyImplementation=False
        ):
            atom = mol.GetAtomWithIdx(idx)
            cip = atom.GetPropsAsDict().get("_CIPCode")
            state = f"{cip}" if cip else f"UNASSIGNED (possible: {label})"
            rows.append(f"  atom {idx:>3} {atom.GetSymbol():<2}  {state}")

        bonds: list[str] = []
        for bond in mol.GetBonds():
            if bond.GetStereo() != Chem.BondStereo.STEREONONE:
                bonds.append(
                    f"  bond {bond.GetBeginAtomIdx()}-{bond.GetEndAtomIdx()}  "
                    f"{bond.GetStereo().name}"
                )

        out = [f"stereocenters: {len(rows)}"]
        out.extend(rows or ["  none"])
        out.append(f"stereo bonds: {len(bonds)}")
        out.extend(bonds or ["  none"])
        return _text("\n".join(out))
    except Exception as exc:  # noqa: BLE001
        return _error(exc)


@tool(
    "ring_relationship",
    "Decide whether two ring substituents are cis or trans by embedding the molecule in 3D and "
    "measuring which face each sits on. CIP letters alone do not answer this. Give the two ring "
    "atom indices that bear the substituents, and the index of the substituent atom on each.",
    {"smiles": str, "ring_atom_a": int, "substituent_a": int, "ring_atom_b": int,
     "substituent_b": int},
)
async def ring_relationship(args: dict[str, Any]) -> dict[str, Any]:
    try:
        mol = _parse(args["smiles"])
        ra, sa = int(args["ring_atom_a"]), int(args["substituent_a"])
        rb, sb = int(args["ring_atom_b"]), int(args["substituent_b"])

        ring_info = mol.GetRingInfo()
        ring = next(
            (r for r in ring_info.AtomRings() if ra in r and rb in r),
            None,
        )
        if ring is None:
            return _text(f"atoms {ra} and {rb} are not in a common ring")

        molh = Chem.AddHs(mol)
        if AllChem.EmbedMolecule(molh, randomSeed=0xC0FFEE) != 0:
            return _text("3D embedding failed, so cis/trans could not be determined")
        AllChem.MMFFOptimizeMolecule(molh)
        conf = molh.GetConformer()

        pos = lambda i: np.array(list(conf.GetAtomPosition(i)))
        ring_pts = np.array([pos(i) for i in ring])
        normal = np.linalg.svd(ring_pts - ring_pts.mean(axis=0))[2][2]
        side_a = float(np.dot(pos(sa) - pos(ra), normal))
        side_b = float(np.dot(pos(sb) - pos(rb), normal))
        rel = "cis" if side_a * side_b > 0 else "trans"

        return _text(
            f"relationship: {rel}\n"
            f"ring size   : {len(ring)}\n"
            f"projections : {side_a:+.3f} and {side_b:+.3f} along the ring normal\n"
            f"method      : ETKDG embed, MMFF optimize, SVD ring plane, sign of the dot product"
        )
    except Exception as exc:  # noqa: BLE001
        return _error(exc)


@tool(
    "compare",
    "Compare two SMILES. Reports whether they are the same compound, enantiomers, "
    "diastereomers, or different constitutions, using InChIKey layers.",
    {"smiles_a": str, "smiles_b": str},
)
async def compare(args: dict[str, Any]) -> dict[str, Any]:
    try:
        a, b = _parse(args["smiles_a"]), _parse(args["smiles_b"])
        ka, kb = Chem.MolToInchiKey(a), Chem.MolToInchiKey(b)
        flat_a = Chem.MolToSmiles(Chem.MolFromSmiles(Chem.MolToSmiles(a, isomericSmiles=False)))
        flat_b = Chem.MolToSmiles(Chem.MolFromSmiles(Chem.MolToSmiles(b, isomericSmiles=False)))

        if ka == kb:
            verdict = "identical (same InChIKey)"
        elif flat_a != flat_b:
            verdict = "different constitution"
        elif ka.split("-")[0] == kb.split("-")[0] and ka[-1] != kb[-1]:
            verdict = "same skeleton and stereo layer, different protonation or isotope"
        else:
            verdict = "stereoisomers (same constitution, different stereochemistry)"

        return _text(
            f"verdict : {verdict}\nA : {ka}  {Chem.MolToSmiles(a)}\n"
            f"B : {kb}  {Chem.MolToSmiles(b)}"
        )
    except Exception as exc:  # noqa: BLE001
        return _error(exc)


@tool(
    "enumerate_stereoisomers",
    "Enumerate every stereoisomer of a structure with CIP labels and InChIKeys. Use it to find "
    "which isomer a described configuration corresponds to, and to see what else is on the "
    "catalog shelf under the same connectivity.",
    {"smiles": str, "max_isomers": int},
)
async def enumerate_stereoisomers(args: dict[str, Any]) -> dict[str, Any]:
    try:
        from rdkit.Chem.rdEnumerateStereoisomers import (
            StereoEnumerationOptions,
            StereoisomerEnumerator,
        )

        enumerate_fn = lambda m, o: StereoisomerEnumerator(m, o)
    except ImportError:  # older RDKit
        from rdkit.Chem.EnumerateStereoisomers import (  # type: ignore[no-redef]
            EnumerateStereoisomers,
            StereoEnumerationOptions,
        )

        enumerate_fn = lambda m, o: EnumerateStereoisomers(m, options=o)

    try:
        mol = _parse(args["smiles"])
        cap = int(args.get("max_isomers") or 16)
        opts = StereoEnumerationOptions(maxIsomers=cap, onlyUnassigned=False)

        rows: list[str] = []
        for iso in enumerate_fn(mol, opts):
            smi = Chem.MolToSmiles(iso)
            m = Chem.MolFromSmiles(smi)
            rdCIPLabeler.AssignCIPLabels(m)
            labels = [
                f"{idx}{m.GetAtomWithIdx(idx).GetPropsAsDict().get('_CIPCode', '?')}"
                for idx, _ in Chem.FindMolChiralCenters(m, useLegacyImplementation=False)
            ]
            rows.append(f"  ({', '.join(labels)})  {Chem.MolToInchiKey(m)}  {smi}")

        return _text(f"{len(rows)} isomer(s), cap {cap}\n" + "\n".join(rows))
    except Exception as exc:  # noqa: BLE001
        return _error(exc)


@tool(
    "substructure",
    "Test whether a SMARTS pattern is present, and report every match. Use it for functional "
    "group checks and for locating the atoms a transformation would touch.",
    {"smiles": str, "smarts": str},
)
async def substructure(args: dict[str, Any]) -> dict[str, Any]:
    try:
        mol = _parse(args["smiles"])
        patt = Chem.MolFromSmarts(args["smarts"])
        if patt is None:
            raise ValueError(f"invalid SMARTS: {args['smarts']!r}")
        matches = mol.GetSubstructMatches(patt)
        if not matches:
            return _text("no match")
        body = "\n".join(f"  {m}" for m in matches)
        return _text(f"{len(matches)} match(es), atom indices:\n{body}")
    except Exception as exc:  # noqa: BLE001
        return _error(exc)


# Imported late: sketch.py shares nothing with the helpers above, and the registry lives here.
from claude_chemistry.tools.hpc_tools import dp5_submit, hpc_jobs
from claude_chemistry.tools.mnova import mnova_predict
from claude_chemistry.tools.ms import formula_search_tool, hrms_check, ms_assign
from claude_chemistry.tools.nmrdb import nmr_environments, nmr_shift_lookup
from claude_chemistry.tools.nmrproc import nmr_process
from claude_chemistry.tools.ontology import ontology_lookup
from claude_chemistry.tools.route import route_check
from claude_chemistry.tools.sciquest import sciquest_check
from claude_chemistry.tools.si import reaction_table, si_check
from claude_chemistry.tools.sidecars import (
    atom_map,
    iupac_name,
    name_to_structure,
    nmr_predict_ml,
    retrosynthesis,
    structure_from_image,
)
from claude_chemistry.tools.sketch import show_structure

CHEMISTRY_TOOLS = [
    identity,
    stereocenters,
    ring_relationship,
    compare,
    enumerate_stereoisomers,
    substructure,
    show_structure,
    nmr_shift_lookup,
    nmr_environments,
    ontology_lookup,
    hrms_check,
    ms_assign,
    formula_search_tool,
    nmr_process,
    si_check,
    reaction_table,
    route_check,
    mnova_predict,
    nmr_predict_ml,
    iupac_name,
    name_to_structure,
    atom_map,
    retrosynthesis,
    sciquest_check,
    structure_from_image,
    dp5_submit,
    hpc_jobs,
]

#: Tool names as the agent sees them, for ``allowed_tools``.
TOOL_NAMES = [
    "mcp__chem__identity",
    "mcp__chem__stereocenters",
    "mcp__chem__ring_relationship",
    "mcp__chem__compare",
    "mcp__chem__enumerate_stereoisomers",
    "mcp__chem__substructure",
    "mcp__chem__show_structure",
    "mcp__chem__nmr_shift_lookup",
    "mcp__chem__nmr_environments",
    "mcp__chem__ontology_lookup",
    "mcp__chem__hrms_check",
    "mcp__chem__ms_assign",
    "mcp__chem__formula_search",
    "mcp__chem__nmr_process",
    "mcp__chem__si_check",
    "mcp__chem__reaction_table",
    "mcp__chem__route_check",
    "mcp__chem__mnova_predict",
    "mcp__chem__nmr_predict_ml",
    "mcp__chem__iupac_name",
    "mcp__chem__name_to_structure",
    "mcp__chem__atom_map",
    "mcp__chem__retrosynthesis",
    "mcp__chem__sciquest_check",
    "mcp__chem__structure_from_image",
    "mcp__chem__dp5_submit",
    "mcp__chem__hpc_jobs",
]


def chemistry_server():
    """Build the in-process MCP server that carries the structure tools."""
    return create_sdk_mcp_server(name="chem", version="0.1.0", tools=CHEMISTRY_TOOLS)
