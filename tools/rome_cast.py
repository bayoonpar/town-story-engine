"""The people of the true story of Abebe Bikila (examples/true3). Made-up blocky people on purpose: nobody's real face, number or badge is copied.

    python tools/rome_cast.py

  abebe         the barefoot runner: green top, red shorts      abebe_red  the same in new red shoes      abebe_64  four years later, white shoes and socks
  abebe_guard   in his guard's uniform     abebe_ill  in hospital     palace_guard  another guard
  rome_rival    the runner beside him      rome_run1, rome_run2  two more runners      torch_soldier  holds a torch beside the road
  fall_runner   the blond runner who falls (next story)
"""
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import painted_cast as P  # noqa: E402
import true_cast2 as T  # noqa: E402

DARK, MID, LIGHT, PALE = T.DARK, "#A0704B", "#EAB892", "#F5CDB0"
GREEN, GOLD, WHITE, RED, INK, KHAKI, OLIVE = "#12a150", "#ffc21a", "#ffffff", "#e23a3a", "#1d2027", "#c8a765", "#6d7a45"


def runner(role, skin, hair, top, trim, shorts, shoes, socks, **kw):
    return dict(role=role, height=1.0, skin=skin, hair=hair, hat=None, top=dict(kind="vest", color=top, trim=trim),
                bottom=dict(kind="shorts", color=shorts, trim=trim, cut=0.3, shoes=shoes, socks=socks), **kw)


def uniform(role, skin, hair, color, trim, hat, **kw):
    return dict(role=role, height=1.0, skin=skin, hair=hair, hat=hat, top=dict(kind="uniform", color=color, trim=trim, sash=kw.pop("sash", None)),
                bottom=dict(kind="slacks", color=kw.pop("legs", color), shoes=INK, socks=INK), **kw)


CAST = {
    "abebe": runner("the barefoot marathon runner of the true story of Abebe Bikila (made-up looks)", DARK, "kai", GREEN, GOLD, RED, DARK, DARK),
    "abebe_red": runner("the same runner in new red shoes that don't fit", DARK, "kai", GREEN, GOLD, RED, "#ff2d3d", DARK),
    "abebe_64": runner("the same runner four years later: white shoes and socks", DARK, "kai", GREEN, GOLD, RED, WHITE, WHITE),
    "abebe_ill": dict(role="the same runner in hospital", height=1.0, skin=DARK, hair="kai", hat=None, top=dict(kind="polo", color="#bfe3ff", trim=WHITE), bottom=dict(kind="shorts", color="#bfe3ff", shoes=DARK, socks=DARK)),
    "abebe_guard": uniform("the same man as a guard of the emperor", DARK, "kai", "#1f7a4a", GOLD, dict(kind="cap", color="#1f7a4a", brim=INK), sash=RED),
    "palace_guard": uniform("a guard of the emperor", MID, "kai", "#1f7a4a", GOLD, dict(kind="cap", color="#1f7a4a", brim=INK), sash=RED),
    "rome_rival": runner("the last runner beside him", "#C68E62", "milo", RED, WHITE, WHITE, WHITE, WHITE),
    "rome_run1": runner("a marathon runner", LIGHT, "jax", "#1d6bff", WHITE, WHITE, INK, WHITE),
    "rome_run2": runner("a marathon runner", PALE, "remy", "#ffffff", "#1d6bff", "#1e2a5a", "#8a4b22", WHITE),
    "torch_soldier": uniform("a soldier with a torch", LIGHT, "ben", OLIVE, "#4c5733", dict(kind="helmet", color="#4c5733"), legs="#56613a"),
    "fall_runner": runner("a runner who falls over and gets up again (next true story)", PALE, "ben", WHITE, "#1d6bff", "#1d6bff", INK, WHITE, hair_tint="#ffe08a"),
}
_top, _leg, _hat = P.paint_top, P.paint_leg, P.hat


