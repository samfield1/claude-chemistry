"""DECIMER image-to-SMILES (Rajan et al., Nat. Commun. 2023; MIT). Model fetched on first use.

Request: {"images": ["/path/a.png", ...], "hand_drawn": false}
Reply:   {"results": [{"image": str, "smiles": str}]}
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from _common import MODELS, serve

os.environ.setdefault("HOME", str(MODELS))


def setup() -> None:
    from PIL import Image, ImageDraw

    p = MODELS / "_probe.png"
    im = Image.new("RGB", (300, 200), "white")
    d = ImageDraw.Draw(im)
    d.line([(60, 120), (110, 90), (160, 120), (210, 90)], fill="black", width=3)
    im.save(p)
    handle({"images": [str(p)]})


def handle(req: dict) -> dict:
    from DECIMER import predict_SMILES

    hand = bool(req.get("hand_drawn"))
    out = []
    for path in req.get("images", []):
        if not Path(path).is_file():
            out.append({"image": path, "error": "file not found"})
            continue
        try:
            smi = predict_SMILES(path, hand_drawn=hand) if hand else predict_SMILES(path)
            out.append({"image": path, "smiles": smi})
        except Exception as exc:  # noqa: BLE001
            out.append({"image": path, "error": f"{type(exc).__name__}: {exc}"})
    return {"results": out}


if __name__ == "__main__":
    serve(handle, setup)
