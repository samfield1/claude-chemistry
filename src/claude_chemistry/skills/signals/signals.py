#!/usr/bin/env python3
"""Read-only CLI for Samuel's Revvity Signals Notebook (Scripps tenant).

Credentials come from $SIGNALS_BASE_URL / $SIGNALS_API_KEY, set globally in
~/.claude/settings.json and backed by ~/.config/signals/signals.env (0600).
They are never printed, logged, or echoed. Resolution order:
  1. $SIGNALS_BASE_URL + $SIGNALS_API_KEY
  2. ~/.config/signals/signals.env   (or $SIGNALS_ENV_FILE)
  3. rxnrecap config.toml            [DEPRECATED — a one-session project on /mnt/c;
                                      do not rely on it, it may disappear]

Usage:
  signals.py notebooks
  signals.py experiments <notebook-eid|notebook-name>
  signals.py entity <eid>
  signals.py children <eid>
  signals.py text <text-eid>
  signals.py export <eid> [--format cdxml] [-o OUT]
  signals.py search <name-substring> [--type experiment]
  signals.py dump <experiment-eid>        # experiment + all children, one screen

Notes (verified 2026-12-10):
  - A notebook is a `journal` entity in this tenant.
  - GET /entities/{eid}/children takes NO query params; passing page[limit] -> HTTP 400.
    Pagination follows JSON:API links.next.
  - Name search is tokenized, so hyphenated names ("SAM-Tl") may not match. Prefer eids.
  - Export: chemicalDrawing -> /entities/{eid}/export?format=cdxml ; text -> /export
"""

from __future__ import annotations

import argparse
import os
import sys
import tomllib
from pathlib import Path

import httpx

ENV_FILE = Path.home() / ".config/signals/signals.env"
DEFAULT_CONFIG = Path("/mnt/c/Users/SMansfield/Claude/ScrippsRxnRecap/config.toml")  # deprecated
JSON_API = "application/vnd.api+json"


def _from_env_file(path: Path) -> tuple[str, str]:
    """Parse `export KEY="value"` lines. Returns ('', '') if the file is absent."""
    if not path.is_file():
        return "", ""
    found: dict[str, str] = {}
    for line in path.read_text().splitlines():
        line = line.strip().removeprefix("export ").strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, _, v = line.partition("=")
        found[k.strip()] = v.strip().strip("\"'")
    return found.get("SIGNALS_BASE_URL", ""), found.get("SIGNALS_API_KEY", "")


def credentials() -> tuple[str, str]:
    base, key = os.environ.get("SIGNALS_BASE_URL", ""), os.environ.get("SIGNALS_API_KEY", "")
    if base and key:
        return base, key

    base2, key2 = _from_env_file(Path(os.environ.get("SIGNALS_ENV_FILE", ENV_FILE)))
    base, key = base or base2, key or key2
    if base and key:
        return base, key

    # Deprecated legacy fallback; rxnrecap is a stale one-session project on /mnt/c.
    legacy = Path(os.environ.get("SIGNALS_CONFIG", DEFAULT_CONFIG))
    if legacy.is_file():
        cfg = tomllib.loads(legacy.read_text()).get("signals") or {}
        if cfg.get("base_url") and cfg.get("api_key"):
            print(f"warning: falling back to deprecated {legacy}", file=sys.stderr)
            return str(cfg["base_url"]), str(cfg["api_key"])

    sys.exit(
        "No Signals credentials. Expected $SIGNALS_BASE_URL and $SIGNALS_API_KEY "
        f"(set in ~/.claude/settings.json) or {ENV_FILE}.\n"
        "In a shell outside Claude Code:  source ~/.config/signals/signals.env"
    )


def client() -> httpx.Client:
    base, key = credentials()
    return httpx.Client(
        base_url=base.rstrip("/"),
        headers={"x-api-key": key, "Accept": JSON_API},
        timeout=60.0,
    )


def _get(c: httpx.Client, url: str, **kw) -> dict:
    r = c.get(url, **kw)
    if r.is_error:
        sys.exit(f"HTTP {r.status_code} on {url}\n{r.text[:800]}")
    return r.json()


