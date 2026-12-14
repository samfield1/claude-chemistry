"""Local web server for the desktop UI.

Serves `static/` (the chat UI and the offline Ketcher build) and a token-guarded WebSocket at
`/ws` that relays engine events to the page. Binds 127.0.0.1 only. The token is random per run
and injected into the page, so another local process cannot drive the agent; the Host header is
checked too, which stops DNS-rebinding pages from reading the token.

WebSocket protocol, client -> server (`op`):
  hello                                   -> config, sessions
  new_session                             -> session (empty history), sessions
  load_session  {id}                      -> session (with history replayed from this run)
  send          {session_id, text, attachments}
                                          -> user echo, then every engine event tagged with
                                             session_id, then sessions
  cancel                                  -> stops the running turn, emits done
  render        {req, molfile|smiles, highlight_atoms}
                                          -> render {req, svg, smiles} (RDKit, for chips)
Server -> client messages are dicts with a `type`; engine events pass through unchanged apart
from the added `session_id`.
"""

from __future__ import annotations

import asyncio
import inspect
import json
import secrets
import socket
import threading
from pathlib import Path
from typing import Any

from starlette.applications import Starlette
from starlette.requests import Request
from starlette.responses import HTMLResponse, PlainTextResponse, Response
from starlette.routing import Mount, Route, WebSocketRoute
from starlette.staticfiles import StaticFiles
from starlette.websockets import WebSocket, WebSocketDisconnect

STATIC = Path(__file__).parent / "static"
ALLOWED_HOSTS = {"127.0.0.1", "localhost"}


async def _maybe_await(x: Any) -> Any:
    return await x if inspect.isawaitable(x) else x


def _host_ok(host_header: str | None) -> bool:
    if not host_header:
        return False
    return host_header.rsplit(":", 1)[0] in ALLOWED_HOSTS


class Hub:
    """Engine plus what this run has seen, so switching sessions can replay a transcript."""

    def __init__(self, engine: Any) -> None:
        self.engine = engine
        self.sessions: dict[str, Any] = {}
        self.history: dict[str, list[dict]] = {}

    async def list_sessions(self) -> list[dict]:
        try:
            rows = await _maybe_await(self.engine.list_sessions())
        except Exception:  # noqa: BLE001 - a broken store should not kill the UI
            rows = []
        return list(rows)

    async def session(self, session_id: str | None) -> Any:
        if session_id and session_id in self.sessions:
            return self.sessions[session_id]
        if session_id:
            s = await _maybe_await(self.engine.load_session(session_id))
        else:
            s = await _maybe_await(self.engine.new_session())
        self.sessions[s.id] = s
        self.history.setdefault(s.id, [])
        if not self.history[s.id]:
            past = getattr(s, "history", None)
            past = past() if callable(past) else past
            if past:
                self.history[s.id] = list(past)
        return s


