"""route_check on a two-step protection route of trans-4-hydroxy-L-proline."""

from claude_chemistry.tools.route import check

PRO = "O[C@@H]1C[C@@H](C(=O)O)NC1"
BOC = "O[C@@H]1C[C@@H](C(=O)O)N(C(=O)OC(C)(C)C)C1"
TBS = "CC(C)(C)[Si](C)(C)O[C@@H]1C[C@@H](C(=O)O)N(C(=O)OC(C)(C)C)C1"
EPI = "CC(C)(C)[Si](C)(C)O[C@H]1C[C@@H](C(=O)O)N(C(=O)OC(C)(C)C)C1"
BOC2O = "CC(C)(C)OC(=O)OC(=O)OC(C)(C)C"
TBSCL = "CC(C)(C)[Si](C)(C)Cl"


def test_good_route():
    out = "\n".join(check([{"reactants": [PRO], "reagents": [BOC2O], "product": BOC},
                           {"reactants": [BOC], "reagents": [TBSCL], "product": TBS}], TBS))
    assert "(+Boc)" in out and "(+TBS)" in out
    assert "OK    last product is the target" in out
    assert "ERROR" not in out


def test_missing_si_source_and_wrong_diastereomer():
    out = "\n".join(check([{"reactants": [PRO], "reagents": [BOC2O], "product": BOC},
                           {"reactants": [BOC], "product": TBS}], EPI))
    assert "Si in the product but in no reactant" in out
    assert "different stereochemistry" in out
