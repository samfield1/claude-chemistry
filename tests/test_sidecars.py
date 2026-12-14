"""Sidecar tools and the HPC layer. Env-backed tests skip when the env is not installed."""

from __future__ import annotations

import pytest

from claude_chemistry import hpc, sidecar
from claude_chemistry.tools import hpc_tools, sidecars


def needs(tool: str):
    return pytest.mark.skipif(sidecar.env_python(tool) is None, reason=f"{tool} env not installed")


def text(r) -> str:
    return r["content"][0]["text"]


def test_bond_changes_lists_leaving_groups():
    mapped = ("Br[c:5]1[cH:6][cH:7][cH:8][cH:9][cH:10]1.OB(O)[c:4]1[cH:3][cH:2][cH:1][cH:12]"
              "[cH:11]1>>[cH:1]1[cH:2][cH:3][c:4](-[c:5]2[cH:6][cH:7][cH:8][cH:9][cH:10]2)"
              "[cH:11][cH:12]1")
    ch = sidecars._bond_changes(mapped)
    assert "formed  C4-C5" in ch
    assert any("C5-Br (leaving group)" in c for c in ch)
    assert any("C4-B (leaving group)" in c for c in ch)


def test_bond_order_change():
    ch = sidecars._bond_changes("[O:1]=[C:2]1[CH2:3][CH2:4][CH2:5][CH2:6][CH2:7]1>>"
                                "[OH:1][CH:2]1[CH2:3][CH2:4][CH2:5][CH2:6][CH2:7]1")
    assert ch == ["order   O1-C2 2->1"]


def test_symmetry_groups_ignore_ring_stereo():
    from rdkit import Chem
    g = sidecars._groups(Chem.MolFromSmiles("CC(C)(C)[C@H]1CC[C@@H](O)CC1"))
    assert sorted(len(v) for v in g.values()) == [1, 1, 1, 1, 2, 2, 3]


def test_dp5_nmr_description():
    d = hpc_tools.nmr_description([20.9, 65.7], [1.0])
    assert d == "20.90(any),65.70(any)\n\n1.00(any)\n"


def test_dp5_solvent_names():
    assert hpc_tools.SOLVENTS["cdcl3"] == "chloroform"
    assert hpc_tools.SOLVENTS["dmso-d6"] == "dmso"


def test_slurm_header():
    h = hpc._header({"account": "grads", "partition": "shared"}, "dp5-x", 8, 24, 12.5, None)
    assert "#SBATCH --account=grads" in h
    assert "#SBATCH --time=12:30:00" in h
    assert "#SBATCH --cpus-per-task=8" in h


async def test_dp5_submit_rejects_bad_input(monkeypatch):
    monkeypatch.setattr(hpc, "require_config", lambda: {"host": "x", "apps": {"dp5": {
        "python": "p", "src": "s"}}})
    r = await hpc_tools.dp5_submit.handler({"candidates": "CCO", "carbon": "", "proton": "",
                                            "solvent": "CDCl3", "dft_opt": False})
    assert r.get("is_error") and "shifts" in text(r)
    r = await hpc_tools.dp5_submit.handler({"candidates": "CCO", "carbon": "58.0", "proton": "",
                                            "solvent": "lava", "dft_opt": False})
    assert r.get("is_error") and "solvent" in text(r)


async def test_missing_env_is_a_tool_error(monkeypatch):
    monkeypatch.setattr(sidecar, "env_python", lambda tool: None)
    r = await sidecars.iupac_name.handler({"smiles": "CCO"})
    assert r.get("is_error") and "sidecar setup names" in text(r)


@needs("names")
async def test_iupac_name_roundtrip():
    r = await sidecars.iupac_name.handler({"smiles": "C[C@H](O)CC"})
    assert "(2S)-butan-2-ol" in text(r) and "pin_verified" in text(r)
    r = await sidecars.name_to_structure.handler({"names": "(2S)-butan-2-ol"})
    from rdkit import Chem
    assert Chem.MolToInchiKey(Chem.MolFromSmiles("C[C@H](O)CC")) in text(r)


@needs("rxnmapper")
async def test_atom_map_esterification():
    r = await sidecars.atom_map.handler({"reactions": "CC(=O)O.OCC>>CC(=O)OCC"})
    assert "formed" in text(r) and "confidence" in text(r)


@needs("simply2d")
async def test_simply2d_carbinol_carbon():
    r = await sidecars.nmr_predict_ml.handler({"smiles": "CC(C)(C)[C@H]1CC[C@@H](O)CC1",
                                               "solvent": "CDCl3", "nuclei": "13C"})
    first = text(r).splitlines()[3].split()
    assert 65 < float(first[0]) < 75 and first[1] == "C7"


def test_retro_formatters():
    r = {"solved": True, "nodes": 42, "model": "RetroChimera", "stock_size": 17,
         "routes": [{"steps": 1, "reactions": [{"smiles": "A.B>>C", "depth": 1,
                                                "probability": 0.9}],
                     "leaves": [{"smiles": "A", "in_stock": True},
                                {"smiles": "B", "in_stock": False}]}]}
    t = sidecars._fmt_chimera("C", r)
    assert "RetroChimera" in t and "step 1: A.B>>C  p=0.9" in t and "B (NOT in stock)" in t


async def test_retrosynthesis_picks_engine(monkeypatch):
    calls = {}

    async def fake_run(tool, req, **kw):
        calls["tool"] = tool
        return {"solved": False, "nodes": 0, "model": "RetroChimera", "stock_size": 1,
                "routes": []}

    monkeypatch.setattr(sidecar, "run", fake_run)
    monkeypatch.setattr(sidecar, "env_python", lambda tool: "/x" if tool == "syntheseus" else None)
    await sidecars.retrosynthesis.handler({"smiles": "CCO", "time_limit": 10, "engine": ""})
    assert calls["tool"] == "syntheseus"
    await sidecars.retrosynthesis.handler({"smiles": "CCO", "time_limit": 10,
                                           "engine": "aizynth"})
    assert calls["tool"] == "aizynth"
