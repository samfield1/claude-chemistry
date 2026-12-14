"""SI linter and reaction table. Cases are real SI paragraphs with known problems
(evals/nmr/data/CURATION.md)."""

from claude_chemistry.tools.si import lint, reaction_rows

D02 = "Clc1cc2c(nn1)NCC21CC1"


def test_q_with_two_couplings_is_flagged():
    out = "\n".join(lint("1H NMR (500 MHz, DMSO-d6) δ 7.43 (s, 1H), 6.87 (s, 1H), 3.58 (s, 2H), "
                         "1.22 (q, J = 4.28, 3.46 Hz, 2H), 1.15 (q, J = 5.05, 4.26 Hz, 2H).\n"
                         "13C NMR (126 MHz, DMSO-d6) δ 164.7, 145.3, 141.5, 116.8, 51.6, 22.3, "
                         "19.2", D02))
    assert "a q needs 1" in out
    assert "13C: 7 lines = 7 distinct" in out


def test_integral_excess_is_an_error():
    out = "\n".join(lint("1H NMR (400 MHz, CDCl3) δ 7.30 (s, 5H), 2.40 (s, 3H).", "Cc1ccccc1"))
    assert "ERROR 1H integrals sum to 8 H; structure has 8" not in out
    assert "OK    1H integrals sum to 8 H" in out
    out = "\n".join(lint("1H NMR (400 MHz, CDCl3) δ 7.30 (s, 5H), 2.40 (s, 4H).", "Cc1ccccc1"))
    assert "ERROR 1H integrals sum to 9 H" in out


def test_reaction_table_volumes():
    out = "\n".join(reaction_rows([
        {"name": "ArBr", "smiles": "COc1ccc(Br)cc1", "equiv": 1, "mmol": 1.0, "density": 1.494},
        {"name": "base", "smiles": "[K+].[K+].[O-]C([O-])=O", "equiv": 3, "molarity": 2}], None))
    assert "125 µL" in out and "1.50 mL" in out
