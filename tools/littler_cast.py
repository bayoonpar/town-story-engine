"""People of the true story "One Dart" (examples/littler). Blocky made-up faces: nobody's real face, no sponsor, no nickname on the shirt.

    python tools/littler_cast.py                (re)build all of them

  luke_baby, luke_six, luke      the boy at one and a half, at six, and at sixteen/seventeen (purple shirt, yellow sleeves, short brown hair, light beard)
  dart_rival                     the other man in the final (red shirt)
  dart_vet                       a five time champion (blue shirt, silver moustache)
  dart_pro                       another grown-up player (green shirt)
  racket_girl                    the tennis player of the last line (white visor)
"""
import json
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import painted_cast as P  # noqa: E402

PURPLE, YEL, NIGHT, INK, WHITE = "#7a2bf0", "#ffe11f", "#3a1480", "#17181f", "#ffffff"
HAIR = dict(hair="jax", hair_tint="#7d5334", fringe=0.36)


def darts(color, trim, dark, cut=-0.12, **kw):
    return dict(kind="darts", color=color, trim=trim, dark=dark, cut=cut, **kw)


def slacks(color=INK, shoes=INK):
    return dict(kind="slacks", color=color, shoes=shoes, socks=color)


CAST = {
    "luke": dict(role="Luke, the darts player (true stories): purple shirt with yellow sleeves, light beard", height=1.0, skin="#F2C9AC", top=darts(PURPLE, YEL, NIGHT), hat=None,
                 bottom=slacks(), beard="#8a6040", **HAIR),
    "luke_six": dict(role="Luke when he was six (true stories)", height=1.0, skin="#F2C9AC", top=darts(PURPLE, YEL, PURPLE, 0.1), hat=None,
                     bottom=slacks("#3f6fb0", WHITE), **HAIR),
    "luke_baby": dict(role="Luke when he was one and a half (true stories)", height=1.0, skin="#F2C9AC", top=darts(PURPLE, YEL, PURPLE, 0.1), hat=None,
                      bottom=dict(kind="shorts", color="#8fb7e8", shoes=WHITE, socks=WHITE), hair="jax", hair_tint="#a8794e", fringe=0.36),
    "dart_rival": dict(role="the other man in the darts final (red shirt)", height=1.12, skin="#EAB892", hair="dad", hair_tint=None, fringe=0.34, top=darts("#d61f3a", WHITE, "#8c0f24"), hat=None, bottom=slacks()),
    "dart_vet": dict(role="a five time darts champion (blue shirt, silver moustache)", height=1.12, skin="#F2C6A8", hair="principal", hair_tint="#dfe5ee", top=darts("#1f6fe0", WHITE, "#123f8c"), hat=None, bottom=slacks()),
    "dart_pro": dict(role="a grown-up darts player (green shirt)", height=1.12, skin="#8D5A3B", hair="kai", hair_tint=None, top=darts("#12955a", WHITE, "#0a5a36"), hat=None, bottom=slacks()),
    "racket_girl": dict(role="a tennis player with a suitcase (true stories)", height=1.0, skin="#EAB892", hair="skye:Sam", hair_tint="#4a2f20", fringe=0.36, hat=dict(kind="visor", color=WHITE, brim=WHITE, size=1.17),
                        top=dict(kind="polo", color="#e11d48", trim=WHITE), bottom=dict(kind="skirt", color="#1e2a5a", shoes=WHITE, socks=WHITE)),
}
_top = P.paint_top


def paint_top(part, x, y, z, n, S):
    """One more kind of top: "darts", a player's shirt with a shattered pattern, bright sleeves and side panels."""
    t = S["top"]
    if t["kind"] != "darts":
        return _top(part, x, y, z, n, S)
    base, trim, dark, skin = P.rgb(t["color"]), P.rgb(t["trim"]), P.rgb(t["dark"]), P.rgb(S["skin"])
    w = x if abs(n[0]) < 0.5 else z
    a, b, c = np.floor((w * 1.5 + y * 0.8) / 0.55), np.floor((y * 1.3 - w * 0.9) / 0.62), np.floor((w - y * 1.7) / 0.9)
    h = np.mod(a * 7 + b * 13 + c * 5, 5)[:, None]                      # splinters
    out = np.where(h < 1, dark, np.where(h < 2, base * 0.8, np.where(h < 3, base * 0.7 + 0.3 * dark, base)))
    out = np.array(out, float)
    if part == "arm":
        cut = t["cut"]
        out = np.tile(trim, (len(x), 1))
        out[np.abs((w * 1.2 + y * 1.6 + 6) % 1.1 - 0.55) < 0.09] = base
        out[(y < cut + 0.13) & (y >= cut)] = base
        out[y < cut] = skin
        if n[1] < -0.5:
            out[:] = skin
        return out
    if n[1] > 0.5:
        out[:] = base
        return out
    if abs(n[1]) < 0.5:
        if abs(n[0]) > 0.5:
            out[:] = trim
        else:
            ax = np.abs(x)
            out[ax > 0.80 + 0.09 * np.sin(y * 9)] = trim                  # bright side panels
            out[np.abs((x * 0.9 + y + 4) % 1.7 - 0.85) < 0.035] = trim    # thin bright slashes
        if n[2] < -0.5:
            ax = np.abs(x)
            out[(ax < 0.56) & (y > 0.66 + 0.4 * np.abs(ax - 0.28))] = trim   # collar
            out[ax < (y - 0.70) * 0.85] = skin
            out[(ax < 0.035) & (y < 0.72) & (y > 0.2)] = trim
            for yy in (0.32, 0.54):
                out[x ** 2 + (y - yy) ** 2 < 0.05 ** 2] = P.rgb(WHITE)
        elif n[2] > 0.5:
            out[y > 0.84] = trim
        out[y < -0.93] = base * 0.7
    return out


P.paint_top = paint_top


def beard(color):
    """A light beard along the jaw: a thin shell, open around the mouth."""
    n, R = 41, 0.614
    ang = [math.pi * (0.93 + 1.14 * j / (n - 1)) for j in range(n)]
    top, bot = [], []
    for a in ang:
        s = max(0.0, -math.sin(a))                                        # 1 at the chin, 0 at the ears
        top.append(-0.10 - 0.30 * min(1, s * 1.35) ** 1.2)
        bot.append(-0.30 - 0.30 * min(1, s * 1.6))
    row = lambda f, r: [(r * math.cos(a), top[j] + (bot[j] - top[j]) * f, r * math.sin(a)) for j, a in enumerate(ang)]  # noqa: E731
    rows = [row(0, R - 0.03), row(0, R), row(0.33, R + 0.006), row(0.66, R + 0.006), row(1, R - 0.01), row(1.06, R - 0.12)]
    m = []
    for r in rows:                                                        # there and back, so the rings close
        m.append(r + [(x * 0.97, y, z * 0.97) for x, y, z in r[::-1]])
    return P._acc("light beard", P._shell(m), color)


def build(name):
    S = CAST[name]
    P.CAST[name] = S
    P.build(name)
    p = os.path.join(P.BUILT, name, "avatar.json")
    d = json.load(open(p))
    if S.get("beard"):
        d["accessories"].append(beard(S["beard"]))
    json.dump(d, open(p, "w"))
    q = os.path.join(P.SPECS, name + ".json")
    s = dict(json.load(open(q)), made_by="tools/littler_cast.py")
    json.dump(s, open(q, "w"), indent=2)


if __name__ == "__main__":
    for nm in sys.argv[1:] or CAST:
        build(nm)
