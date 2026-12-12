"""Tests for the structure tools.

The reference compound is the one that cost real money to get wrong: Fmoc-trans-4-(Boc-amino)-
D-proline, (2R,4S), CAS 1820570-42-0, InChIKey FJEXPICLVWOJSE-YCRPNKLZSA-N. Its cis epimer
(2S,4S) is CAS 221352-74-5 and is a different purchase.
"""

from __future__ import annotations

from claude_chemistry.tools.molecules import (
    compare,
    enumerate_stereoisomers,
    identity,
    ring_relationship,
    stereocenters,
    substructure,
)

TRANS_2R4S = "CC(C)(C)OC(=O)N[C@H]1C[C@H](C(=O)O)N(C(=O)OCC2c3ccccc3-c3ccccc32)C1"
CIS_2S4S = "CC(C)(C)OC(=O)N[C@H]1C[C@@H](C(=O)O)N(C(=O)OCC2c3ccccc3-c3ccccc32)C1"


def _body(result: dict) -> str:
    return result["content"][0]["text"]


async def _call(sdk_tool, args: dict) -> dict:
    """@tool wraps the function in an SdkMcpTool; the coroutine lives on .handler."""
    return await sdk_tool.handler(args)


async def test_identity_reports_inchikey_and_mass():
    out = _body(await _call(identity, {"smiles": TRANS_2R4S}))
    assert "FJEXPICLVWOJSE-YCRPNKLZSA-N" in out
    assert "C25H28N2O6" in out
    assert "452.5" in out or "452.19" in out


async def test_identity_rejects_garbage():
    result = await _call(identity, {"smiles": "this is not a smiles"})
    assert result.get("is_error") is True


async def test_stereocenters_finds_both_assigned():
    out = _body(await _call(stereocenters, {"smiles": TRANS_2R4S}))
    assert "stereocenters: 2" in out
    assert "UNASSIGNED" not in out


async def test_compare_calls_the_epimers_stereoisomers():
    out = _body(await _call(compare, {"smiles_a": TRANS_2R4S, "smiles_b": CIS_2S4S}))
    assert "stereoisomers" in out


async def test_compare_calls_a_molecule_identical_to_itself():
    out = _body(await _call(compare, {"smiles_a": TRANS_2R4S, "smiles_b": TRANS_2R4S}))
    assert "identical" in out


async def test_ring_relationship_separates_cis_from_trans():
    """C2 bears the carboxyl, C4 bears the carbamate N. Indices are from the canonical parse."""
    from rdkit import Chem

    patt = Chem.MolFromSmarts("[NX3]1[CH1]([CX3](=O)[OX2H1])[CH2][CH1]([NX3])[CH2]1")

    for smiles, expected in ((TRANS_2R4S, "trans"), (CIS_2S4S, "cis")):
        mol = Chem.MolFromSmiles(smiles)
        _n1, c2, c_acid, _o, _oh, _c3, c4, n4, _c5 = mol.GetSubstructMatch(patt)
        out = _body(
            await _call(ring_relationship, {
                    "smiles": smiles,
                    "ring_atom_a": c2,
                    "substituent_a": c_acid,
                    "ring_atom_b": c4,
                    "substituent_b": n4,
                }
            )
        )
        assert f"relationship: {expected}" in out


async def test_enumerate_finds_four_isomers():
    out = _body(await _call(enumerate_stereoisomers, {"smiles": TRANS_2R4S, "max_isomers": 16}))
    assert out.startswith("4 isomer(s)")
    assert "FJEXPICLVWOJSE-YCRPNKLZSA-N" in out


async def test_substructure_finds_the_carbamate():
    out = _body(await _call(substructure, {"smiles": TRANS_2R4S, "smarts": "[NX3]C(=O)O"}))
    assert "match(es)" in out