def paged(c: httpx.Client, url: str) -> list[dict]:
    """Follow JSON:API links.next. Do not add query params to /children (400)."""
    out: list[dict] = []
    while url:
        doc = _get(c, url)
        out.extend(doc.get("data", []))
        url = (doc.get("links") or {}).get("next") or ""
    return out


def search(c: httpx.Client, entity_type: str, name: str | None = None) -> list[dict]:
    q: dict = {"$and": [{"$match": {"field": "type", "value": entity_type, "mode": "keyword"}}]}
    if name:
        q["$and"].append({"$match": {"field": "name", "value": name}})
    r = c.post("/entities/search", json={"query": q, "options": {"sort": {"modifiedAt": "desc"}}})
    if r.is_error:
        sys.exit(f"HTTP {r.status_code} on search\n{r.text[:800]}")
    return r.json().get("data", [])


def row(e: dict) -> str:
    a = e.get("attributes", {})
    return f"{e.get('id', a.get('eid', '?')):<34} {str(a.get('createdAt', ''))[:10]}  {a.get('name', '?')}"


def resolve_notebook(c: httpx.Client, ref: str) -> str:
    if ref.startswith(("journal:", "notebook:")):
        return ref
    for nb in search(c, "journal"):
        if nb.get("attributes", {}).get("name", "").lower() == ref.lower():
            return nb["id"]
    sys.exit(f"No notebook named {ref!r}. Run `signals.py notebooks`.")


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("notebooks")
    for name in ("experiments", "entity", "children", "text", "dump"):
        sp = sub.add_parser(name)
        sp.add_argument("eid")
    sp = sub.add_parser("export")
    sp.add_argument("eid")
    sp.add_argument("--format", default=None)
    sp.add_argument("-o", "--out", default=None)
    sp = sub.add_parser("search")
    sp.add_argument("name")
    sp.add_argument("--type", default="experiment")
    args = p.parse_args()

    with client() as c:
        if args.cmd == "notebooks":
            for e in search(c, "journal"):
                print(row(e))

        elif args.cmd == "experiments":
            for e in paged(c, f"/entities/{resolve_notebook(c, args.eid)}/children"):
                if str(e.get("id", "")).startswith("experiment:"):
                    print(row(e))

        elif args.cmd == "children":
            for e in paged(c, f"/entities/{args.eid}/children"):
                a = e.get("attributes", {})
                print(f"{a.get('type', '?'):<18} {e.get('id', '?'):<34} {a.get('name', '')}")

        elif args.cmd == "entity":
            import json

            print(json.dumps(_get(c, f"/entities/{args.eid}").get("data", {}), indent=2)[:12000])

        elif args.cmd == "text":
            r = c.get(f"/entities/{args.eid}/export", headers={"Accept": "*/*"})
            print(r.text if not r.is_error else f"HTTP {r.status_code}: {r.text[:500]}")

        elif args.cmd == "export":
            url = f"/entities/{args.eid}/export" + (f"?format={args.format}" if args.format else "")
            r = c.get(url, headers={"Accept": "*/*"})
            if r.is_error:
                sys.exit(f"HTTP {r.status_code}: {r.text[:500]}")
            if args.out:
                Path(args.out).write_bytes(r.content)
                print(f"wrote {args.out} ({len(r.content)} bytes)")
            else:
                sys.stdout.write(r.text)

        elif args.cmd == "search":
            for e in search(c, args.type, args.name):
                print(row(e))

        elif args.cmd == "dump":
            a = _get(c, f"/entities/{args.eid}").get("data", {}).get("attributes", {})
            print(f"== {a.get('name', '?')}  ({args.eid})  created {str(a.get('createdAt', ''))[:10]}\n")
            for e in paged(c, f"/entities/{args.eid}/children"):
                ca = e.get("attributes", {})
                kind, ceid = ca.get("type", "?"), e.get("id", "?")
                print(f"-- {kind}  {ceid}  {ca.get('name', '')}")
                if kind in ("text", "richText"):
                    r = c.get(f"/entities/{ceid}/export", headers={"Accept": "*/*"})
                    if not r.is_error:
                        body = r.text.strip()
                        print(body[:4000] + ("\n…[truncated]" if len(body) > 4000 else ""))
                print()


if __name__ == "__main__":
    main()
