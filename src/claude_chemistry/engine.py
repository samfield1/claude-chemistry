"""The harness: our own agent loop on the Claude Messages API.

This is not a wrapper over Claude Code. The loop, the tool surface, the system prompt, the
context, and the session store all live here:

    user turn -> stream a response (adaptive thinking) -> run every tool_use block locally,
    concurrently -> return all tool_results in one user message -> repeat until end_turn.

Backends:
    bedrock   AnthropicBedrock against the hackathon AWS account (Opus 4.6 is the newest Opus it
              may call). Credentials from the AWS profile, so SSO refresh keeps working.
    anthropic first-party API, when ANTHROPIC_API_KEY or an `ant auth login` profile exists.

Events yielded by Session.send() are plain dicts; the app and the eval runner both consume them.
See the UI contract in docs/APP-INTERFACE.md.
"""

from __future__ import annotations

import asyncio
import json
import os
import sys
import time
import uuid
from collections.abc import AsyncIterator
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from claude_chemistry import bedrock, memguard
from claude_chemistry.tools.molecules import CHEMISTRY_TOOLS
from claude_chemistry.tools.sketch import structure_payload

PROMPT_DIR = Path(__file__).parent / "prompts"


def data_dir() -> Path:
    base = os.environ.get("LOCALAPPDATA") or os.path.expanduser("~/.local/share")
    d = Path(base) / "claude-chemistry"
    d.mkdir(parents=True, exist_ok=True)
    return d


# ---------------------------------------------------------------------------------------------
# Tools


def _schema_of(sdk_tool: Any) -> dict[str, Any]:
    """SdkMcpTool.input_schema is either a JSON schema or a {name: type} shorthand."""
    s = sdk_tool.input_schema
    if isinstance(s, dict) and s.get("type") == "object" and "properties" in s:
        return s
    names = {str: "string", int: "integer", float: "number", bool: "boolean"}
    props = {k: {"type": names.get(v, "string")} for k, v in s.items()}
    return {"type": "object", "properties": props, "required": list(props)}


@dataclass
class Tool:
    name: str
    description: str
    input_schema: dict[str, Any]
    handler: Any  # async (dict) -> {"content": [{"type":"text","text":...}], "is_error"?: bool}

    def spec(self) -> dict[str, Any]:
        return {"name": self.name, "description": self.description,
                "input_schema": self.input_schema}


PYTHON_TOOL_DESC = (
    "Run a Python 3 script locally and return stdout/stderr. RDKit, numpy, scipy and nmrglue "
    "are importable. Use it for anything a tool doesn't cover: counting environments, "
    "checking symmetry, atom balance of a step, drawing. No network. Each call is a fresh "
    "process; files persist in the session work directory (the cwd)."
)


def python_cmd() -> list[str]:
    """How to run a script with this app's Python."""
    return [sys.executable, "-I"]


def mcp_args() -> list[str]:
    return ["-m", "claude_chemistry.mcp_stdio"]


#: Per-sandbox memory cap. Dec 12: ~15 sandboxes at ~0.85 GB plus one 3.7 GB model load
#: exhausted the 15 GB WSL VM twice and the OOM killer took WSL down. The rlimit turns a
#: runaway script into a MemoryError inside that child; memguard caps the machine-wide total,
#: which the old per-call MemAvailable poll could not (every caller saw the same free memory).
SANDBOX_MEM_BYTES = int(1.5 * 2**30)


def _limit_sandbox() -> None:  # runs in the child before exec (POSIX only)
    import resource

    resource.setrlimit(resource.RLIMIT_DATA, (SANDBOX_MEM_BYTES, SANDBOX_MEM_BYTES))


def _remote_sandbox() -> dict[str, str] | None:
    """CHEM_REMOTE_SANDBOX="host=garibaldi;jobid=123;python=/path/bin/python;base=/path/dir"
    (optional ";ld=/path/lib" when the interpreter needs its module's libpython):
    run the python tool on a cluster node instead of this machine. Each call is a step in an
    existing Slurm allocation (srun --overlap); the session folder is mirrored to base/ on first
    use. Only code and data move; credentials and the agent loop stay here."""
    v = os.environ.get("CHEM_REMOTE_SANDBOX")
    if not v:
        return None
    cfg = dict(kv.split("=", 1) for kv in v.split(";") if "=" in kv)
    return cfg if {"host", "jobid", "python", "base"} <= cfg.keys() else None


