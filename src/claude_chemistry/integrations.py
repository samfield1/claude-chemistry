"""External MCP servers and skills, brought into our own agent loop.

MCP servers
    Each enabled server runs in one long-lived asyncio task that owns its transport (stdio or
    streamable HTTP) for the life of the engine, and serves tool calls through a queue. That
    keeps anyio's cancel scopes in the task that opened them. Tools appear to the model as
    `<server>__<tool>`, with the description prefixed by what the server touches.

    Server specs are not stored in this repo. `integrations.json` (bundled, or the user's copy
    in the data dir) names the servers; `"from": "claude-config"` pulls command, args and env
    from ~/.claude.json at runtime, so API keys never land in the repo, the exe, or a log.

Skills
    A skill is a directory with SKILL.md (front matter: name, description). The system prompt
    gets an index of names and descriptions; the model calls `load_skill` to read one, and
    `skill_file` for a file inside it. Bundled skills live in claude_chemistry/skills/.

Data rule: servers marked "network" send their arguments off the machine. The prompt section
generated here tells the model never to send unpublished structures to them.
"""

from __future__ import annotations

import asyncio
import json
import os
import re
from contextlib import AsyncExitStack
from pathlib import Path
from typing import Any

PKG = Path(__file__).parent
SKILL_DIR = PKG / "skills"


def _data_dir() -> Path:
    base = os.environ.get("LOCALAPPDATA") or os.path.expanduser("~/.local/share")
    return Path(base) / "claude-chemistry"


# ---------------------------------------------------------------------------------------------
# Config


def load_config() -> dict[str, Any]:
    user = _data_dir() / "integrations.json"
    path = user if user.exists() else PKG / "integrations.json"
    return json.loads(path.read_text())


def _claude_config_servers() -> dict[str, Any]:
    p = Path(os.path.expanduser("~/.claude.json"))
    if not p.exists():
        return {}
    try:
        return json.loads(p.read_text()).get("mcpServers") or {}
    except (OSError, ValueError):
        return {}


def resolve_servers(cfg: dict[str, Any] | None = None) -> dict[str, dict[str, Any]]:
    """name -> concrete spec, for enabled servers whose spec can be found on this machine."""
    cfg = cfg or load_config()
    cc = None
    out: dict[str, dict[str, Any]] = {}
    for name, entry in (cfg.get("servers") or {}).items():
        if not entry.get("enabled", True):
            continue
        spec = dict(entry.get("spec") or {})
        if entry.get("from") == "claude-config":
            cc = cc if cc is not None else _claude_config_servers()
            src = cc.get(entry.get("name", name))
            if not src:
                continue
            spec = {**src, **spec}
        if not spec:
            continue
        spec["_network"] = entry.get("network", "")
        out[name] = spec
    return out


# ---------------------------------------------------------------------------------------------
# MCP client


