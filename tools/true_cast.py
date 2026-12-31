"""The people of the "And this really happened" stories. Made-up people on purpose: they must not look like the real ones.

    python tools/true_cast.py                (re)build all of them

  champ    the fastest runner in town: red shirt, number 1, golden headband (tells the story of the hungry bed)
  farmer   the potato farmer: straw hat, big white moustache, checked shirt, blue dungarees
"""
import json
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import football_cast as F  # noqa: E402
import painted_cast as P  # noqa: E402

RED, GOLD, WHITE = "#ff2d3d", "#ffc21a", "#ffffff"
F.CAST.clear()
F._player("champ", "the fastest runner in town: red shirt, number 1, golden headband (narrator of The Hungry Bed)", "#A0704B", "jax", 1, RED, GOLD, RED, hair_tint="#3a2a20")
F.CAST["champ"]["bottom"].update(shoes=GOLD, socks=WHITE)
F.CAST["champ"]["hat"] = dict(kind="headband", color=GOLD)
F.CAST["farmer"] = dict(role="the potato farmer: straw hat, big white moustache, blue dungarees", height=1.0, skin="#EAB892", hair="fogg:mustache", hair_tint="#f4f1ea",
                        hat=dict(kind="straw"), top=dict(kind="dungarees", color="#d9483b", trim="#ffe9c9", bib="#3f6fb0"),
                        bottom=dict(kind="slacks", color="#3f6fb0", shoes="#6b3f1f", socks="#3f6fb0"))
_top, _hat = P.paint_top, P.hat


def paint_top(part, x, y, z, n, S):
    t = S["top"]
    if t["kind"] != "dungarees":
        return _top(part, x, y, z, n, S)
    base, trim, bib = P.rgb(t["color"]), P.rgb(t["trim"]), P.rgb(t["bib"])
    out = np.tile(base, (len(x), 1))
    u = x if abs(n[0]) < 0.5 else z                                    # a checked shirt
    a, b = (np.floor((u + 4) / 0.22) % 2) == 0, (np.floor((y + 4) / 0.22) % 2) == 0
    out[a] = out[a] * 0.55 + trim * 0.45
    out[b] = out[b] * 0.6 + trim * 0.4
    if part == "arm":
        cut = -0.2
        out[(y < cut + 0.16) & (y >= cut)] = base * 0.8
        out[y < cut] = P.rgb(S["skin"])
        if n[1] < -0.5:
            out[:] = P.rgb(S["skin"])
        return out
    if abs(n[1]) < 0.5:
        out[y < -0.45] = bib
        if abs(n[2]) > 0.5:
            out[(np.abs(x) < 0.62) & (y < 0.32)] = bib
            out[(np.abs(np.abs(x) - 0.5) < 0.12) & (y >= 0.2)] = bib
            if n[2] < 0:
                out[(np.abs(x) < 0.34) & (np.abs(y + 0.1) < 0.24)] = bib * 0.82
                for s in (-1, 1):
                    out[(x - s * 0.5) ** 2 + (y - 0.2) ** 2 < 0.09 ** 2] = P.rgb(GOLD)
    return out


def hat(h):
    if h["kind"] == "headband":
        return [P._acc("headband", P._shell([P._ring(r, r, y, 0.0) for r, y in ((0.70, 0.16), (0.80, 0.16), (0.80, 0.40), (0.70, 0.40), (0.70, 0.16))]), h["color"])]
    if h["kind"] == "straw":
        y0 = 0.36
        dome = [P._ring(0.76, 0.76, y0)] + [P._ring(0.78 * math.cos(q) ** 0.6, 0.78 * math.cos(q) ** 0.6, y0 + 0.12 + 0.52 * math.sin(q)) for q in np.linspace(0, 1.54, 10)]
        brim = [P._ring(r, r, y0 + dy) for r, dy in ((0.72, -0.03), (1.1, -0.05), (1.42, 0.0), (1.45, 0.05), (1.4, 0.08), (1.1, 0.04), (0.72, 0.05), (0.72, -0.03))]
        band = [P._ring(r, r, y) for r, y in ((0.74, y0 + 0.04), (0.80, y0 + 0.04), (0.80, y0 + 0.2), (0.74, y0 + 0.2), (0.74, y0 + 0.04))]
        return [P._acc("straw hat", P._shell(dome), "#f2cc5c"), P._acc("straw brim", P._shell(brim), "#e8bd48"), P._acc("hat band", P._shell(band), RED)]
    return _hat(h)


def moustache():
    def lobe(c, r, tilt):
        V, N, Fc = P._ball((0, 0, 0), 1.0, 18)
        q = math.radians(tilt)
        V = V * np.array(r)
        V = np.stack([V[:, 0] * math.cos(q) - V[:, 1] * math.sin(q), V[:, 0] * math.sin(q) + V[:, 1] * math.cos(q), V[:, 2]], 1) + np.array(c)
        return P._acc("moustache", (V, N, Fc), "#fbfaf5")
    return [lobe((s * 0.2, -0.10, -0.60), (0.27, 0.115, 0.13), -s * 16) for s in (-1, 1)] + [lobe((s * 0.24, 0.27, -0.58), (0.15, 0.05, 0.07), s * 8) for s in (-1, 1)]


P.paint_top, P.hat = paint_top, hat

if __name__ == "__main__":
    for name in F.CAST:
        F.build(name)
        p = os.path.join(P.SPECS, name + ".json")
        if name == "farmer":                                        # a big snow white moustache, eyebrows to match
            q = os.path.join(P.BUILT, name, "avatar.json")
            a = json.load(open(q))
            a["accessories"] = [x for x in a["accessories"] if "mustache" not in x["name"].lower()] + moustache()
            json.dump(a, open(q, "w"))
        d = json.load(open(p))
        d["made_by"] = "tools/true_cast.py"
        json.dump(d, open(p, "w"), indent=2)
