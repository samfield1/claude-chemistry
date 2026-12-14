---
name: signals
description: Read Samuel's Revvity Signals Notebook ELN (Scripps tenant) — notebooks, experiments, procedures, ChemDraw schemes as CDXML. Load when asked about a notebook page or notebook name (SAM-S, SAM-Tl, SAM-Al, AAT02, Streptogramins, Dawson Lab), an experiment code like "Tl-093" or "S-041", "my notebook", "the ELN", "Signals", or when a route/procedure/scheme should be pulled from the lab notebook rather than guessed.
---

# Revvity Signals Notebook (Scripps tenant)

Samuel's lab ELN. Read-only access via REST (JSON:API), `x-api-key` header.

## Credentials — environment variables

`SIGNALS_BASE_URL` and `SIGNALS_API_KEY` are set globally in `~/.claude/settings.json`
(`env` block), so every Claude Code session in every project has them. Source of truth is
`~/.config/signals/signals.env` (0600) — shell-sourceable for use outside Claude Code:

```bash
source ~/.config/signals/signals.env
```

Resolution order in the CLI: env vars → `~/.config/signals/signals.env` (or `$SIGNALS_ENV_FILE`)
→ rxnrecap `config.toml` (**deprecated**, warns on stderr; that's a stale one-session project
on `/mnt/c` — do not rely on it, and don't reintroduce it as a dependency).

**Never** print, log, echo, or transmit the key. Don't paste it into a project config, a
transcript, or any request to an outside service. Tenant:
`scripps-site.signalsresearch2.revvitycloud.com`.

To rotate: edit `~/.config/signals/signals.env`, then mirror the new value into the `env` block
of `~/.claude/settings.json`.

## Use the CLI

```bash
cd ~/claude-lab && uv run python ~/.claude/skills/signals/signals.py <cmd>
```

(Any uv project with `httpx` works; `~/claude-lab` and `~/sidekick` both do. Stdlib + httpx only.)

| command | what it does |
|---|---|
| `notebooks` | list every notebook visible to the key |
| `experiments <nb-eid\|nb-name>` | experiments in a notebook (name match is case-insensitive exact) |
| `dump <experiment-eid>` | experiment + all children, with text bodies inlined — **start here** |
| `children <eid>` | child entities with their types |
| `entity <eid>` | raw JSON:API attributes |
| `text <text-eid>` | a text entity's body |
| `export <eid> --format cdxml -o f.cdxml` | ChemDraw scheme as CDXML |
| `search <name> [--type experiment]` | name search (tokenized — see gotcha) |

## Notebooks (verified 2026-12-10)

| name | eid |
|---|---|
| SAM-S | `journal:432528c2-a4dc-4b66-ba41-b4e7c67c6093` |
| SAM-Tl | `journal:a5b54a00-3322-45c7-bea3-23d2871e54b6` |
| SAM-Al | `journal:01002a8e-7a7c-4fa9-947f-63d74c639f70` |
| Streptogramins A - 47 Upscale, Right Half, Propristin Synthesis | `journal:c31f633a-a583-4e4f-b087-62a1a0b51e6d` |
| AAT02 | `journal:2397b2cb-b858-4bcc-a0f5-17a99fab8a74` |
| Sam Mansfield @ Dawson Lab | `journal:2e3c743e-0711-43a9-8ad8-ef008edb7899` |
| DEFAULT_NOTEBOOK | `journal:0727168b-9e76-45d8-918b-ec5a1114b959` |

Experiments are named by notebook prefix and number: SAM-Tl holds `Tl-001`…`Tl-115+`
(benzoxazinones as peptide macrocyclic glues).

## Gotchas (verified 2026-12-10)

- A notebook is a **`journal`** entity here, not `notebook`. Older Revvity docs say otherwise.
- `GET /entities/{eid}/children` accepts **no query params** — adding `page[limit]` returns
  **HTTP 400**. Paginate by following JSON:API `links.next` (the CLI does this).
- Name search is **tokenized**, so hyphenated names like `SAM-Tl` may not match exactly.
  Prefer eids; the CLI resolves notebook names client-side instead of trusting search.
- Export endpoints return CDXML/HTML, not JSON:API — they need `Accept: */*` or they 406.

## Related code (don't rewrite these)

- `/mnt/c/Users/SMansfield/Claude/ScrippsRxnRecap/src/rxnrecap/signals/client.py` — the fuller
  Python client (stoichiometry, drawing export). Use it when you need more than the CLI.
- `~/sidekick/src/sidekick/signals_import.py` — SIdekick's route importer: experiment →
  chemicalDrawing → stoichiometry table → compounds/steps/runs. The reference for how
  stoichiometry maps onto a synthetic route.

## Handling what you read

Notebook content is **unpublished, pre-publication** lab data. Do not paste structures, routes,
shifts, or yields into third-party prediction servers, online sketchers, or any outside service.
Summarize into the local project; cite the experiment code (e.g. `Tl-093`) as the source.