class MCPServer:
    def __init__(self, name: str, spec: dict[str, Any]):
        self.name, self.spec = name, spec
        self.tools: list[Any] = []
        self.error: str | None = None
        self._q: asyncio.Queue = asyncio.Queue()
        self._ready: asyncio.Future | None = None
        self._task: asyncio.Task | None = None

    async def start(self, timeout: float = 60.0) -> None:
        self._ready = asyncio.get_running_loop().create_future()
        self._task = asyncio.create_task(self._run(), name=f"mcp:{self.name}")
        try:
            await asyncio.wait_for(asyncio.shield(self._ready), timeout)
        except TimeoutError:
            self.error = f"timed out after {timeout:.0f}s"
            self._task.cancel()

    async def _run(self) -> None:
        from mcp import ClientSession

        try:
            async with AsyncExitStack() as stack:
                kind = self.spec.get("type", "stdio")
                if kind == "http":
                    from mcp.client.streamable_http import streamable_http_client

                    streams = await stack.enter_async_context(
                        streamable_http_client(self.spec["url"]))
                else:
                    from mcp.client.stdio import StdioServerParameters, stdio_client

                    env = {**os.environ, **(self.spec.get("env") or {})}
                    params = StdioServerParameters(command=self.spec["command"],
                                                   args=list(self.spec.get("args") or []),
                                                   env=env)
                    errlog = open(os.devnull, "w")  # noqa: SIM115 - closed by the stack
                    stack.callback(errlog.close)
                    streams = await stack.enter_async_context(stdio_client(params, errlog))
                read, write = streams[0], streams[1]
                session = await stack.enter_async_context(ClientSession(read, write))
                await session.initialize()
                self.tools = list((await session.list_tools()).tools)
                if self._ready and not self._ready.done():
                    self._ready.set_result(True)
                while True:
                    item = await self._q.get()
                    if item is None:
                        break
                    tool, args, fut = item
                    try:
                        fut.set_result(await session.call_tool(tool, args))
                    except Exception as e:  # noqa: BLE001 - surfaced to the model
                        if not fut.done():
                            fut.set_exception(e)
        except Exception as e:  # noqa: BLE001 - a dead server must not take the app down
            self.error = f"{type(e).__name__}: {e}"[:300]
            if self._ready and not self._ready.done():
                self._ready.set_result(False)

    async def call(self, tool: str, args: dict[str, Any], timeout: float = 120.0) -> Any:
        if self._task is None or self._task.done():
            raise RuntimeError(f"MCP server {self.name} is not running ({self.error})")
        fut = asyncio.get_running_loop().create_future()
        await self._q.put((tool, args, fut))
        return await asyncio.wait_for(fut, timeout)

    async def stop(self) -> None:
        if self._task and not self._task.done():
            await self._q.put(None)
            try:
                await asyncio.wait_for(self._task, 10)
            except (TimeoutError, asyncio.CancelledError):
                self._task.cancel()


def _result_text(res: Any) -> tuple[str, bool]:
    parts = []
    for c in getattr(res, "content", None) or []:
        if getattr(c, "type", "") == "text":
            parts.append(c.text)
        else:
            parts.append(f"[{getattr(c, 'type', 'content')} omitted]")
    sc = getattr(res, "structuredContent", None) or getattr(res, "structured_content", None)
    if not parts and sc:
        parts.append(json.dumps(sc, indent=1)[:20000])
    text = "\n".join(parts).strip() or "(empty)"
    if len(text) > 20000:
        text = text[:20000] + "\n...[truncated]"
    return text, bool(getattr(res, "isError", False) or getattr(res, "is_error", False))


class MCPHub:
    """All enabled servers for one engine. `tools()` starts them on first use."""

    def __init__(self, servers: dict[str, dict[str, Any]] | None = None):
        self.servers = {n: MCPServer(n, s) for n, s in (servers if servers is not None
                                                        else resolve_servers()).items()}
        self._started = False
        self._lock = asyncio.Lock()

    async def start(self) -> None:
        async with self._lock:
            if self._started:
                return
            await asyncio.gather(*(s.start() for s in self.servers.values()))
            self._started = True

    def status(self) -> list[str]:
        return [f"{n}: {len(s.tools)} tools" + (f" (error: {s.error})" if s.error else "")
                for n, s in self.servers.items()]

    async def tools(self) -> list[Any]:
        from claude_chemistry.engine import Tool

        await self.start()
        out = []
        for sname, srv in self.servers.items():
            note = srv.spec.get("_network")
            prefix = f"[{sname}; network: {note}] " if note else f"[{sname}] "
            for t in srv.tools:
                async def handler(args: dict[str, Any], _s=srv, _t=t.name) -> dict[str, Any]:
                    text, err = _result_text(await _s.call(_t, args))
                    return {"content": [{"type": "text", "text": text}], "is_error": err}

                schema = t.inputSchema if getattr(t, "inputSchema", None) else {
                    "type": "object", "properties": {}}
                name = re.sub(r"[^A-Za-z0-9_-]", "_", f"{sname}__{t.name}")[:64]
                out.append(Tool(name, prefix + (t.description or "")[:1500], schema, handler))
        return out

    async def close(self) -> None:
        await asyncio.gather(*(s.stop() for s in self.servers.values()),
                             return_exceptions=True)


# ---------------------------------------------------------------------------------------------
# Skills