def _ssh_opts(key: str) -> list[str]:
    """Multiplexed ssh; sessions are spread over 4 master connections because sshd's
    MaxSessions (10 by default) refuses more channels on one."""
    slot = sum(key.encode()) % 4
    return ["-o", "BatchMode=yes", "-o", "ControlMaster=auto", "-o",
            f"ControlPath=~/.ssh/cm-chem{slot}-%r@%h:%p", "-o", "ControlPersist=15m"]


async def _remote_run(rs: dict[str, str], workdir: Path, code: str, timeout: float
                      ) -> tuple[bytes, bytes, int | None]:
    remote = f"{rs['base']}/{workdir.name}"
    opts = _ssh_opts(workdir.name)
    if not (workdir / ".remote_synced").exists():
        mk = await asyncio.create_subprocess_exec("ssh", *opts, rs["host"], f"mkdir -p {remote}")
        await mk.wait()
        sync = await asyncio.create_subprocess_exec(
            "rsync", "-az", "--exclude", "_run_*.py", "-e", "ssh " + " ".join(opts),
            f"{workdir}/", f"{rs['host']}:{remote}/",
            stdout=asyncio.subprocess.DEVNULL, stderr=asyncio.subprocess.PIPE)
        _, err = await sync.communicate()
        if sync.returncode != 0:
            return b"", b"remote sandbox: rsync failed: " + err, 1
        (workdir / ".remote_synced").write_text("ok")
    mem = int(SANDBOX_MEM_BYTES / 2**20)
    cmd = (f"cd {remote} && srun --jobid={rs['jobid']} --overlap --ntasks=1 --cpus-per-task=1 "
           f"--mem={mem}M --quiet prlimit --data={SANDBOX_MEM_BYTES} env OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg "
           + (f"LD_LIBRARY_PATH={rs['ld']} " if rs.get("ld") else "") + f"{rs['python']} -I -")
    proc = await asyncio.create_subprocess_exec(
        "ssh", *opts, rs["host"], cmd, stdin=asyncio.subprocess.PIPE,
        stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.PIPE)
    try:
        out, err = await asyncio.wait_for(proc.communicate(code.encode()), timeout + 30)
    except TimeoutError:
        proc.kill()
        return b"", f"ERROR: timed out after {timeout}s".encode(), 1
    return out, err, proc.returncode


def make_python_tool(workdir: Path, timeout: float = 120.0) -> Tool:
    async def run(args: dict[str, Any]) -> dict[str, Any]:
        code = args.get("code", "")
        if (rs := _remote_sandbox()) is not None:
            out, err, rc = await _remote_run(rs, workdir, code, timeout)
            text = out.decode(errors="replace")
            if err:
                text += "\n[stderr]\n" + err.decode(errors="replace")
            text = text.strip() or "(no output)"
            if len(text) > 20000:
                text = text[:20000] + "\n...[truncated]"
            return {"content": [{"type": "text", "text": text}], "is_error": rc != 0}
        # Booked, not guessed: a dozen callers all seeing free memory at once is what OOMed
        # the VM on 2026-12-12. The reservation is held until the child exits.
        try:
            async with memguard.reserve(SANDBOX_MEM_BYTES / 2**30, "python sandbox", timeout=600):
                return await _local_python(workdir, code, timeout)
        except RuntimeError as exc:
            return {"content": [{"type": "text", "text": f"ERROR: {exc}"}], "is_error": True}

    return Tool(name="python", description=PYTHON_TOOL_DESC,
                input_schema={"type": "object", "properties": {
                    "code": {"type": "string", "description": "Python source to run"}},
                    "required": ["code"]}, handler=run)


