"""The people of the true story of Eric Moussambani (examples/true2). Made-up blocky people on purpose: nobody's real face or real kit is copied.

    python tools/true_cast2.py

  eric           the swimmer, green racing trunks and goggles     eric_shorts  the same in his flowery beach shorts     eric_coach  years later, with a whistle
  lane_red, lane_blue   the two other swimmers of the race       pool_coach   the coach who helped him                  team_1 ... team_3  the young swimmers he trains
  bare_runner    a marathon runner with no shoes on
"""
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import painted_cast as P  # noqa: E402
import swim_cast as SC  # noqa: E402
import football_cast as F  # noqa: E402

DARK, MID, LIGHT, PALE = "#8D5A3B", "#A0704B", "#EAB892", "#F5CDB0"
GREEN, GOLD, WHITE, RED, BLUE, ORANGE, INK = "#12a150", "#ffc21a", "#ffffff", "#ff2d3d", "#1d6bff", "#ff7a1a", "#1d2027"
GOGGLES = ("eric", "lane_red", "lane_blue", "team_1", "team_2", "team_3")


def bare(role, skin, hair, shorts, trim, kind="trunks", cut=0.18, height=1.0, **kw):
    return dict(role=role, height=height, skin=skin, hair=hair, hat=kw.pop("hat", None), top=dict(kind="bare", color=skin, trim=shorts),
                bottom=dict(kind=kind, color=shorts, trim=trim, cut=cut, shoes=skin, socks=skin), **kw)


CAST = {
    "eric": bare("the swimmer of the true story of Eric Moussambani (made-up looks): green trunks, goggles", DARK, "kai", GREEN, GOLD),
    "eric_shorts": bare("the same swimmer in his flowery beach shorts", DARK, "kai", ORANGE, "#ffe14d", "beach", -0.36),
    "eric_coach": dict(role="the same swimmer years later: a coach with a whistle", height=1.05, skin=DARK, hair="kai", hat=None, whistle=True,
                       top=dict(kind="polo", color=GREEN, trim=WHITE), bottom=dict(kind="slacks", color="#334155", shoes=WHITE, socks=WHITE)),
    "lane_red": bare("a swimmer in the race (true stories)", LIGHT, "jax", RED, WHITE, hat=dict(kind="swimcap", color=RED)),
    "lane_blue": bare("a swimmer in the race (true stories)", MID, "milo", BLUE, WHITE, hat=dict(kind="swimcap", color=BLUE)),
    "pool_coach": dict(role="the friendly coach at the big pool (true stories)", height=1.15, skin=PALE, hair="gary", hat=dict(kind="cap", color=WHITE, brim=BLUE), whistle=True,
                       top=dict(kind="polo", color=BLUE, trim=WHITE), bottom=dict(kind="shorts", color="#e3c48d", shoes=WHITE, socks=WHITE)),
    "team_1": SC.swimmer("a young swimmer of his team", DARK, "nora", GREEN, GOLD, GREEN, "suit", 0.82),
    "team_2": SC.swimmer("a young swimmer of his team", MID, "milo", GREEN, GOLD, GREEN, "suit", 0.78),
    "team_3": SC.swimmer("a young swimmer of his team", DARK, "mia", GREEN, GOLD, GREEN, "suit", 0.82),
}
F.CAST.clear()
F._player("bare_runner", "a marathon runner with no shoes on (true stories)", DARK, "milo", 8, BLUE, GOLD, GOLD)
F.CAST["bare_runner"]["bottom"].update(shoes=DARK, socks=DARK)
F.CAST.update(CAST)
_top, _leg, _hat = P.paint_top, P.paint_leg, P.hat


