"""Simply2D shift prediction (KratenaLab; code MIT, weights CC BY 4.0, doi:10.48436/3grjr-bv496).

Request: {"smiles": [...], "solvent": "CDCl3" | "", "nuclei": ["13C", "1H"]}
Reply:   {"results": {smiles: {"13C": {atom_idx: ppm}, "1H": {atom_idx: ppm}}}}
Atom indices are RDKit atom order of the input SMILES, as upstream predict.py reports them.
"""

from __future__ import annotations

import csv
import json
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from _common import MODELS, download, extract_member, serve

REC = "https://researchdata.tuwien.ac.at/api/records/3grjr-bv496/files/{}/content"
CKPT = {
    "13C": ("simply2d_models_13c.zip", "models/simply2d_13c_round2.pt",
            "3e09867877a53dfaa1c389c24af55280fdc41798e2d1dd9488cba4febce44b6f"),
    "1H": ("simply2d_models_1h.zip", "models/h1_dedicated_r2.pt",
           "c5e71c9b21e28cf1cf4e475ce01977491652bfd8d70881bac9bcd1d07221eb95"),
}
CODE_SHA = "7be4108322dacd38b28630a3177a8d13d7f0574d056f03d386019392786e30f8"


def code_dir() -> Path:
    return MODELS / "code"


def setup() -> None:
    z = download(REC.format("simply2d_code.zip"), MODELS / "simply2d_code.zip", CODE_SHA)
    with zipfile.ZipFile(z) as zf:
        zf.extractall(code_dir())
    for nuc, (zname, member, sha) in CKPT.items():
        print(f"fetching {nuc} checkpoint {member}", flush=True)
        extract_member(REC.format(zname), member, MODELS / Path(member).name, sha)


def predict_py() -> Path:
    hits = sorted(code_dir().rglob("simply2d/predict.py"))
    if not hits:
        raise RuntimeError("Simply2D code missing; run setup")
    return hits[0]


def handle(req: dict) -> dict:
    smiles = [s for s in req.get("smiles", []) if s]
    solvent = req.get("solvent") or ""
    nuclei = req.get("nuclei") or ["13C", "1H"]
    script = predict_py()
    out: dict = {s: {} for s in smiles}
    with tempfile.TemporaryDirectory() as td:
        inp = Path(td) / "in.csv"
        with open(inp, "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["smiles", "solvent"])
            for s in smiles:
                w.writerow([s, solvent])
        for nuc in nuclei:
            ck = MODELS / Path(CKPT[nuc][1]).name
            if not ck.is_file():
                raise RuntimeError(f"{nuc} checkpoint missing; run setup")
            res = Path(td) / f"{nuc}.json"
            p = subprocess.run([sys.executable, str(script), str(ck), str(inp), str(res),
                                "--device", "cpu"], capture_output=True, text=True,
                               cwd=str(script.parent.parent))
            if p.returncode != 0:
                raise RuntimeError(f"predict.py ({nuc}) failed: {p.stderr[-1200:]}")
            data = json.loads(res.read_text())
            for s, per in data.items():
                if nuc in per:
                    out.setdefault(s, {})[nuc] = per[nuc]
    return {"results": out}


if __name__ == "__main__":
    serve(handle, setup)
