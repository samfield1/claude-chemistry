"""The one way into the app: `claude-chem serve` (or `python -m claude_chemistry.app`).

    claude-chem serve                       # Bedrock, opens your browser
    claude-chem serve --backend claude-code # Opus 5.5 on the user's plan (synthesis works here)
    claude-chem serve --fake                # scripted engine, no model calls, for UI work
    claude-chem serve --sidecar-job 4874…   # run Simply2D/retrosynthesis in that Slurm job

Before starting the server it checks what would otherwise fail on the first message: the AWS SSO
session (and offers `aws sso login`), and whether the remembered garibaldi allocation for the
sidecar tools is still running. A job id given once is remembered in
~/.config/claude-chemistry/sidecar.json. `--window` uses pywebview instead of the browser;
pywebview is imported lazily because GTK/Qt is usually missing in WSL.
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import socket
import subprocess
import sys
import threading
import webbrowser
from pathlib import Path
from typing import Any

DEFAULT_PORT = 8765
SIDECAR_CFG = Path.home() / ".config" / "claude-chemistry" / "sidecar.json"
SIDECAR_DEFAULT = {"host": "garibaldi", "base": "/gpfs/home/smansfield/claude-jobs/sidecars"}


def _say(msg: str) -> None:
    print(f"  {msg}", flush=True)


def build_engine(fake: bool) -> Any:
    if fake:
        from claude_chemistry.app.fake_engine import FakeEngine

        return FakeEngine()
    try:
        from claude_chemistry.engine import Engine, EngineConfig
    except ImportError as exc:
        raise SystemExit(
            f"claude_chemistry.engine is not available ({exc}). Run with --fake for the UI demo."
        ) from exc
    return Engine(EngineConfig())


# ---------------------------------------------------------------------------------------------
# Preflight


def check_aws(login: bool) -> bool:
    """True if the Bedrock profile has a live session; offer `aws sso login` if not."""
    profile = os.environ.setdefault("AWS_PROFILE", "SAM-scripps")
    if not shutil.which("aws"):
        _say("aws CLI not found; Bedrock calls will fail unless credentials are in the env.")
        return False

    def ok() -> bool:
        r = subprocess.run(["aws", "sts", "get-caller-identity", "--profile", profile],
                           check=False, capture_output=True, timeout=30)
        return r.returncode == 0

    if ok():
        _say(f"AWS: session for {profile} is valid.")
        return True
    _say(f"AWS: session for {profile} has expired.")
    if login and sys.stdin.isatty():
        _say("running `aws sso login` (a browser tab will open)...")
        subprocess.run(["aws", "sso", "login", "--profile", profile], check=False)
        if ok():
            _say("AWS: logged in.")
            return True
    _say(f"run `aws sso login --profile {profile}`, or start with --backend claude-code.")
    return False


def _load_sidecar_cfg() -> dict[str, str]:
    try:
        return {**SIDECAR_DEFAULT, **json.loads(SIDECAR_CFG.read_text())}
    except (OSError, ValueError):
        return dict(SIDECAR_DEFAULT)


def _job_running(host: str, jobid: str) -> bool:
    try:
        r = subprocess.run(
            ["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=8", host,
             f"squeue -h -j {jobid} -t RUNNING -o %i"],
            check=False, capture_output=True, text=True, timeout=20)
    except (OSError, subprocess.TimeoutExpired):
        return False
    return r.returncode == 0 and jobid in r.stdout


def setup_sidecars(jobid: str | None) -> None:
    """Point CHEM_REMOTE_SIDECAR at a live allocation, or say the tools will run locally."""
    if os.environ.get("CHEM_REMOTE_SIDECAR") and not jobid:
        _say("sidecars: using CHEM_REMOTE_SIDECAR from the environment.")
        return
    cfg = _load_sidecar_cfg()
    if jobid:
        cfg["jobid"] = jobid
        SIDECAR_CFG.parent.mkdir(parents=True, exist_ok=True)
        SIDECAR_CFG.write_text(json.dumps(cfg, indent=2) + "\n")
    if not cfg.get("jobid"):
        _say("sidecars: no cluster job set; Simply2D/retrosynthesis run locally "
             "(pass --sidecar-job JOBID to use garibaldi).")
        return
    if not _job_running(cfg["host"], cfg["jobid"]):
        _say(f"sidecars: job {cfg['jobid']} on {cfg['host']} is not running (or ssh failed); "
             "tools run locally. Start an allocation and pass --sidecar-job.")
        return
    os.environ["CHEM_REMOTE_SIDECAR"] = ";".join(
        f"{k}={cfg[k]}" for k in ("host", "jobid", "base"))
    _say(f"sidecars: on {cfg['host']} in job {cfg['jobid']}.")


def _free_port(preferred: int) -> int:
    with socket.socket() as s:
        try:
            s.bind(("127.0.0.1", preferred))
            return preferred
        except OSError:
            return 0


def open_browser(url: str) -> None:
    # In WSL, hand the URL to Windows; localhost is forwarded.
    for cmd in (["wslview", url], ["explorer.exe", url]):
        if shutil.which(cmd[0]):
            subprocess.Popen(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            return
    webbrowser.open(url)


# ---------------------------------------------------------------------------------------------


def add_arguments(ap: argparse.ArgumentParser) -> None:
    ap.add_argument("--backend", choices=["bedrock", "claude-code"], default=None,
                    help="model backend (default: $CHEM_BACKEND or bedrock)")
    ap.add_argument("--fake", action="store_true", help="scripted engine, no model calls")
    ap.add_argument("--port", type=int, default=DEFAULT_PORT,
                    help=f"port (default {DEFAULT_PORT}; random if busy)")
    ap.add_argument("--sidecar-job", default=None,
                    help="garibaldi Slurm job id to run the sidecar tools in (remembered)")
    ap.add_argument("--no-browser", action="store_true", help="just print the URL")
    ap.add_argument("--window", action="store_true", help="pywebview window instead of a browser")
    ap.add_argument("--browser", action="store_true", help=argparse.SUPPRESS)  # old flag, no-op
    ap.add_argument("--no-login", action="store_true",
                    help="do not offer `aws sso login` when the session has expired")


def serve(args: argparse.Namespace) -> int:
    if args.backend:
        os.environ["CHEM_BACKEND"] = args.backend
    backend = os.environ.setdefault("CHEM_BACKEND", "bedrock")

    print("Claude Chemistry", flush=True)
    if args.fake:
        _say("engine: scripted (--fake), no model calls.")
    else:
        _say(f"engine: {backend}")
        if backend == "bedrock":
            check_aws(login=not args.no_login)
            _say("note: Bedrock refuses total-synthesis planning; use --backend claude-code "
                 "to demo routes.")
        setup_sidecars(args.sidecar_job)

    from claude_chemistry.app.server import ServerThread, create_app

    app = create_app(build_engine(args.fake))
    srv = ServerThread(app, port=_free_port(args.port)).start()
    url = srv.url

    if args.window:
        try:
            import webview
        except ImportError:
            print("pywebview is not installed (uv sync --extra desktop); opening the browser.",
                  file=sys.stderr)
        else:
            webview.create_window("Claude Chemistry", url, width=1480, height=920,
                                  min_size=(1000, 640), background_color="#FAF9F5")
            webview.start()
            srv.stop()
            return 0

    print(f"\n  -> {url}\n", flush=True)
    if not args.no_browser:
        open_browser(url)
    print("Ctrl-C to stop.", flush=True)
    try:
        threading.Event().wait()
    except KeyboardInterrupt:
        pass
    srv.stop()
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="claude-chem serve", description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    add_arguments(ap)
    return serve(ap.parse_args(argv))


if __name__ == "__main__":
    raise SystemExit(main())
