"""The harness's tools as a stdio MCP server (newline-delimited JSON-RPC 2.0).

Used by the claude-code backend, where Claude Code is only the transport to a model this
account can't reach otherwise (Opus 5.5). Prompt, tools and parsing stay ours. Implements the
three methods a client needs: initialize, tools/list, tools/call.

    python -m claude_chemistry.mcp_stdio [workdir]
"""

from __future__ import annotations

import asyncio
import json
import os
import sys
from pathlib import Path

from claude_chemistry.engine import default_tools


async def main() -> None:
    workdir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.cwd()
    workdir.mkdir(parents=True, exist_ok=True)
    tools = {t.name: t for t in default_tools(workdir)}
    if os.environ.get("CHEM_TOOL_FILTER"):
        keep = set(os.environ["CHEM_TOOL_FILTER"].split(","))
        tools = {k: v for k, v in tools.items() if k in keep}
    loop = asyncio.get_running_loop()
    reader = asyncio.StreamReader()
    await loop.connect_read_pipe(lambda: asyncio.StreamReaderProtocol(reader), sys.stdin)

    def send(msg: dict) -> None:
        sys.stdout.write(json.dumps(msg) + "\n")
        sys.stdout.flush()

    while line := await reader.readline():
        try:
            req = json.loads(line)
        except json.JSONDecodeError:
            continue
        mid, method = req.get("id"), req.get("method")
        if mid is None:  # notification
            continue
        if method == "initialize":
            ver = req.get("params", {}).get("protocolVersion", "2025-06-18")
            send({"jsonrpc": "2.0", "id": mid, "result": {
                "protocolVersion": ver, "capabilities": {"tools": {}},
                "serverInfo": {"name": "chem", "version": "0.2.0"}}})
        elif method == "tools/list":
            send({"jsonrpc": "2.0", "id": mid, "result": {"tools": [
                {"name": t.name, "description": t.description, "inputSchema": t.input_schema}
                for t in tools.values()]}})
        elif method == "tools/call":
            p = req.get("params", {})
            t = tools.get(p.get("name"))
            if t is None:
                res = {"content": [{"type": "text", "text": f"ERROR: no tool {p.get('name')}"}],
                       "isError": True}
            else:
                try:
                    r = await t.handler(p.get("arguments") or {})
                    res = {"content": r.get("content", []), "isError": bool(r.get("is_error"))}
                except Exception as exc:  # noqa: BLE001
                    res = {"content": [{"type": "text", "text": f"ERROR: {exc}"}],
                           "isError": True}
            send({"jsonrpc": "2.0", "id": mid, "result": res})
        elif method == "ping":
            send({"jsonrpc": "2.0", "id": mid, "result": {}})
        else:
            send({"jsonrpc": "2.0", "id": mid,
                  "error": {"code": -32601, "message": f"unknown method {method}"}})


if __name__ == "__main__":
    asyncio.run(main())
