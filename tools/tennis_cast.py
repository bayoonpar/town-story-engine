"""The people of the tennis series "Out!" (same method as tools/painted_cast.py, works without Roblox).

    python tools/tennis_cast.py            (re)build all of them

specs (the line judge, lost his glasses: narrator), specs_glasses (the same with his red glasses), specs_bath (striped swimsuit),
double (the other Specs: yellow shirt, red glasses, bow tie), specs_kid / jax_kid (years ago), postman_bare (no more moustache).
Jax himself is the avatar "jax": the rival of every series.
"""
import json
import math
import os
import shutil
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import painted_cast as P  # noqa: E402

RED, NAVY, YEL, WHITE = "#e11d2e", "#1b2f6b", "#ffd21f", "#ffffff"


def _hero(role, top, trim, height=0.92, **kw):
    return dict(role=role, height=height, skin="#F5CDB0", hair="remy", hair_tint=kw.pop("tint", "#b5562a"), fringe=0.36, hat=None,
                top=dict(kind="polo", color=top, trim=trim), bottom=dict(kind="shorts", color=WHITE, shoes=WHITE, socks=NAVY), **kw)


CAST = {
    "specs": _hero("Specs, the line judge who lost his glasses (narrator of Out!)", NAVY, YEL),
    "specs_glasses": _hero("Specs with his red glasses on", NAVY, YEL, glasses=True),
    "specs_kid": _hero("Specs years ago, very small, with his red glasses", NAVY, YEL, height=0.7, glasses=True),
    "specs_kid_bare": _hero("Specs years ago, his glasses just fell off", NAVY, YEL, height=0.7),
    "double": _hero("the other Specs: neat, yellow shirt, red glasses, bow tie", YEL, NAVY, glasses=True, bow=True),
    "double_bare": _hero("the other Specs without his glasses", YEL, NAVY, bow=True),
}
CAST["specs_bath"] = dict(_hero("Specs in the bath (striped swimsuit)", "#2f7df6", WHITE), top=dict(kind="stripes", color="#2f7df6", trim=WHITE))


def _torus(cx, cy, cz, R, r, n=24, m=8):
    """A ring that faces -z (the front of a head)."""
    return P._shell([[(cx + (R + r * math.cos(q)) * math.cos(a), cy + (R + r * math.cos(q)) * math.sin(a), cz + r * math.sin(q))
                      for a in (2 * math.pi * j / n for j in range(n))] for q in np.linspace(-math.pi, math.pi, m + 1)])


def glasses(y=0.09, z=-0.68):
    out = [P._acc("glasses", _torus(sx * 0.27, y, z, 0.215, 0.05), RED) for sx in (-1, 1)]
    bars = [((0.14, 0.07, 0.07), (0, y + 0.03, z), 0)] + [((0.06, 0.08, 0.75), (sx * 0.64, y + 0.05, z + 0.36), 0) for sx in (-1, 1)] \
        + [((0.18, 0.07, 0.07), (sx * 0.56, y + 0.05, z + 0.01), 0) for sx in (-1, 1)]
    return out + [P._acc("glasses bars", P._blocks(bars), RED)]


def bow():
    out = [P._acc("bow tie", P._blocks([((0.34, 0.3, 0.12), (sx * 0.24, 0.72, -0.58), 0) for sx in (-1, 1)] + [((0.16, 0.18, 0.16), (0, 0.72, -0.6), 0)]), RED)]
    for a in out:
        a["part"] = "Torso"
    return out


def _copy(src, name, role, height=None, drop=None):
    """A bundled character again, with one thing changed."""
    dst = os.path.join(P.BUILT, name)
    shutil.copytree(os.path.join(P.BUILT, src), dst, dirs_exist_ok=True)
    p = os.path.join(dst, "avatar.json")
    d = json.load(open(p))
    d["name"], d["height"] = name, height or d["height"]
    d["accessories"] = [a for a in d["accessories"] if not (drop and drop in a["name"])]
    json.dump(d, open(p, "w"))
    s = json.load(open(os.path.join(P.SPECS, src + ".json")))
    s.update(name=name, role=role, height=d["height"], made_by="tools/tennis_cast.py")
    json.dump(s, open(os.path.join(P.SPECS, name + ".json"), "w"), indent=2)
    print("built", name)


def build(name):
    S = CAST[name]
    P.CAST[name] = S
    P.build(name)
    p = os.path.join(P.BUILT, name, "avatar.json")
    d = json.load(open(p))
    d["accessories"] += (glasses() if S.get("glasses") else []) + (bow() if S.get("bow") else [])
    json.dump(d, open(p, "w"))
    p = os.path.join(P.SPECS, name + ".json")
    d = json.load(open(p))
    d["made_by"] = "tools/tennis_cast.py"
    json.dump(d, open(p, "w"), indent=2)


if __name__ == "__main__":
    for n in CAST:
        build(n)
    _copy("jax", "jax_kid", "Jax years ago, when he still laughed", height=0.76)
    _copy("fogg", "postman_bare", "the postman without his moustache", drop="mustache")
