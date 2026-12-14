"""Names: Orthonym (SMILES -> IUPAC name, read back by OPSIN; MIT) and OPSIN (name -> SMILES; MIT).

Request: {"op": "name", "smiles": [...], "tier": "best-effort"}
         {"op": "parse", "names": [...]}
Reply:   {"results": [{"smiles", "name", "tier"}]}  /  {"results": [{"name", "smiles"}]}
"""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from _common import serve

BIN = Path(sys.executable).parent
os.environ["PATH"] = f"{BIN}{os.pathsep}{os.environ.get('PATH', '')}"
os.environ.setdefault("JAVA_HOME", str(BIN.parent / "lib" / "jvm"))


def setup() -> None:
    from orthonym import jars
    jars.fetch_all() if hasattr(jars, "fetch_all") else jars.find_jar("opsin")
    print(handle({"op": "name", "smiles": ["CCO"]}))


def _opsin_jar() -> str:
    from orthonym import jars
    jar = jars.find_jar("opsin")
    if not jar:
        raise RuntimeError("OPSIN jar missing; run setup")
    return jar


def handle(req: dict) -> dict:
    if req.get("op") == "parse":
        names = [n.strip() for n in req.get("names", [])]
        p = subprocess.run(["java", "-jar", _opsin_jar(), "-osmi", "--allowRadicals"],
                           input="\n".join(names) + "\n", capture_output=True, text=True,
                           timeout=120)
        lines = p.stdout.split("\n")
        return {"results": [{"name": n, "smiles": (lines[i].strip() if i < len(lines) else "")}
                            for i, n in enumerate(names)], "log": p.stderr[-800:]}
    from orthonym import name_compound
    tier = req.get("tier") or "best-effort"
    out = []
    for smi in req.get("smiles", []):
        try:
            r = name_compound(smi, include_confidence=True, emit_tier=tier)
            out.append({"smiles": smi, "name": r.get("name") or "", "tier": r.get("tier") or "",
                        "reason": (r.get("abstention") or r.get("limit") or "")})
        except Exception as exc:  # noqa: BLE001
            out.append({"smiles": smi, "name": "", "tier": "abstain",
                        "reason": f"{type(exc).__name__}: {exc}"})
    return {"results": out}


if __name__ == "__main__":
    serve(handle, setup)