def paint_top(part, x, y, z, n, S_):
    if S_["top"]["kind"] != "bare":
        return _top(part, x, y, z, n, S_)
    skin = P.rgb(S_["skin"])
    out = np.tile(skin, (len(x), 1))
    if part != "arm" and n[2] < -0.5:                                      # a hint of a chest
        out[(np.abs(y - 0.1 - 0.12 * np.abs(np.abs(x) - 0.45)) < 0.03) & (np.abs(x) < 0.8)] = skin * 0.8
        out[(np.abs(x) < 0.02) & (np.abs(y + 0.3) < 0.35)] = skin * 0.86
    if part != "arm" and abs(n[1]) < 0.5:
        out[y < -0.8] = P.rgb(S_["top"]["trim"])
    return out


def paint_leg(x, y, z, n, S_):
    out = _leg(x, y, z, n, S_)
    b = S_["bottom"]
    cut = b.get("cut")
    if b["kind"] == "kit" and b["shoes"] == S_["skin"]:                     # bare feet, no soles
        out[y < -0.6] = P.rgb(S_["skin"])
    if b["kind"] == "trunks" and abs(n[0]) > 0.5:
        out[(y >= cut) & (np.abs(z) < 0.16)] = P.rgb(b["trim"])
    if b["kind"] == "beach" and abs(n[1]) < 0.5:                           # flowers
        u = x if abs(n[0]) < 0.5 else z
        for i, (a, c) in enumerate(((-0.25, 0.72), (0.28, 0.42), (-0.22, 0.08), (0.3, -0.18))):
            for q in range(5):
                k = 2 * np.pi * q / 5
                out[(u - a - 0.13 * np.cos(k)) ** 2 + (y - c - 0.13 * np.sin(k)) ** 2 < 0.095 ** 2] = P.rgb((b["trim"], WHITE)[i % 2])
            out[(u - a) ** 2 + (y - c) ** 2 < 0.075 ** 2] = P.rgb(RED)
        out[y < cut] = P.rgb(S_["skin"])
    return out


def hat(h):
    if h["kind"] != "swimcap":
        return _hat(h)
    rows = [P._ring(0.73, 0.73, 0.12, 0.02)] + [P._ring(0.75 * np.cos(q) ** 0.7, 0.75 * np.cos(q) ** 0.7, 0.2 + 0.5 * np.sin(q), 0.02) for q in np.linspace(0, 1.54, 10)]
    band = [P._ring(r, r, y, 0.02) for r, y in ((0.74, 0.3), (0.775, 0.3), (0.765, 0.38), (0.73, 0.38), (0.74, 0.3))]
    return [P._acc("swim cap", P._shell(rows), h["color"]), P._acc("swim cap line", P._shell(band), WHITE)]


def toes(skin):
    out = []
    for w, sg in (("Left Leg", 1), ("Right Leg", -1)):
        V = P._blocks([((0.17 if i else 0.24, 0.2, 0.3), (sg * (0.36 - 0.2 * i), -0.88, -0.6 + 0.02 * i), 0) for i in range(5)])
        out.append(dict(P._acc("toes", V, skin), part=w))
    return out


P.paint_top, P.paint_leg, P.hat = paint_top, paint_leg, hat

if __name__ == "__main__":
    for name in sys.argv[1:] or F.CAST:
        F.build(name)
        p = os.path.join(P.BUILT, name, "avatar.json")
        d = json.load(open(p))
        if F.CAST[name].get("hat") and F.CAST[name]["hat"]["kind"] == "swimcap":      # the hair is inside the cap
            d["accessories"] = [a for a in d["accessories"] if a["name"].startswith("swim cap")]
        if name in GOGGLES:
            d["accessories"] += SC._goggles()
        if name == "bare_runner":
            d["accessories"] += toes("#a56e4b")
        json.dump(d, open(p, "w"))
        keep = {a["texture"] for a in d["accessories"] if a.get("texture")}
        for f in os.listdir(os.path.dirname(p)):
            if f.startswith("acc_") and f not in keep:
                os.remove(os.path.join(os.path.dirname(p), f))
        p = os.path.join(P.SPECS, name + ".json")
        d = dict(json.load(open(p)), made_by="tools/true_cast2.py")
        json.dump(d, open(p, "w"), indent=2)
