"""The 40-spectrum processing set: public BMRB raw 1H FIDs of known compounds, each with an
internal TMS reference and assigned 1H shifts. Chosen to look like synthetic and natural-product
work (drugs, alkaloids, steroids, terpenes, heterocycles, phenylpropanoids), across CDCl3,
DMSO-d6, D2O and CD3OD; trivial spectra (alkanes, xylenes, fatty acids, polymers) left out.
Split alternately within each solvent into dev (tune on these) and test (report only these).

    uv run python evals/processing/build_set.py      # downloads into data/
"""

from __future__ import annotations

import json
import re
import urllib.request
from pathlib import Path

HERE = Path(__file__).parent
B = "https://bmrb.io/ftp/pub/bmrb/metabolomics/entry_directories/"
SETS = {  # by solvent: Samuel's priority is CDCl3, DMSO-d6, D2O; then CD3OD. BMRB has no usable CD3CN.
    "CDCl3": ["bmse000511", "bmse000755", "bmse000974", "bmse000482", "bmse000549",
              "bmse000375", "bmse000498", "bmse000500", "bmse000839", "bmse000945",
              "bmse000751", "bmse000758", "bmse000666"],
    "DMSO-d6": ["bmse000924", "bmse000988", "bmse000985", "bmse000989", "bmse000608",
                "bmse000589", "bmse000609", "bmse000584", "bmse000628", "bmse000626",
                "bmse000645"],
    "D2O": ["bmse000649", "bmse000762", "bmse000577", "bmse000105", "bmse000317",
            "bmse000134", "bmse000387", "bmse000147", "bmse000312", "bmse000207",
            "bmse000274"],
    "CD3OD": ["bmse000735", "bmse000779", "bmse000690", "bmse000770", "bmse000648"],
}
#: The four spectra used while building nmr_process (quinidine, neomenthol, menthone, nicotine)
#: must not be scored as held-out: force them into dev, each swapped with a same-solvent peer.
SWAP = {"bmse000375": "bmse000974", "bmse000105": "bmse000649"}
_half = {cid: ("dev" if k % 2 == 0 else "test") for ids in SETS.values() for k, cid in enumerate(ids)}
for _a, _b in SWAP.items():
    _half[_a], _half[_b] = _half[_b], _half[_a]
IDS = [(cid, solv, _half[cid]) for solv, ids in SETS.items() for cid in ids]
FILES = ("acqu", "acqus", "fid", "pulseprogram")


def get(url: str) -> bytes:
    with urllib.request.urlopen(url, timeout=60) as r:
        return r.read()


def main() -> None:
    split = {}
    for cid, solv, half in IDS:
        d = HERE / "data" / cid
        st = d / f"{cid}.str"
        d.mkdir(parents=True, exist_ok=True)
        if not st.exists():
            st.write_bytes(get(B + f"{cid}/{cid}.str"))
            (d / f"{cid}.sdf").write_bytes(get(B + f"{cid}/{cid}.sdf"))
        if not (d / "1H" / "fid").exists():
            sets = re.findall(r'href="(set\d+)/"', get(B + f"{cid}/nmr/").decode())
            for s in sets:
                base = B + f"{cid}/nmr/{s}/1H/"
                if b'"fid"' not in get(base):
                    continue
                (d / "1H").mkdir(exist_ok=True)
                for f in FILES:
                    try:
                        (d / "1H" / f).write_bytes(get(base + f))
                    except Exception:  # noqa: BLE001, S110 - acqu/pulseprogram are optional
                        pass
                (d / "pdata-1").mkdir(exist_ok=True)  # operator's processing, kept apart
                try:
                    (d / "pdata-1" / "procs").write_bytes(get(base + "pdata/1/procs"))
                except Exception:  # noqa: BLE001, S110
                    pass
                break
        split[cid] = {"solvent": solv, "split": half}
        print(cid, solv, half, "fid" if (d / "1H" / "fid").exists() else "NO FID", flush=True)
    (HERE / "split.json").write_text(json.dumps(split, indent=1))


if __name__ == "__main__":
    main()