async def _local_python(workdir: Path, code: str, timeout: float) -> dict[str, Any]:
    script = workdir / f"_run_{uuid.uuid4().hex[:8]}.py"
    script.write_text(code, encoding="utf-8")
    posix = os.name == "posix"
    env = {**os.environ, "OPENBLAS_NUM_THREADS": "1", "OMP_NUM_THREADS": "1",
           "MKL_NUM_THREADS": "1"}
    try:
        proc = await asyncio.create_subprocess_exec(
            *python_cmd(), str(script), cwd=str(workdir), env=env,
            stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.PIPE,
            preexec_fn=_limit_sandbox if posix else None,
        )
        try:
            out, err = await asyncio.wait_for(proc.communicate(), timeout)
        except TimeoutError:
            proc.kill()
            return {"content": [{"type": "text", "text": f"ERROR: timed out after {timeout}s"}],
                    "is_error": True}
    finally:
        script.unlink(missing_ok=True)
    text = out.decode(errors="replace")
    if err:
        text += "\n[stderr]\n" + err.decode(errors="replace")
    text = text.strip() or "(no output)"
    if len(text) > 20000:
        text = text[:20000] + "\n...[truncated]"
    return {"content": [{"type": "text", "text": text}], "is_error": proc.returncode != 0}


def default_tools(workdir: Path, *, python: bool = True) -> list[Tool]:
    tools = [Tool(t.name, t.description, _schema_of(t), t.handler) for t in CHEMISTRY_TOOLS]
    if python:
        tools.append(make_python_tool(workdir))
    return tools


# ---------------------------------------------------------------------------------------------
# Config and client


@dataclass
class EngineConfig:
    backend: str = field(default_factory=lambda: os.environ.get("CHEM_BACKEND", "bedrock"))
    model: str | None = field(default_factory=lambda: os.environ.get("CHEM_MODEL"))
    effort: str = field(default_factory=lambda: os.environ.get("CHEM_EFFORT", "high"))
    max_tokens: int = 32000
    max_iterations: int = 40
    system_prompt: str | None = None  # None -> prompts/system.md; "" -> no system prompt
    thinking: bool = True
    tools: bool = True
    python_tool: bool = True
    persist: bool = True  # False for eval runs: keep them out of the app's session list
    tool_filter: list[str] | None = None  # only these tool names, e.g. ["python"]
    # External MCP servers and skills (integrations.py). Off for evals that pin the tool set.
    integrations: bool = field(
        default_factory=lambda: os.environ.get("CHEM_INTEGRATIONS", "1") != "0")
    # claude-code backend only: also allow these claude.ai connectors (CAS, ChEMBL, PubMed).
    claude_ai_connectors: tuple[str, ...] = ("CAS_Connections", "ChEMBL", "PubMed")
    region: str = field(default_factory=lambda: os.environ.get("CHEM_REGION",
                                                                bedrock.DEFAULT_REGION))
    aws_profile: str | None = field(
        default_factory=lambda: os.environ.get("AWS_PROFILE", "SAM-scripps"))

    def resolved_model(self) -> str:
        if self.model:
            return self.model
        return bedrock.OPUS if self.backend == "bedrock" else "claude-opus-5-5"



def make_client(cfg: EngineConfig):
    import anthropic

    if cfg.backend == "bedrock":
        kw: dict[str, Any] = {"aws_region": cfg.region}
        if not os.environ.get("AWS_ACCESS_KEY_ID") and cfg.aws_profile:
            kw["aws_profile"] = cfg.aws_profile
        return anthropic.AsyncAnthropicBedrock(**kw)
    if cfg.backend == "anthropic":
        return anthropic.AsyncAnthropic()
    raise ValueError(f"unknown backend {cfg.backend!r}")


def load_prompt(name: str = "system.md") -> str:
    return (PROMPT_DIR / name).read_text(encoding="utf-8")


def default_system_prompt() -> str:
    """What the app runs and the eval's harness arm measures: operating rules + NMR method."""
    return load_prompt("system.md") + "\n\n" + load_prompt("nmr.md")


# ---------------------------------------------------------------------------------------------
# Session


def _block_to_param(block: Any) -> dict[str, Any]:
    d = block.model_dump(exclude_none=True) if hasattr(block, "model_dump") else dict(block)
    t = d.get("type")
    if t == "text":
        return {"type": "text", "text": d["text"]}
    if t == "thinking":
        return {"type": "thinking", "thinking": d["thinking"], "signature": d["signature"]}
    if t == "redacted_thinking":
        return {"type": "redacted_thinking", "data": d["data"]}
    if t == "tool_use":
        return {"type": "tool_use", "id": d["id"], "name": d["name"], "input": d["input"]}
    return d


