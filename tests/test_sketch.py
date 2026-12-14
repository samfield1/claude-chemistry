"""Tests for structure exchange: show_structure and the UI payload."""

from __future__ import annotations

from rdkit import Chem

from claude_chemistry.tools.molecules import TOOL_NAMES
from claude_chemistry.tools.sketch import show_structure, structure_payload

TRANS_2R4S = "CC(C)(C)OC(=O)N[C@H]1C[C@H](C(=O)O)N(C(=O)OCC2c3ccccc3-c3ccccc32)C1"


async def test_show_structure_canonicalizes_and_describes_highlights():
    out = await show_structure.handler({"smiles": TRANS_2R4S, "highlight_atoms": [8, 10]})
    text = out["content"][0]["text"]
    assert not out.get("is_error")
    assert "C25H28N2O6" in text
    assert "atom   8  C   H1" in text and "atom  10  C   H1" in text


async def test_show_structure_rejects_bad_input():
    out = await show_structure.handler({"smiles": "not a smiles"})
    assert out["is_error"] is True
    out = await show_structure.handler({"smiles": "CCO", "highlight_atoms": [5]})
    assert out["is_error"] is True and "out of range" in out["content"][0]["text"]


def test_payload_molfile_round_trip_preserves_atom_order_and_stereo():
    p = structure_payload(TRANS_2R4S, highlight_atoms=[7])
    assert p["svg"].startswith("<?xml") and "<svg" in p["svg"]
    back = Chem.MolFromMolBlock(p["molfile"])
    assert Chem.MolToInchiKey(back) == "FJEXPICLVWOJSE-YCRPNKLZSA-N"
    src = Chem.MolFromSmiles(TRANS_2R4S)
    assert [a.GetSymbol() for a in back.GetAtoms()] == [a.GetSymbol() for a in src.GetAtoms()]


def test_registered():
    assert "mcp__chem__show_structure" in TOOL_NAMES
