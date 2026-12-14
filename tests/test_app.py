"""Smoke tests for the desktop UI server against the fake engine."""

from __future__ import annotations

import pytest
from starlette.testclient import TestClient
from starlette.websockets import WebSocketDisconnect

from claude_chemistry.app.fake_engine import FakeEngine
from claude_chemistry.app.server import ServerThread, create_app

TOKEN = "test-token"
HOST = {"host": "127.0.0.1"}


@pytest.fixture
def client() -> TestClient:
    engine = FakeEngine()
    app = create_app(engine, token=TOKEN)
    return TestClient(app, base_url="http://127.0.0.1")


def test_index_injects_token(client: TestClient) -> None:
    r = client.get("/")
    assert r.status_code == 200
    assert TOKEN in r.text
    assert client.get("/static/ketcher/index.html").status_code == 200
    assert client.get("/static/vendor/marked.min.js").status_code == 200


def test_foreign_host_rejected(client: TestClient) -> None:
    assert client.get("/", headers={"host": "evil.example"}).status_code == 403


def test_ws_requires_token(client: TestClient) -> None:
    with (
        pytest.raises(WebSocketDisconnect),
        client.websocket_connect("/ws?token=wrong", headers=HOST) as ws,
    ):
        ws.receive_json()


def _until_done(ws) -> list[dict]:
    events = []
    while True:
        m = ws.receive_json()
        events.append(m)
        if m.get("type") == "done":
            return events


def test_ws_round_trip_with_structure_attachment(client: TestClient) -> None:
    from claude_chemistry.tools.sketch import structure_payload

    molfile = structure_payload(smiles="O=C(O)[C@@H]1C[C@H](O)CN1")["molfile"]
    with client.websocket_connect(f"/ws?token={TOKEN}", headers=HOST) as ws:
        ws.send_json({"op": "hello"})
        assert ws.receive_json()["type"] == "config"
        assert ws.receive_json() == {"type": "sessions", "sessions": []}

        ws.send_json({"op": "render", "req": 1, "molfile": molfile, "highlight_atoms": [3, 5]})
        r = ws.receive_json()
        assert r["type"] == "render" and r["req"] == 1 and "<svg" in r["svg"]

        att = {"kind": "structure", "molfile": molfile, "smiles": "x", "selected_atoms": [3, 5]}
        ws.send_json({"op": "send", "session_id": None, "text": "cis or trans?",
                      "attachments": [att]})
        events = _until_done(ws)
        types = [e["type"] for e in events]
        assert types[0] == "user"
        sid = events[0]["session_id"]
        assert all(e["session_id"] == sid for e in events)
        for t in ("thinking_delta", "tool_use", "tool_result", "structure", "text_delta", "usage"):
            assert t in types, t
        s = next(e for e in events if e["type"] == "structure")
        assert s["highlight_atoms"] == [3, 5] and "<svg" in s["svg"]
        res = next(e for e in events if e["type"] == "tool_result" and "identity" in e["name"])
        assert "InChIKey" in res["text"] and not res["is_error"]

        sessions = ws.receive_json()
        assert sessions["type"] == "sessions" and sessions["sessions"][0]["id"] == sid

        ws.send_json({"op": "load_session", "id": sid})
        loaded = ws.receive_json()
        assert loaded["type"] == "session" and loaded["history"][0]["type"] == "user"
        assert loaded["history"][-1]["type"] == "done"


def test_server_thread_binds_loopback_random_port() -> None:
    srv = ServerThread(create_app(FakeEngine(), token=TOKEN)).start()
    try:
        assert srv.host == "127.0.0.1" and srv.port > 0
        import urllib.request

        with urllib.request.urlopen(srv.url) as r:
            assert TOKEN in r.read().decode()
    finally:
        srv.stop()


def test_empty_text_blocks_never_reach_the_api() -> None:
    from claude_chemistry.engine import _with_cache_breakpoint

    msgs = [
        {"role": "user", "content": [{"type": "text", "text": "[Structure]"},
                                     {"type": "text", "text": ""}]},
        {"role": "assistant", "content": [{"type": "text", "text": "  "}]},
        {"role": "user", "content": [{"type": "text", "text": "hi"}]},
    ]
    out = _with_cache_breakpoint(msgs)
    assert len(out) == 2
    assert all(b.get("text", "x").strip() for m in out for b in m["content"])
