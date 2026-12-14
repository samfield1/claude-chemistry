"""sciquest_check: the offline half (dedupe, naming, ordering). CAS resolution is network."""
from __future__ import annotations

import pytest

from claude_chemistry.tools.sciquest import _CAS, sciquest_check

LEAVES = "OB(O)c1ccc(C)cc1\nBrc1ccccc1\nnot a smiles\nc1ccc(Br)cc1\n"


async def _run(args: dict) -> str:
    return (await sciquest_check.handler(args))["content"][0]["text"]


@pytest.mark.asyncio
async def test_dedupes_and_flags_unparsable():
    out = await _run({"smiles": LEAVES})
    # bromobenzene appears twice, written two ways; it is one leaf
    assert "2 distinct leaf/leaves from 4 line(s)" in out
    assert "1 unparsable" in out
    assert out.count("search SciQuest for:") == 2


@pytest.mark.asyncio
async def test_sorted_by_size_and_never_orders():
    out = await _run({"smiles": LEAVES})
    assert out.index("Cc1ccc(B(O)O)cc1") < out.index("Brc1ccccc1")  # 10 heavy atoms before 7
    assert "Read-only, no carts." in out
    assert "CAS" not in out  # resolve_cas off means no network lookup happened


@pytest.mark.asyncio
async def test_empty_input_is_an_error():
    r = await sciquest_check.handler({"smiles": "   \n "})
    assert r["is_error"]


def test_cas_pattern():
    assert _CAS.fullmatch("108-86-1") and _CAS.fullmatch("5720-05-8")
    assert not _CAS.fullmatch("1-2-3") and not _CAS.fullmatch("108-86-12")
