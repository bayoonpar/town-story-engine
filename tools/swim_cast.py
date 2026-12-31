"""The people of the swimming series "Sink or Swim" (same method as tools/painted_cast.py, works without Roblox).

    python tools/swim_cast.py            (re)build all of them

milo_swim (narrator, orange armbands), milo_bare (the armbands went pop), kai_swim (big brother, the fastest swimmer), kai_baby (with a dummy),
jax_swim (the rival, goggles), lifeguard (red cap, moustache: the man in the chair), guard_real (the real one: yellow cap), gran_swim (Milo and Kai's grandma).
"""
import json
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import painted_cast as P  # noqa: E402

BROWN, PALE = "#8D5A3B", "#F5CDB0"
ORANGE, RED, WHITE, YEL, TEAL, NAVY = "#ff7a1a", "#e11d2e", "#ffffff", "#ffd21f", "#12b5c9", "#1b2f6b"


def swimmer(role, skin, hair, top, trim, shorts, kind="polo", height=1.0, **kw):
    return dict(role=role, height=height, skin=skin, hair=hair, hat=kw.pop("hat", None), top=dict(kind=kind, color=top, trim=trim),
                bottom=dict(kind=kw.pop("leg", "shorts"), color=shorts, shoes=kw.pop("shoes", skin), socks=kw.pop("socks", skin)), **kw)


CAST = {
    "milo_swim": swimmer("Milo, who can't swim (narrator of Sink or Swim): orange armbands", BROWN, "milo", TEAL, WHITE, ORANGE, "stripes", bands=True),
    "milo_bare": swimmer("Milo after his armbands went pop", BROWN, "milo", TEAL, WHITE, ORANGE, "stripes"),
    "kai_swim": swimmer("Kai, Milo's big brother, the fastest swimmer in town", BROWN, "kai", YEL, NAVY, NAVY, "suit"),
    "kai_baby": swimmer("Kai as a baby, with a dummy", BROWN, "kai", YEL, WHITE, WHITE, "suit", dummy=True),
    "jax_swim": swimmer("Jax at the pool: goggles on his head", PALE, "jax", "#1d6bff", WHITE, "#111827", "suit", goggles=True),
    "lifeguard": swimmer("the man in the lifeguard's chair (he never gets in the water)", "#EAB892", "fogg:mustache", RED, WHITE, WHITE, "polo", 1.15,
                         hat=dict(kind="cap", color=RED, brim=RED), shoes=RED, socks=WHITE),
    "guard_real": swimmer("the real lifeguard: ten years as a crocodile", "#6B4430", "kai", YEL, RED, RED, "polo", 1.12,
                          hat=dict(kind="cap", color=YEL, brim=YEL)),
    "gran_swim": swimmer("Milo and Kai's grandma in her swimsuit", BROWN, "grandma", "#c026d3", "#ffd6fa", "#c026d3", "stripes", leg="skirt"),
}

_top = P.paint_top


def paint_top(part, x, y, z, n, S):
    """One more kind of top: "suit", a swimsuit with bare arms and a coloured stripe down each side."""
    t = S["top"]
    if t["kind"] != "suit":
        return _top(part, x, y, z, n, S)
    skin, base, trim = P.rgb(S["skin"]), P.rgb(t["color"]), P.rgb(t["trim"])
    if part == "arm":
        return np.tile(skin, (len(x), 1))
    out = np.tile(base, (len(x), 1))
    out[np.abs(x) > 0.78] = trim
    if n[1] > 0.5:
        out[np.abs(x) < 0.45] = skin
    elif abs(n[1]) < 0.5:
        out[(np.abs(x) < 0.45) & (y > 0.62 + 0.5 * np.abs(x))] = skin
        out[(np.abs(y + 0.1) < 0.09)] = trim
    return out


P.paint_top = paint_top


def _band(part):
    """A blown-up orange armband round an upper arm."""
    ring = P._shell([[((0.70 + 0.24 * math.cos(q)) * math.cos(a), 0.34 + 0.36 * math.sin(q), (0.70 + 0.24 * math.cos(q)) * math.sin(a))
                      for a in (2 * math.pi * j / 28 for j in range(28))] for q in np.linspace(-math.pi, math.pi, 13)])
    stripe = P._shell([[((0.955 + r) * math.cos(a), y, (0.955 + r) * math.sin(a)) for a in (2 * math.pi * j / 28 for j in range(28))]
                       for r, y in ((-0.05, 0.27), (0.0, 0.27), (0.0, 0.41), (-0.05, 0.41))])
    out = [P._acc("armband", ring, ORANGE), P._acc("armband stripe", stripe, WHITE)]
    for a in out:
        a["part"] = part
    return out


def _dummy():
    return [P._acc("dummy", P._ball((0, -0.24, -0.74), 0.13), "#38bdf8"), P._acc("dummy", P._ball((0, -0.24, -0.66), 0.19), WHITE)]


def _goggles():
    out = []
    for sx in (-1, 1):
        out.append(P._acc("goggles", P._blocks([((0.42, 0.30, 0.16), (sx * 0.27, 0.47, -0.66), 0)]), "#38bdf8"))
        out.append(P._acc("goggles rim", P._blocks([((0.50, 0.38, 0.10), (sx * 0.27, 0.47, -0.62), 0)]), "#111827"))
    ring = P._shell([P._ring(r, r, y, 0.0) for r, y in ((0.70, 0.40), (0.75, 0.40), (0.75, 0.54), (0.70, 0.54), (0.70, 0.40))])
    return out + [P._acc("goggles strap", ring, "#111827")]


def build(name):
    S = CAST[name]
    P.CAST[name] = S
    P.build(name)
    p = os.path.join(P.BUILT, name, "avatar.json")
    d = json.load(open(p))
    if S.get("bands"):
        d["accessories"] += _band("Left Arm") + _band("Right Arm")
    d["accessories"] += (_dummy() if S.get("dummy") else []) + (_goggles() if S.get("goggles") else [])
    json.dump(d, open(p, "w"))
    p = os.path.join(P.SPECS, name + ".json")
    s = json.load(open(p))
    s["made_by"] = "tools/swim_cast.py"
    json.dump(s, open(p, "w"), indent=2)


if __name__ == "__main__":
    for n in sys.argv[1:] or CAST:
        build(n)
