"""Visual spot-check: FT + automatic phase of a random sample of picked FIDs, truth shifts as ticks.

    uv run python evals/processing/final400/spotcheck.py 16     # -> spotcheck/*.png
"""

from __future__ import annotations

import sys

sys.path.pop(0)  # this folder's select.py would shadow the stdlib `select` (matplotlib needs it)

import json  # noqa: E402
import random  # noqa: E402
from pathlib import Path  # noqa: E402

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import nmrglue as ng  # noqa: E402
import numpy as np  # noqa: E402

HERE = Path(__file__).parent


def spectrum(d: Path) -> tuple[np.ndarray, np.ndarray]:
    dic, fid = ng.bruker.read(str(d / "1H"))
    ac = dic["acqus"]
    data = ng.bruker.remove_digital_filter(dic, fid)
    data = ng.proc_base.em(data, 0.5 / ac["SW_h"])
    spec = ng.proc_base.fft(ng.proc_base.zf_size(data, 65536))
    spec = ng.proc_autophase.autops(spec, "acme", disp=False)
    spec = ng.proc_base.di(spec)[::-1]
    n = spec.size
    sw, o1 = ac["SW_h"] / ac["SFO1"], ac["O1"] / ac["SFO1"]
    ppm = o1 + sw / 2 - np.arange(n) * sw / n
    return ppm, spec


def main(k: int) -> None:
    man = json.loads((HERE / "manifest.json").read_text())
    random.seed(23)
    rows = random.sample(man, min(k, len(man)))
    out = HERE / "spotcheck"
    out.mkdir(exist_ok=True)
    for r in rows:
        d = HERE / "data" / r["id"]
        ppm, spec = spectrum(d)
        tr = json.loads((d / "truth.json").read_text())
        fig, ax = plt.subplots(figsize=(10, 3))
        sel = (ppm > -0.5) & (ppm < 12)
        ax.plot(ppm[sel], spec[sel], lw=0.6, color="k")
        top = np.percentile(spec[sel], 99.5)
        ax.set_ylim(-0.05 * top, 1.2 * top)
        for s in tr["signals"]:
            x = s["shift"] if s["shift"] is not None else sum(s["range"]) / 2
            ax.axvline(x, color="tab:red", lw=0.5, alpha=0.6)
        ax.invert_xaxis()
        ax.set_title(f"{r['id']}  {r['solvent']}  {r['field_MHz']:.0f} MHz  {tr['type']}  "
                     f"S/N20 {r.get('sn20_quick')}  (red: truth shifts, unreferenced axis)",
                     fontsize=8)
        fig.tight_layout()
        fig.savefig(out / f"{r['id']}.png", dpi=90)
        plt.close(fig)
        print(r["id"])


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 16)