def _front_matter(text: str) -> dict[str, str]:
    m = re.match(r"^---\s*\n(.*?)\n---", text, re.DOTALL)
    out: dict[str, str] = {}
    key = None
    if m:
        for line in m.group(1).splitlines():
            if ":" in line and not line.startswith((" ", "\t")):
                k, v = line.split(":", 1)
                key, v = k.strip(), v.strip()
                out[key] = "" if v in (">", "|", ">-", "|-") else v.strip("\"'")
            elif key and line.strip():  # folded / block scalar continuation
                out[key] = (out[key] + " " + line.strip()).strip()
    return out


def skill_dirs(extra: list[Path] | None = None) -> dict[str, Path]:
    roots = [SKILL_DIR, _data_dir() / "skills", *(extra or [])]
    found: dict[str, Path] = {}
    for root in roots:
        if root.is_dir():
            for d in sorted(root.iterdir()):
                if (d / "SKILL.md").exists():
                    found[d.name] = d  # later roots override bundled copies
    return found


def skills_index(dirs: dict[str, Path] | None = None) -> str:
    dirs = dirs if dirs is not None else skill_dirs()
    if not dirs:
        return ""
    lines = ["## Skills", "",
             "Skills are written procedures for specific jobs. When a task matches one, call "
             "`load_skill` with its name before starting, and follow it. Available:", ""]
    for name, d in dirs.items():
        fm = _front_matter((d / "SKILL.md").read_text(encoding="utf-8", errors="replace"))
        desc = re.sub(r"\s+", " ", fm.get("description", ""))[:300]
        lines.append(f"- **{name}**: {desc}")
    return "\n".join(lines)


def skill_tools(dirs: dict[str, Path] | None = None) -> list[Any]:
    from claude_chemistry.engine import Tool

    dirs = dirs if dirs is not None else skill_dirs()

    def err(msg: str) -> dict[str, Any]:
        return {"content": [{"type": "text", "text": f"ERROR: {msg}"}], "is_error": True}

    async def load_skill(args: dict[str, Any]) -> dict[str, Any]:
        d = dirs.get(args.get("name", ""))
        if d is None:
            return err(f"no skill {args.get('name')!r}; available: {', '.join(dirs)}")
        body = (d / "SKILL.md").read_text(encoding="utf-8", errors="replace")
        files = [str(p.relative_to(d)) for p in sorted(d.rglob("*"))
                 if p.is_file() and p.name != "SKILL.md" and "__pycache__" not in p.parts]
        tail = ("\n\nFiles in this skill (read with skill_file; run scripts with python via "
                f"subprocess, path {d}):\n" + "\n".join(f"  {f}" for f in files)) if files else ""
        return {"content": [{"type": "text", "text": body + tail}]}

    async def skill_file(args: dict[str, Any]) -> dict[str, Any]:
        d = dirs.get(args.get("name", ""))
        if d is None:
            return err(f"no skill {args.get('name')!r}")
        p = (d / args.get("path", "")).resolve()
        if not p.is_relative_to(d.resolve()) or not p.is_file():
            return err("path must be a file inside the skill directory")
        return {"content": [{"type": "text",
                             "text": p.read_text(encoding="utf-8", errors="replace")[:30000]}]}

    if not dirs:
        return []
    return [
        Tool("load_skill", "Read a skill's instructions (see the Skills list in the system "
             "prompt). Call before doing a task the skill covers.",
             {"type": "object", "properties": {"name": {"type": "string"}},
              "required": ["name"]}, load_skill),
        Tool("skill_file", "Read a file bundled with a skill (reference docs, scripts).",
             {"type": "object", "properties": {"name": {"type": "string"},
                                               "path": {"type": "string"}},
              "required": ["name", "path"]}, skill_file),
    ]


NETWORK_RULE = """## Network tools and unpublished work

Tools whose description starts with "[<server>; network: ...]" send their arguments to an
outside service. Use them freely for published compounds, names, literature and ontology
terms. Never send a structure, SMILES, spectrum or route that the chemist has not said is
published (their own intermediates, anything from their notebook or drawn in the sketcher
without context) to a network tool. Answer from the local tools instead, or ask."""