def create_app(engine: Any, token: str | None = None) -> Starlette:
    token = token or secrets.token_urlsafe(24)
    hub = Hub(engine)
    label = getattr(engine, "label", None) or type(engine).__name__

    async def index(request: Request) -> Response:
        if not _host_ok(request.headers.get("host")):
            return PlainTextResponse("forbidden", status_code=403)
        html = (STATIC / "index.html").read_text(encoding="utf-8")
        boot = json.dumps({"token": token, "engine": label}).replace("<", "\\u003c")
        html = html.replace("/*__BOOT__*/", f"window.CC_BOOT = {boot};")
        return HTMLResponse(html, headers={"Cache-Control": "no-store"})

    async def ws_endpoint(ws: WebSocket) -> None:
        if ws.query_params.get("token") != token or not _host_ok(ws.headers.get("host")):
            await ws.close(code=4403)
            return
        await ws.accept()
        lock = asyncio.Lock()
        running: dict[str, asyncio.Task] = {}

        async def out(msg: dict) -> None:
            async with lock:
                await ws.send_json(msg)

        async def sessions() -> None:
            await out({"type": "sessions", "sessions": await hub.list_sessions()})

        async def run_turn(session: Any, text: str, attachments: list[dict]) -> None:
            sid = session.id
            log = hub.history.setdefault(sid, [])
            user = {"type": "user", "text": text, "attachments": attachments}
            log.append(user)
            await out({**user, "session_id": sid})
            clean = [{k: v for k, v in a.items() if k != "svg"} for a in attachments]
            done = False
            try:
                async for ev in session.send(text, clean):
                    log.append(ev)
                    await out({**ev, "session_id": sid})
                    done = done or ev.get("type") == "done"
            except asyncio.CancelledError:
                ev = {"type": "done", "stop_reason": "cancelled"}
                log.append(ev)
                await out({**ev, "session_id": sid})
                done = True
            except Exception as exc:  # noqa: BLE001 - shown in the chat, not swallowed
                for ev in ({"type": "error", "message": f"{type(exc).__name__}: {exc}"},
                           {"type": "done", "stop_reason": "error"}):
                    log.append(ev)
                    await out({**ev, "session_id": sid})
                done = True
            if not done:
                await out({"type": "done", "stop_reason": None, "session_id": sid})
            running.pop(sid, None)
            await sessions()

        async def render(msg: dict) -> None:
            from claude_chemistry.tools.sketch import structure_payload

            try:
                p = await asyncio.to_thread(
                    structure_payload, msg.get("smiles") if not msg.get("molfile") else None,
                    msg.get("molfile"), msg.get("highlight_atoms"), (220, 160),
                )
                await out({"type": "render", "req": msg.get("req"), "svg": p["svg"],
                           "smiles": p["smiles"]})
            except Exception as exc:  # noqa: BLE001
                await out({"type": "render", "req": msg.get("req"), "error": str(exc)})

        try:
            while True:
                msg = await ws.receive_json()
                op = msg.get("op")
                if op == "hello":
                    await out({"type": "config", "engine": label})
                    await sessions()
                elif op == "new_session":
                    s = await hub.session(None)
                    await out({"type": "session", "id": s.id, "title": s.title, "history": []})
                    await sessions()
                elif op == "load_session":
                    try:
                        s = await hub.session(msg["id"])
                    except Exception as exc:  # noqa: BLE001
                        await out({"type": "error", "message": f"could not load session: {exc}"})
                        continue
                    await out({"type": "session", "id": s.id, "title": s.title,
                               "history": hub.history.get(s.id, []),
                               "running": s.id in running})
                elif op == "send":
                    s = await hub.session(msg.get("session_id"))
                    if s.id in running:
                        await out({"type": "error", "session_id": s.id,
                                   "message": "a turn is already running in this chat"})
                        continue
                    running[s.id] = asyncio.create_task(
                        run_turn(s, msg.get("text", ""), msg.get("attachments") or [])
                    )
                elif op == "cancel":
                    task = running.get(msg.get("session_id", ""))
                    if task:
                        task.cancel()
                elif op == "render":
                    asyncio.create_task(render(msg))
        except WebSocketDisconnect:
            pass
        finally:
            for task in running.values():
                task.cancel()

    app = Starlette(
        routes=[
            Route("/", index),
            WebSocketRoute("/ws", ws_endpoint),
            Mount("/static", StaticFiles(directory=STATIC), name="static"),
        ]
    )
    app.state.token = token
    app.state.hub = hub
    return app


class ServerThread:
    """uvicorn on 127.0.0.1 with an OS-chosen port, run in a daemon thread."""

    def __init__(self, app: Starlette, host: str = "127.0.0.1", port: int = 0) -> None:
        import uvicorn

        self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        self.sock.bind((host, port))
        self.host, self.port = self.sock.getsockname()[:2]
        config = uvicorn.Config(app, log_level="warning", ws="websockets-sansio", lifespan="off",
                                ws_max_size=32 * 1024 * 1024)
        self.server = uvicorn.Server(config)
        self.thread = threading.Thread(
            target=self.server.run, kwargs={"sockets": [self.sock]}, daemon=True
        )

    @property
    def url(self) -> str:
        return f"http://{self.host}:{self.port}/"

    def start(self) -> ServerThread:
        self.thread.start()
        for _ in range(200):
            if self.server.started:
                break
            threading.Event().wait(0.025)
        return self

    def stop(self) -> None:
        self.server.should_exit = True
        self.thread.join(timeout=5)
