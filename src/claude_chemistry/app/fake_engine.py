"""A scripted stand-in for `claude_chemistry.engine.Engine`, for UI development.

Speaks the same event protocol as the real engine (see `server.py`), with realistic pacing:
thinking, an `identity` tool call answered by the real RDKit tool, a `show_structure` call that
emits a `structure` event, then markdown text and usage. Nothing touches the network or a model.
"""

from __future__ import annotations

import asyncio
import time
import uuid
from collections.abc import AsyncIterator
from typing import Any

from claude_chemistry.tools.sketch import structure_payload

PROLINE = "O=C(O)[C@@H]1C[C@H](O)CN1"  # trans-4-hydroxy-L-proline, (2S,4R)


def _chunks(text: str, size: int = 12) -> list[str]:
    return [text[i : i + size] for i in range(0, len(text), size)]


class FakeSession:
    def __init__(self, title: str = "New chat") -> None:
        self.id = uuid.uuid4().hex[:12]
        self.title = title
        self.updated = time.time()
        self.delay = 0.02

    async def _pause(self, n: float = 1.0) -> None:
        await asyncio.sleep(self.delay * n)

    async def send(self, text: str, attachments: list[dict] | None = None) -> AsyncIterator[dict]:
        attachments = attachments or []
        if self.title == "New chat":
            self.title = (text.strip() or "Structure question")[:48]
        self.updated = time.time()

        structure = next((a for a in attachments if a.get("kind") == "structure"), None)
        smiles = (structure or {}).get("smiles") or PROLINE
        selected = (structure or {}).get("selected_atoms") or []

        thinking = (
            "The chemist wants me to look at this structure. I should not read stereo off the "
            "SMILES by eye; identity first, then draw it back with the relevant atoms marked "
            f"so we are pointing at the same thing. Selected atoms: {selected or 'none'}."
        )
        for c in _chunks(thinking, 18):
            yield {"type": "thinking_delta", "text": c}
            await self._pause()

        try:
            payload = structure_payload(
                smiles=None if structure and structure.get("molfile") else smiles,
                molfile=(structure or {}).get("molfile"),
                highlight_atoms=selected,
            )
        except Exception as exc:  # noqa: BLE001
            yield {"type": "error", "message": f"fake engine could not draw structure: {exc}"}
            yield {"type": "done", "stop_reason": "error"}
            return

        smiles = payload["smiles"]

        # Real tool, so the result text is what the model would actually see.
        from claude_chemistry.tools.molecules import identity

        tool_id = "toolu_" + uuid.uuid4().hex[:10]
        yield {"type": "tool_use", "id": tool_id, "name": "mcp__chem__identity",
               "input": {"smiles": smiles}}
        await self._pause(15)
        res = await identity.handler({"smiles": smiles})
        yield {"type": "tool_result", "id": tool_id, "name": "mcp__chem__identity",
               "text": res["content"][0]["text"], "is_error": bool(res.get("is_error"))}

        show_id = "toolu_" + uuid.uuid4().hex[:10]
        caption = "Your structure, as I read it" + (
            f" (atoms {', '.join(map(str, selected))} highlighted)" if selected else ""
        )
        yield {"type": "tool_use", "id": show_id, "name": "mcp__chem__show_structure",
               "input": {"smiles": payload["smiles"], "caption": caption,
                         "highlight_atoms": payload["highlight_atoms"]}}
        await self._pause(8)
        yield {"type": "tool_result", "id": show_id, "name": "mcp__chem__show_structure",
               "text": f"shown to the chemist\ncanonical SMILES : {payload['smiles']}",
               "is_error": False}
        yield {"type": "structure", "caption": caption, **payload}

        reply = (
            "Here is what the identity tool reports for the structure you "
            f"{'drew' if structure else 'asked about'}:\n\n"
            f"- **Canonical SMILES:** `{payload['smiles']}`\n"
            "- Formula, mass and InChIKey are in the tool card above; I am not quoting them "
            "from memory.\n\n"
            "I drew it back so we agree on atom numbering. If the stereochemistry at C4 is "
            "what you care about, the next step is `ring_relationship` on the ring atoms, "
            "since **CIP letters do not answer cis/trans on a ring**.\n\n"
            "| step | tool | why |\n|---|---|---|\n"
            "| 1 | `identity` | canonical form |\n"
            "| 2 | `ring_relationship` | cis/trans by geometry |\n\n"
            "*(This reply comes from the fake engine.)*"
        )
        for c in _chunks(reply, 10):
            yield {"type": "text_delta", "text": c}
            await self._pause()

        yield {"type": "usage", "input_tokens": 4210, "output_tokens": 388}
        yield {"type": "done", "stop_reason": "end_turn"}


class FakeEngine:
    label = "Fake engine (no model)"

    def __init__(self, config: Any = None) -> None:
        self._sessions: dict[str, FakeSession] = {}

    def new_session(self) -> FakeSession:
        s = FakeSession()
        self._sessions[s.id] = s
        return s

    def load_session(self, session_id: str) -> FakeSession:
        return self._sessions[session_id]

    def list_sessions(self) -> list[dict]:
        rows = sorted(self._sessions.values(), key=lambda s: s.updated, reverse=True)
        return [{"id": s.id, "title": s.title, "updated": s.updated} for s in rows]