def paint_top(part, x, y, z, n, S_):
    t = S_["top"]
    k = t["kind"]
    if k not in ("vest", "uniform"):
        return _top(part, x, y, z, n, S_)
    skin, base, trim = P.rgb(S_["skin"]), P.rgb(t["color"]), P.rgb(t["trim"])
    out = np.tile(base, (len(x), 1))
    front, ax = n[2] < -0.5, np.abs(x)
    if k == "vest":                                                         # a running vest: bare arms and shoulders
        if part == "arm":
            return np.tile(skin, (len(x), 1))
        if abs(n[1]) < 0.5:
            if abs(n[2]) > 0.5:
                neck = (ax < 0.42) & (y > 0.62 + (0.55 * ax ** 2 if front else 0.2))
                side = ax > 0.80 + 0.3 * np.clip(0.3 - y, 0, 1)
                edge = ((ax < 0.5) & (y > 0.54 + (0.5 * ax ** 2 if front else 0.2))) | ((ax > 0.74) & (y > 0.3))
                out[edge] = trim
                out[neck | (side & (y > 0.3))] = skin
                out[np.abs(y + 0.05) < 0.14] = trim
            else:
                out[y > 0.3] = skin
                out[np.abs(y + 0.05) < 0.14] = trim
        elif n[1] > 0.5:
            out[:] = skin
            out[(ax > 0.44) & (ax < 0.76)] = base
        return out
    if part == "arm":                                                       # uniform: long sleeves, cuffs, shoulder boards
        out[y < -0.42] = trim
        out[y < -0.58] = skin
        if n[1] > 0.5:
            out[:] = trim
        return out
    if front:
        out[ax < 0.035] = base * 0.7
        for yy in (0.5, 0.15, -0.2):
            out[x ** 2 + (y - yy) ** 2 < 0.065 ** 2] = trim if t["sash"] else P.rgb(GOLD)
        for s_ in (-1, 1):
            out[(np.abs(x - 0.52 * s_) < 0.24) & (np.abs(y - 0.3) < 0.2)] = base * 0.84
        if t["sash"]:
            out[np.abs(x * 0.9 + y - 0.05) < 0.17] = P.rgb(t["sash"])
        out[y > 0.84] = trim
    if abs(n[1]) < 0.5:
        out[np.abs(y + 0.62) < 0.13] = P.rgb(INK if t["sash"] else "#6b4524")
        if front:
            out[(ax < 0.17) & (np.abs(y + 0.62) < 0.13)] = P.rgb(GOLD)
    return out


def paint_leg(x, y, z, n, S_):
    out = _leg(x, y, z, n, S_)
    b = S_["bottom"]
    if b["shoes"] == S_["skin"]:                                             # bare feet, no soles
        out[y < -0.45] = P.rgb(S_["skin"])
        if n[1] < -0.5:
            out[:] = P.rgb("#b98562")
    elif b["socks"] == S_["skin"]:
        out[(y < -0.45) & (y >= -0.7)] = P.rgb(S_["skin"])
    return out


def hat(h):
    if h["kind"] != "helmet":
        return _hat(h)
    rows = [P._ring(0.72, 0.72, 0.18, 0.02), P._ring(0.92, 0.95, 0.2, 0.02), P._ring(0.93, 0.96, 0.27, 0.02)] + [P._ring(0.82 * np.cos(q) ** 0.8, 0.85 * np.cos(q) ** 0.8, 0.3 + 0.58 * np.sin(q), 0.02) for q in np.linspace(0, 1.54, 10)]
    return [P._acc("helmet", P._shell(rows), h["color"])]


if __name__ == "__main__":
    P.paint_top, P.paint_leg, P.hat = paint_top, paint_leg, hat
    import football_cast as F
    F.CAST.clear()
    F.CAST.update(CAST)
    for name in sys.argv[1:] or CAST:
        F.build(name)
        p = os.path.join(P.BUILT, name, "avatar.json")
        d = json.load(open(p))
        if CAST[name]["bottom"]["shoes"] == CAST[name]["skin"]:
            d["accessories"] += T.toes("#a56e4b")
        if name == "torch_soldier":                                         # no long hair under the helmet
            d["accessories"] = [a for a in d["accessories"] if a["name"] == "helmet"]
        json.dump(d, open(p, "w"))
        keep = {a["texture"] for a in d["accessories"] if a.get("texture")}
        for f in os.listdir(os.path.dirname(p)):
            if f.startswith("acc_") and f not in keep:
                os.remove(os.path.join(os.path.dirname(p), f))
        p = os.path.join(P.SPECS, name + ".json")
        d = dict(json.load(open(p)), made_by="tools/rome_cast.py")
        json.dump(d, open(p, "w"), indent=2)
