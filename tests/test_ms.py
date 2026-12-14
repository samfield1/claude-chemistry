"""Mass tools. Cases are real SI lines from the NMR eval set (evals/nmr/data)."""

import asyncio

from claude_chemistry.tools.ms import (
    formula_search,
    hill,
    hrms_check,
    isotope_pattern,
    parse_adduct,
    parse_formula,
    structure_formula,
)

D02 = "Clc1cc2c(nn1)NCC21CC1"
D11 = "CC[Si](CC)(CC)C(C)S(=O)(=O)c1ccccc1"


def _run(args):
    return asyncio.run(hrms_check.handler(args))["content"][0]["text"]


def test_formula_counts_are_not_isotope_labels():
    assert parse_formula("C2H5") == {"C": 2, "H": 5}
    assert parse_formula("C13H20") == {"C": 13, "H": 20}
    assert hill(parse_formula("C18H2279BrNNaO4")) == "C18H22BrNNaO4"
    assert parse_formula("C6H481BrCl")["81Br"] == 1


def test_electron_corrected_mh():
    add = parse_adduct("[M+H]+")
    assert f"{add.mz(add.ion(structure_formula(D02))):.4f}" == "182.0480"


def test_wrong_ion_is_named():
    out = _run({"smiles": D11, "line": "HRMS (ESI) Calculated m/z [M+H]+ for [C12H19O2SSi]: "
                "255.08695, found: 255.08705"})
    assert "[M-C2H5]+" in out


def test_neutral_formula_printed_for_ion():
    out = _run({"smiles": D02, "adduct": "[M+H]+", "printed_formula": "C8H8ClN3"})
    assert "is the neutral" in out


def test_dibromo_isotope_pattern():
    pat = isotope_pattern(parse_formula("C6H4Br2"))
    assert [round(i) for _, i in pat[::2][:3]] == [51, 100, 49]


def test_formula_search_recovers_d02():
    out = "\n".join(formula_search(182.0478, "[M+H]+", 5, "CHNOCl", {"Cl": 1}))
    assert "C8H8ClN3" in out
