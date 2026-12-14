"""Structure exchange between Claude and the chemist.

`show_structure` is how the model puts a drawn structure in front of the chemist. The tool
validates the structure with RDKit and tells the model what it is about to show; the app layer
watches for the tool call and renders `structure_payload(...)` inline, with an "Open in sketcher"
action that loads the molfile into Ketcher.

Atom indices are 0-based and follow molfile atom order, which is also RDKit order and Ketcher's
order for a molfile it loaded. That keeps highlights, chemist selections, and NMR assignments
pointing at the same atoms. Offline; nothing leaves the machine.
"""

from __future__ import annotations

from typing import Any

from claude_agent_sdk import tool
from rdkit import Chem
from rdkit.Chem import AllChem, rdMolDescriptors
from rdkit.Chem.Draw import rdMolDraw2D


def _mol_from(smiles: str | None, molfile: str | None) -> Chem.Mol:
    if molfile:
        mol = Chem.MolFromMolBlock(molfile, removeHs=False)
        if mol is None:
            raise ValueError("RDKit could not parse the molfile")
        return mol
    if smiles:
        mol = Chem.MolFromSmiles(smiles)
        if mol is None:
            raise ValueError(f"RDKit could not parse SMILES: {smiles!r}")
        return mol
    raise ValueError("give either smiles or molfile")


def _highlights(mol: Chem.Mol, raw: Any) -> list[int]:
    if not raw:
        return []
    if isinstance(raw, str):
        raw = [int(x) for x in raw.replace(",", " ").split()]
    atoms = [int(i) for i in raw]
    bad = [i for i in atoms if not 0 <= i < mol.GetNumAtoms()]
    if bad:
        raise ValueError(f"atom indices out of range 0..{mol.GetNumAtoms() - 1}: {bad}")
    return atoms


def structure_payload(
    smiles: str | None = None,
    molfile: str | None = None,
    highlight_atoms: Any = None,
    size: tuple[int, int] = (360, 260),
) -> dict[str, Any]:
    """Everything the UI needs to show a structure: canonical SMILES, molfile, SVG."""
    mol = _mol_from(smiles, molfile)
    atoms = _highlights(mol, highlight_atoms)
    if mol.GetNumConformers() == 0:
        AllChem.Compute2DCoords(mol)
    drawer = rdMolDraw2D.MolDraw2DSVG(*size)
    opts = drawer.drawOptions()
    opts.clearBackground = False
    opts.addStereoAnnotation = True
    rdMolDraw2D.PrepareAndDrawMolecule(drawer, mol, highlightAtoms=atoms)
    drawer.FinishDrawing()
    return {
        "smiles": Chem.MolToSmiles(mol),
        "molfile": Chem.MolToMolBlock(mol),
        "svg": drawer.GetDrawingText(),
        "highlight_atoms": atoms,
    }


def describe_atoms(mol: Chem.Mol, atoms: list[int]) -> str:
    """One line per atom, so the model can confirm it is pointing at what it means."""
    rows = []
    for i in atoms:
        a = mol.GetAtomWithIdx(i)
        nbrs = ",".join(str(n.GetIdx()) for n in a.GetNeighbors())
        rows.append(f"  atom {i:>3}  {a.GetSymbol():<2}  H{a.GetTotalNumHs()}  bonded to {nbrs}")
    return "\n".join(rows)


@tool(
    "show_structure",
    "Draw a structure in the conversation for the chemist, optionally highlighting atoms "
    "(0-based indices in SMILES/molfile atom order). Use this whenever you propose, correct, or "
    "point at a structure, instead of only writing SMILES. Give smiles or molfile.",
    {
        "type": "object",
        "properties": {
            "smiles": {"type": "string"},
            "molfile": {"type": "string"},
            "caption": {"type": "string"},
            "highlight_atoms": {"type": "array", "items": {"type": "integer"}},
        },
    },
)
async def show_structure(args: dict[str, Any]) -> dict[str, Any]:
    try:
        payload = structure_payload(
            args.get("smiles"), args.get("molfile"), args.get("highlight_atoms")
        )
        mol = Chem.MolFromSmiles(payload["smiles"])
        lines = [
            "shown to the chemist",
            f"canonical SMILES : {payload['smiles']}",
            f"formula          : {rdMolDescriptors.CalcMolFormula(mol)}",
        ]
        if payload["highlight_atoms"]:
            src = _mol_from(args.get("smiles"), args.get("molfile"))
            lines.append("highlighted atoms:")
            lines.append(describe_atoms(src, payload["highlight_atoms"]))
        return {"content": [{"type": "text", "text": "\n".join(lines)}]}
    except Exception as exc:  # noqa: BLE001 - surfaced to the model as a tool error
        return {"content": [{"type": "text", "text": f"ERROR: {exc}"}], "is_error": True}


SKETCH_TOOLS = [show_structure]
SKETCH_TOOL_NAMES = ["mcp__chem__show_structure"]
