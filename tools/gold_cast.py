"""Special versions of existing characters for Mini Golf Town: golden statues, the baker without his hat, the King without his crown.

    python tools/gold_cast.py

Gold: every colour becomes a shade of gold and avatar.json gets "finish": "gold" (shinier, see blender/rbx_import.py).
"""
import json
import os
import shutil
import sys

import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import painted_cast as P  # noqa: E402

RAMP = np.array([[0.36, 0.20, 0.01], [0.86, 0.55, 0.05], [1.0, 0.80, 0.18], [1.0, 0.93, 0.55]])


def ramp(v):
    v = np.clip(v, 0, 1) * (len(RAMP) - 1)
    i = np.minimum(v.astype(int), len(RAMP) - 2)
    u = (v - i)[..., None]
    return RAMP[i] * (1 - u) + RAMP[i + 1] * u


def goldify(path):
    im = np.asarray(Image.open(path).convert("RGBA")).astype(float) / 255
    lum = im[..., :3] @ np.array([0.3, 0.59, 0.11])
    im[..., :3] = ramp(0.38 + 0.5 * lum)
    Image.fromarray((im * 255).round().astype("uint8")).save(path)


def note(name, role, src):
    s = json.load(open(os.path.join(P.SPECS, src + ".json"), encoding="utf8"))
    json.dump(dict(s, name=name, role=role, painted=True, made_by="tools/gold_cast.py"), open(os.path.join(P.SPECS, name + ".json"), "w"), indent=2)


def copy(src, name):
    a, b = os.path.join(P.BUILT, src), os.path.join(P.BUILT, name)
    shutil.copytree(a, b, dirs_exist_ok=True)
    d = json.load(open(os.path.join(b, "avatar.json")))
    d["name"] = name
    return b, d


def gold(src):
    b, d = copy(src, src + "_gold")
    goldify(os.path.join(b, "body.png"))
    for f in {a["texture"] for a in d["accessories"] if a["texture"]}:
        goldify(os.path.join(b, f))
    for a in d["accessories"]:
        t = np.array(a["tint"] or [1, 1, 1], float)
        a["tint"] = [1.0, 1.0, 1.0] if a["texture"] else [float(v) for v in ramp(np.array(0.38 + 0.5 * float(t @ np.array([0.3, 0.59, 0.11]))))]
    d["parts"]["Head"]["color"] = [1.0, 0.80, 0.20]
    d["finish"] = "gold"
    json.dump(d, open(os.path.join(b, "avatar.json"), "w"))
    note(src + "_gold", "%s as a golden statue" % src, src)
    print("built", src + "_gold")


if __name__ == "__main__":
    for n in ("dad", "mom", "ruby"):
        gold(n)
    b, d = copy("lunchlady", "baker_bald")
    d["accessories"] = []
    json.dump(d, open(os.path.join(b, "avatar.json"), "w"))
    note("baker_bald", "the baker without his hat", "lunchlady")
    k = dict(P.CAST["king_putt"], role="King Putt without his crown and robe: he is tiny", hat=None, cape=None,
             bottom=dict(kind="shorts", color="#ffffff", shoes="#EAB892", socks="#EAB892"))
    P.CAST["king_tiny"] = k
    P.build("king_tiny")
    P.CAST["king_red"] = dict(P.CAST["king_putt"], role="King Putt, red with rage", skin="#ff4a32")
    P.build("king_red")