def _drop_empty_text(messages: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Strip empty text blocks, which the API rejects with a 400. Sessions saved before the
    send() guard can hold one, and it would fail every later turn of that chat."""
    out = []
    for m in messages:
        c = m["content"]
        if isinstance(c, list):
            kept = [b for b in c if not (b.get("type") == "text" and not b.get("text", "").strip())]
            if not kept:
                continue
            m = {**m, "content": kept}
        out.append(m)
    return out


def _with_cache_breakpoint(messages: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Copy of the conversation with a cache breakpoint on the last block, so each loop
    iteration reads the previous one's prefix from cache. The stored history is untouched."""
    messages = _drop_empty_text(messages)
    if not messages:
        return messages
    last = dict(messages[-1])
    content = last["content"]
    if isinstance(content, str):
        content = [{"type": "text", "text": content}]
    content = [dict(b) for b in content]
    for b in reversed(content):
        if b.get("type") in ("text", "tool_result", "image", "tool_use"):
            b["cache_control"] = {"type": "ephemeral"}
            break
    last["content"] = content
    return [*messages[:-1], last]


def _spectrum_event(text: str) -> dict[str, Any] | None:
    """nmr_process ends its report with 'plot: <png path>'; hand the image to the UI."""
    import base64

    m = [ln for ln in text.splitlines() if ln.startswith("plot: ")]
    if not m:
        return None
    p = Path(m[-1][6:].strip())
    if not p.is_file():
        return None
    return {"type": "spectrum", "png": base64.b64encode(p.read_bytes()).decode(),
            "caption": text.splitlines()[0], "path": str(p)}


def _attachment_text(att: dict[str, Any]) -> str:
    if att.get("kind") == "structure":
        lines = ["[Structure drawn by the chemist in the sketcher]"]
        if att.get("smiles"):
            lines.append(f"SMILES: {att['smiles']}")
        if att.get("selected_atoms"):
            lines.append("Selected atoms (0-based, molfile order): "
                         + ", ".join(str(i) for i in att["selected_atoms"]))
        if att.get("molfile"):
            lines.append("Molfile:\n" + att["molfile"])
        return "\n".join(lines)
    return json.dumps(att)


class Session:
    def __init__(self, engine: Engine, sid: str | None = None):
        self.engine = engine
        self.id = sid or time.strftime("%Y%m%d-%H%M%S-") + uuid.uuid4().hex[:6]
        self.title = "New chat"
        self.messages: list[dict[str, Any]] = []
        if engine.cfg.persist:
            self.workdir = data_dir() / "work" / self.id
            self.workdir.mkdir(parents=True, exist_ok=True)
        else:
            import tempfile

            self.workdir = Path(tempfile.mkdtemp(prefix="chem-eval-"))
        cfg = engine.cfg
        self.tools = default_tools(self.workdir, python=cfg.python_tool) if cfg.tools else []
        if cfg.tools and cfg.integrations:
            from claude_chemistry.integrations import skill_tools

            self.tools += skill_tools(engine.skills)
        if cfg.tool_filter is not None:
            self.tools = [t for t in self.tools if t.name in cfg.tool_filter]
        self._by_name = {t.name: t for t in self.tools}
        self._ext_loaded = False
        self.usage = {"input_tokens": 0, "output_tokens": 0, "cache_read_input_tokens": 0,
                      "cache_creation_input_tokens": 0}
        self.history: list[dict[str, Any]] = []  # UI events, deltas coalesced, for replay

    def _log(self, ev: dict[str, Any]) -> None:
        h = self.history
        if ev["type"] in ("text_delta", "thinking_delta") and h and h[-1]["type"] == ev["type"]:
            h[-1] = {**h[-1], "text": h[-1]["text"] + ev["text"]}
        else:
            h.append(dict(ev))

    # -- persistence
    @property
    def path(self) -> Path:
        return data_dir() / "sessions" / f"{self.id}.json"

    def save(self) -> None:
        if not self.engine.cfg.persist:
            return
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.write_text(json.dumps({"id": self.id, "title": self.title,
                                         "updated": time.time(), "messages": self.messages,
                                         "history": self.history}))

    # -- the loop
    async def send(self, text: str, attachments: list[dict[str, Any]] | None = None
                   ) -> AsyncIterator[dict[str, Any]]:
        content: list[dict[str, Any]] = []
        for a in attachments or []:
            if a.get("kind") == "image":
                content.append({"type": "image", "source": {
                    "type": "base64", "media_type": a.get("media_type", "image/png"),
                    "data": a["data"]}})
            else:
                content.append({"type": "text", "text": _attachment_text(a)})
        if text.strip():  # the API rejects empty text blocks (structure sent with no message)
            content.append({"type": "text", "text": text})
        if not content:
            content.append({"type": "text", "text": "(empty message)"})
        if self.title == "New chat":
            self.title = text.strip().splitlines()[0][:60] if text.strip() else "Structure"
        self.messages.append({"role": "user", "content": content})
        self._log({"type": "user", "text": text, "attachments": [
            {k: v for k, v in a.items() if k != "data"} for a in attachments or []]})
        try:
            async for ev in self._loop():
                self._log(ev)
                yield ev
        finally:
            self.save()

    async def _load_external_tools(self) -> AsyncIterator[dict[str, Any]]:
        """Connect the engine's MCP servers once, and add their tools to this session."""
        hub = self.engine.hub
        if self._ext_loaded or hub is None or not self.engine.cfg.tools:
            return
        self._ext_loaded = True
        try:
            ext = await hub.tools()
        except Exception as e:  # noqa: BLE001 - the local tools still work
            yield {"type": "notice", "text": f"external tools unavailable: {e}"}
            return
        flt = self.engine.cfg.tool_filter
        ext = [t for t in ext if flt is None or t.name in flt]
        self.tools += ext
        self._by_name.update({t.name: t for t in ext})
        bad = [s for s in hub.status() if "error" in s]
        if bad:
            yield {"type": "notice", "text": "Some tool servers failed: " + "; ".join(bad)}

    async def _loop(self) -> AsyncIterator[dict[str, Any]]:
        async for ev in self._load_external_tools():
            yield ev
        cfg = self.engine.cfg
        client = self.engine.client
        system = self.engine.system_prompt
        stop = None
        for _ in range(cfg.max_iterations):
            kw: dict[str, Any] = {
                "model": cfg.resolved_model(),
                "max_tokens": cfg.max_tokens,
                "messages": _with_cache_breakpoint(self.messages),
            }
            if system:
                kw["system"] = [{"type": "text", "text": system,
                                 "cache_control": {"type": "ephemeral"}}]
            if self.tools:
                specs = [t.spec() for t in self.tools]
                specs[-1] = {**specs[-1], "cache_control": {"type": "ephemeral"}}
                kw["tools"] = specs
            # Effort is sent in every arm: Opus 5.5 cannot turn thinking off, and without it
            # the request runs at the model's default (medium), not the arm's setting.
            kw["output_config"] = {"effort": cfg.effort}
            if cfg.thinking:
                kw["thinking"] = {"type": "adaptive"}
            final = None
            for attempt in range(6):
                try:
                    final = None
                    async with client.messages.stream(**kw) as stream:
                        async for event in stream:
                            if event.type == "content_block_delta":
                                d = event.delta
                                if d.type == "text_delta":
                                    yield {"type": "text_delta", "text": d.text}
                                elif d.type == "thinking_delta":
                                    yield {"type": "thinking_delta", "text": d.thinking}
                            elif event.type == "content_block_stop":
                                if getattr(event, "content_block", None) is not None and \
                                        event.content_block.type in ("text", "thinking"):
                                    yield {"type": "block_stop", "kind": event.content_block.type}
                        final = await stream.get_final_message()
                    break
                except Exception as exc:  # noqa: BLE001 - surfaced to the UI / eval log
                    msg = f"{type(exc).__name__}: {exc}"
                    if "RateLimit" in msg or "Throttl" in msg or "Overloaded" in msg:
                        if "per day" in msg and self.engine.rotate_region():
                            client = self.engine.client
                            yield {"type": "notice", "message": f"daily quota hit; now "
                                   f"{self.engine.cfg.region}"}
                            continue
                        await asyncio.sleep(min(120, 15 * 2 ** attempt))
                        continue
                    yield {"type": "error", "message": msg}
                    return
            if final is None:
                yield {"type": "error", "message": "rate limited; gave up after retries"}
                return
            u = final.usage
            for k in self.usage:
                self.usage[k] += getattr(u, k, 0) or 0
            yield {"type": "usage", "input_tokens": u.input_tokens,
                   "output_tokens": u.output_tokens,
                   "cache_read_input_tokens": getattr(u, "cache_read_input_tokens", 0) or 0}
            self.messages.append({"role": "assistant",
                                  "content": [_block_to_param(b) for b in final.content]})
            stop = final.stop_reason
            if stop != "tool_use":
                break
            uses = [b for b in final.content if b.type == "tool_use"]
            for b in uses:
                yield {"type": "tool_use", "id": b.id, "name": b.name, "input": b.input}
            results = await asyncio.gather(*(self._run_tool(b) for b in uses))
            blocks = []
            for b, (text, is_err) in zip(uses, results, strict=True):
                yield {"type": "tool_result", "id": b.id, "name": b.name, "text": text,
                       "is_error": is_err}
                if b.name == "show_structure" and not is_err:
                    try:
                        p = structure_payload(b.input.get("smiles"), b.input.get("molfile"),
                                              b.input.get("highlight_atoms"))
                        yield {"type": "structure", **p, "caption": b.input.get("caption", "")}
                    except Exception:  # noqa: BLE001 - validated already by the tool
                        pass
                if b.name == "nmr_process" and not is_err:
                    ev = _spectrum_event(text)
                    if ev:
                        yield ev
                blk: dict[str, Any] = {"type": "tool_result", "tool_use_id": b.id,
                                       "content": text}
                if is_err:
                    blk["is_error"] = True
                blocks.append(blk)
            self.messages.append({"role": "user", "content": blocks})
        if stop in ("refusal", "max_tokens"):
            yield {"type": "error", "message": (
                "The model declined this request (stop_reason: refusal). Rephrasing or retrying "
                "may help." if stop == "refusal" else
                "The response hit the output limit (stop_reason: max_tokens) before finishing.")}
        yield {"type": "done", "stop_reason": stop}

    async def _run_tool(self, block: Any) -> tuple[str, bool]:
        tool = self._by_name.get(block.name)
        if tool is None:
            return f"ERROR: no tool named {block.name!r}", True
        args = dict(block.input)
        p = args.get("path")
        if isinstance(p, str) and p and not Path(p).is_absolute() and (self.workdir / p).exists():
            args["path"] = str(self.workdir / p)  # the model's files live in the session workdir
        try:
            res = await tool.handler(args)
        except Exception as exc:  # noqa: BLE001
            return f"ERROR: {type(exc).__name__}: {exc}", True
        text = "\n".join(c.get("text", "") for c in res.get("content", [])
                         if c.get("type") == "text")
        return text or "(empty)", bool(res.get("is_error"))

    def final_text(self) -> str:
        """Text of the last assistant message (what an eval grades)."""
        for m in reversed(self.messages):
            if m["role"] == "assistant":
                return "".join(b.get("text", "") for b in m["content"] if b["type"] == "text")
        return ""


class ClaudeCodeSession(Session):
    """Same interface, but the model is reached through `claude -p` (Opus 5.5 on the user's
    Claude login), for use only while Bedrock denies the 5.x models. Claude Code's own tools
    are switched off (`--tools ""`); the model sees our system prompt and our tools, served by
    `python -m claude_chemistry.mcp_stdio`."""

    cc_session: str | None = None

    async def _loop(self) -> AsyncIterator[dict[str, Any]]:
        import shutil

        cfg = self.engine.cfg
        user_msg = {"type": "user", "message": {"role": "user",
                                                "content": self.messages[-1]["content"]}}
        servers: dict[str, Any] = {"chem": {"type": "stdio", "command": sys.executable,
                                            "args": [*mcp_args(), str(self.workdir)]}}
        allowed = ["mcp__chem"]
        strict = ["--strict-mcp-config"]
        if cfg.integrations and cfg.tools:
            from claude_chemistry.integrations import resolve_servers

            for name, spec in resolve_servers().items():
                servers[name] = {k: v for k, v in spec.items() if not k.startswith("_")}
                allowed.append(f"mcp__{name}")
            if cfg.claude_ai_connectors:
                # claude.ai connectors load only without --strict-mcp-config; --allowedTools
                # and --setting-sources "" still keep the user's other servers out of reach.
                strict = []
                allowed += [f"mcp__claude_ai_{c}" for c in cfg.claude_ai_connectors]
        if not cfg.tools:  # baseline arms: the bare model, no MCP at all
            servers, allowed, strict = {}, [], ["--strict-mcp-config"]
        mcp = {"mcpServers": servers}
        cmd = [shutil.which("claude") or "claude", "-p", "--output-format", "stream-json",
               "--verbose", "--include-partial-messages", "--input-format", "stream-json",
               "--model", cfg.resolved_model(),
               "--effort", cfg.effort, "--tools", "", *strict,
               "--mcp-config", json.dumps(mcp),
               *(["--allowedTools", ",".join(allowed)] if allowed else []),
               "--setting-sources", "", "--max-turns", str(cfg.max_iterations)]
        if self.engine.system_prompt:
            cmd += ["--system-prompt", self.engine.system_prompt]
        if self.cc_session:
            cmd += ["--resume", self.cc_session]
        env = {k: v for k, v in os.environ.items()
               if not k.startswith(("CLAUDECODE", "CLAUDE_CODE_", "ANTHROPIC_"))}
        if cfg.tool_filter is not None:
            env["CHEM_TOOL_FILTER"] = ",".join(cfg.tool_filter)
        proc = await asyncio.create_subprocess_exec(
            *cmd, stdin=asyncio.subprocess.PIPE, stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE, cwd=str(self.workdir), env=env, limit=2**24)
        proc.stdin.write((json.dumps(user_msg) + "\n").encode())
        proc.stdin.close()
        texts: list[str] = []
        names: dict[str, str] = {}
        stop = None
        async for raw in proc.stdout:
            try:
                m = json.loads(raw)
            except json.JSONDecodeError:
                continue
            t = m.get("type")
            if t == "stream_event":
                e = m.get("event", {})
                if e.get("type") == "content_block_delta":
                    d = e.get("delta", {})
                    if d.get("type") == "text_delta":
                        yield {"type": "text_delta", "text": d["text"]}
                    elif d.get("type") == "thinking_delta":
                        yield {"type": "thinking_delta", "text": d.get("thinking", "")}
            elif t == "assistant":
                blocks = m["message"].get("content", [])
                text = "".join(b.get("text", "") for b in blocks if b.get("type") == "text")
                if text:
                    texts.append(text)
                for b in blocks:
                    if b.get("type") == "tool_use":
                        name = b["name"].removeprefix("mcp__chem__")
                        names[b["id"]] = name
                        yield {"type": "tool_use", "id": b["id"], "name": name,
                               "input": b.get("input", {})}
                        if name == "show_structure":
                            try:
                                inp = b.get("input", {})
                                p = structure_payload(inp.get("smiles"), inp.get("molfile"),
                                                      inp.get("highlight_atoms"))
                                yield {"type": "structure", **p,
                                       "caption": inp.get("caption", "")}
                            except Exception:  # noqa: BLE001
                                pass
                u = m["message"].get("usage") or {}
                yield {"type": "usage", "input_tokens": u.get("input_tokens", 0),
                       "output_tokens": u.get("output_tokens", 0),
                       "cache_read_input_tokens": u.get("cache_read_input_tokens", 0)}
                for k in self.usage:
                    self.usage[k] += u.get(k, 0) or 0
            elif t == "user":
                for b in m["message"].get("content", []):
                    if isinstance(b, dict) and b.get("type") == "tool_result":
                        c = b.get("content")
                        txt = c if isinstance(c, str) else "".join(
                            x.get("text", "") for x in c or [] if isinstance(x, dict))
                        yield {"type": "tool_result", "id": b["tool_use_id"],
                               "name": names.get(b["tool_use_id"], "?"), "text": txt,
                               "is_error": bool(b.get("is_error"))}
                        if names.get(b["tool_use_id"]) == "nmr_process" and \
                                not b.get("is_error"):
                            ev = _spectrum_event(txt)
                            if ev:
                                yield ev
            elif t == "system" and m.get("subtype") == "init":
                self.cc_session = m.get("session_id")
            elif t == "result":
                stop = m.get("subtype")
                if m.get("is_error"):
                    yield {"type": "error", "message": str(m.get("result"))[:500]}
        err = (await proc.stderr.read()).decode(errors="replace")
        await proc.wait()
        if proc.returncode and not texts:
            yield {"type": "error", "message": f"claude exited {proc.returncode}: {err[-500:]}"}
        final = texts[-1] if texts else ""
        self.messages.append({"role": "assistant", "content": [{"type": "text", "text": final}]})
        yield {"type": "done", "stop_reason": stop}


class Engine:
    def __init__(self, cfg: EngineConfig | None = None):
        self.cfg = cfg or EngineConfig()
        self.client = None if self.cfg.backend == "claude-code" else make_client(self.cfg)
        self.label = f"{self.cfg.resolved_model()} via {self.cfg.backend}"
        if self.cfg.system_prompt is None:
            self.system_prompt = default_system_prompt()
        else:
            self.system_prompt = self.cfg.system_prompt
        self.hub = None
        self.skills: dict[str, Path] = {}
        if self.cfg.integrations and self.cfg.tools:
            from claude_chemistry import integrations as ig

            self.skills = ig.skill_dirs()
            if self.cfg.backend != "claude-code":
                self.hub = ig.MCPHub()
            if self.system_prompt:
                self.system_prompt += "\n\n" + ig.skills_index(self.skills) + \
                    "\n\n" + ig.NETWORK_RULE

    async def aclose(self) -> None:
        if self.hub is not None:
            await self.hub.close()

    def rotate_region(self) -> bool:
        """Move to the next Bedrock region that resolves here. False when none is left."""
        if self.cfg.backend != "bedrock":
            return False
        order = [r for r in ("us-west-2", "us-east-2") if r != self.cfg.region]
        tried = getattr(self, "_tried", {self.cfg.region})
        for r in order:
            if r not in tried:
                tried.add(r)
                self._tried = tried
                self.cfg.region = r
                self.client = make_client(self.cfg)
                return True
        return False

    def _session_cls(self) -> type[Session]:
        return ClaudeCodeSession if self.cfg.backend == "claude-code" else Session

    def new_session(self) -> Session:
        return self._session_cls()(self)

    def load_session(self, sid: str) -> Session:
        s = self._session_cls()(self, sid)
        d = json.loads(s.path.read_text())
        s.title, s.messages = d["title"], d["messages"]
        s.history = d.get("history", [])
        return s

    def list_sessions(self) -> list[dict[str, Any]]:
        out = []
        for p in sorted((data_dir() / "sessions").glob("*.json"), reverse=True):
            try:
                d = json.loads(p.read_text())
                out.append({"id": d["id"], "title": d["title"], "updated": d["updated"]})
            except Exception:  # noqa: BLE001
                continue
        return out


async def _demo(prompt: str) -> None:
    s = Engine().new_session()
    async for ev in s.send(prompt):
        t = ev["type"]
        if t in ("text_delta",):
            print(ev["text"], end="", flush=True)
        elif t == "tool_use":
            print(f"\n[tool {ev['name']} {json.dumps(ev['input'])[:200]}]", flush=True)
        elif t == "tool_result":
            print(f"[result{' ERROR' if ev['is_error'] else ''}] {ev['text'][:300]}", flush=True)
        elif t in ("error", "done", "usage"):
            print(f"\n<{ev}>", file=sys.stderr)


if __name__ == "__main__":
    asyncio.run(_demo(" ".join(sys.argv[1:]) or "What is the InChIKey of L-proline?"))


