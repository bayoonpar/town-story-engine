"""Make characters with PAINTED clothes, without Roblox installed (it reuses the body shape of a bundled character).

    python tools/painted_cast.py                 (re)build every character below
    python tools/painted_cast.py chip penny      just these

new_character.py needs the Roblox app for the body shapes and can only mix real catalogue clothes. This one paints
its own polo shirts, argyle vests, blazers, shorts and golf hats straight onto the same body, so it works anywhere.
Result: assets/avatars_classic/<name>/ + a note in avatars_classic/<name>.json. Use the name in a video's cast.
"""
import json
import math
import os
import shutil
import sys

import numpy as np
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BUILT = os.path.join(ROOT, "assets", "avatars_classic")
SPECS = os.path.join(ROOT, "avatars_classic")
KEY = {"Torso": "torso", "Left Arm": "arm", "Right Arm": "arm", "Left Leg": "leg", "Right Leg": "leg"}

CAST = {
    "chip": dict(role="the worst golfer in town (kid, narrator)", height=1.0, skin="#F5CDB0", hair="ben",
                 top=dict(kind="polo", color="#2f7df6", trim="#ffffff"), hat=dict(kind="cap", color="#ffffff", brim="#ef4444"),
                 bottom=dict(kind="shorts", color="#e3c48d", shoes="#ffffff", socks="#ffffff")),
    "penny": dict(role="Chip's best friend (kid golfer)", height=1.0, skin="#A0704B", hair="nora",
                  top=dict(kind="stripes", color="#ff6fae", trim="#ffffff"), hat=dict(kind="visor", color="#ffe14d", brim="#ffe14d"),
                  bottom=dict(kind="skirt", color="#ffffff", shoes="#ff6fae", socks="#ffffff")),
    "pops": dict(role="Chip's dad (golfer, argyle vest, flat cap)", height=1.2, skin="#F5CDB0", hair="fogg:mustache",
                 top=dict(kind="argyle", color="#1f8a4c", trim="#ffd23f", shirt="#ffffff"), hat=dict(kind="flat", color="#8a5a34", brim="#6f4526"),
                 bottom=dict(kind="slacks", color="#6b4a2f", shoes="#2b1a10", socks="#2b1a10")),
    "mulligan": dict(role="the Mayor (green blazer, yellow tie)", height=1.25, skin="#EAB892", hair="principal",
                     top=dict(kind="blazer", color="#0f7a45", trim="#0b5c34", shirt="#ffffff", tie="#ffd23f"), hat=None,
                     bottom=dict(kind="slacks", color="#d9c7a3", shoes="#3a2416", socks="#3a2416")),
}


def _townie(name, skin, hair, top, trim, hat, brim, bottom, kind="polo", leg="shorts", hk="cap"):
    CAST[name] = dict(role="golfer (townsfolk)", height=1.0, skin=skin, hair=hair, top=dict(kind=kind, color=top, trim=trim),
                      hat=dict(kind=hk, color=hat, brim=brim),
                      bottom=dict(kind=leg, color=bottom, shoes="#ffffff", socks="#ffffff"))


_townie("buddy", "#EAB892", "jax", "#ffd23f", "#ffffff", "#1f8a4c", "#1f8a4c", "#334155")
_townie("dot", "#F5CDB0", "lily", "#9b5cf6", "#ffffff", "#ffffff", "#9b5cf6", "#ffffff", "stripes", "skirt", "visor")
_townie("earl", "#6B4430", "kai", "#ff8c2b", "#ffffff", "#ffffff", "#ff8c2b", "#e3c48d")
_townie("gus", "#F5CDB0", "ben", "#ef4444", "#ffffff", "#1e3a8a", "#1e3a8a", "#e3c48d", "stripes")
_townie("kit", "#A0704B", "theo", "#22c1c3", "#ffffff", "#ffffff", "#22c1c3", "#334155")
_townie("wren", "#E0AC86", "zoe", "#a3e635", "#ffffff", "#ff6fae", "#ff6fae", "#ffffff", "polo", "skirt", "visor")
_townie("jo", "#6B4430", "mia", "#38bdf8", "#ffffff", "#ffe14d", "#ffe14d", "#ffffff", "stripes", "skirt", "visor")
_townie("max", "#F5CDB0", "jax", "#475569", "#ffd23f", "#ffd23f", "#475569", "#e3c48d")


# --- Mini Golf Town (the second series)
CAST["ollie"] = dict(role="the shortest kid in town (narrator of Mini Golf Town): propeller hat, hand-me-down shirt", height=0.72,
                     skin="#F5CDB0", hair="jax", fringe=0.34, hair_tint="#ff6a30", hat=dict(kind="propeller"),
                     top=dict(kind="polo", color="#ffd21f", trim="#2563eb", cut=-0.32),
                     bottom=dict(kind="shorts", color="#2563eb", shoes="#ef4444", socks="#ffffff", cut=-0.34))
CAST["ruby"] = dict(role="Ollie's big sister, the best putter in town", height=1.0, skin="#F5CDB0", hair="skye:Sam", fringe=0.36,
                    hair_tint="#ff6a30", hat=dict(kind="visor", color="#ffffff", brim="#1e2a5a", size=1.17),
                    top=dict(kind="stripes", color="#ff3355", trim="#ffffff"),
                    bottom=dict(kind="skirt", color="#1e2a5a", shoes="#ffffff", socks="#ff3355"))
CAST["king_putt"] = dict(role="King Putt, the ruler of Tiny Town (giant crown, white beard, red robe)", height=1.0, skin="#EAB892",
                         hair="santa:Whitebeard", hat=dict(kind="crown", color="#ffc81e", brim="#ffffff"), cape="#c4122f",
                         top=dict(kind="robe", color="#d81b3c", trim="#ffffff", belt="#ffc81e"),
                         bottom=dict(kind="robe", color="#d81b3c", trim="#ffffff", shoes="#ffc81e", socks="#ffc81e"))


def rgb(h):
    h = h.lstrip("#")
    return np.array([int(h[i:i + 2], 16) / 255.0 for i in (0, 2, 4)])


def paint_top(part, x, y, z, n, S):
    t, skin = S["top"], rgb(S["skin"])
    base, trim = rgb(t["color"]), rgb(t["trim"])
    out = np.tile(base, (len(x), 1))
    front, top = n[2] < -0.5, n[1] > 0.5
    k, white = t["kind"], np.array([0.96, 0.96, 0.96])
    if part == "arm":
        longs = k in ("argyle", "blazer", "robe")
        if k == "argyle":
            out[:] = rgb(t["shirt"])
        if k == "stripes":
            out[(np.floor((y + 1) / 0.25) % 2) == 0] = trim
        cut = -0.62 if longs else t.get("cut", 0.22)
        cuff = (y < cut + (0.3 if k == "robe" else 0.13)) & (y >= cut)
        out[cuff] = trim if k == "robe" else rgb(t["shirt"]) * 0.93 if longs else (trim if k != "stripes" else base)
        out[y < cut] = skin
        if n[1] < -0.5:
            out[:] = skin
        return out
    if k == "stripes":
        out[(np.floor((y + 1) / 0.25) % 2) == 0] = trim
    if k == "argyle":
        u, v = x / 0.5, y / 0.72
        d = (np.abs((u + v) % 2 - 1) < 0.5) & (np.abs((u - v) % 2 - 1) < 0.5)
        if abs(n[1]) < 0.5:
            out[d] = trim
            line = (np.abs(((u + v + 1) % 2) - 1) < 0.05) | (np.abs(((u - v + 1) % 2) - 1) < 0.05)
            out[line] = white
        out[(y < -0.86) & (abs(n[1]) < 0.5)] = base * 0.75
    if k == "robe":                                        # a king: white fur down the front, golden belt
        if front:
            out[np.abs(x) < 0.27] = trim
            out[(np.abs(np.abs(x) - 0.13) < 0.045) & (np.floor((y + 1 + 0.17 * (x > 0)) / 0.17) % 2 == 0)] = np.array([0.12, 0.12, 0.15])
        if abs(n[1]) < 0.5:
            out[np.abs(y + 0.62) < 0.13] = rgb(t["belt"])
            if front:
                out[(np.abs(x) < 0.24) & (np.abs(y + 0.62) < 0.2)] = rgb(t["belt"]) * 0.8
                out[(np.abs(x) < 0.13) & (np.abs(y + 0.62) < 0.1)] = rgb("#38bdf8")
    elif front:
        ax = np.abs(x)
        if k in ("blazer", "argyle"):                       # V neck: shirt (and tie) inside the V
            v = ax < (y - 0.02) * 0.48
            out[ax < (y - 0.02) * 0.48 + 0.07] = trim if k == "blazer" else base * 0.75
            out[v] = rgb(t["shirt"])
            if t.get("tie"):
                out[(ax < 0.10 + 0.04 * (0.9 - y)) & v & (y < 0.86)] = rgb(t["tie"])
            if k == "blazer":
                out[(ax < 0.02) & (y < 0.02)] = trim
                for yy in (-0.2, -0.55):
                    out[(x - 0.12) ** 2 + (y - yy) ** 2 < 0.055 ** 2] = rgb("#ffd23f")
                out[(np.abs(x - 0.6) < 0.14) & (np.abs(y - 0.42) < 0.17)] = rgb("#ffd23f")   # crest
                out[(np.abs(x - 0.6) < 0.09) & (np.abs(y - 0.42) < 0.12)] = rgb("#ffffff")
        else:                                              # polo: placket, buttons, collar wings
            out[(ax < 0.13) & (y > 0.2)] = trim
            for yy in (0.34, 0.56):
                out[x ** 2 + (y - yy) ** 2 < 0.04 ** 2] = np.array([0.35, 0.35, 0.4])
            out[(ax < 0.62) & (y > 0.70 + 0.35 * np.abs(ax - 0.32))] = trim
            out[(ax < 0.16) & (y > 0.70 + 1.1 * ax)] = skin
    elif abs(n[1]) < 0.5 and k in ("polo", "stripes"):
        out[y > 0.84] = trim
    if top:
        out[:] = trim if k != "blazer" else base
    if abs(n[1]) < 0.5:                                    # belt
        out[y < -0.9] = np.array([0.93, 0.93, 0.93]) if k in ("polo", "stripes") else out[y < -0.9]
    return out


def paint_leg(x, y, z, n, S):
    b, skin = S["bottom"], rgb(S["skin"])
    base, shoe, sock = rgb(b["color"]), rgb(b["shoes"]), rgb(b["socks"])
    out = np.tile(base, (len(x), 1))
    cut = b.get("cut", {"shorts": -0.02, "skirt": 0.25}.get(b["kind"]))
    if b["kind"] == "robe":
        out[y < -0.34] = rgb(b["trim"])                    # fur hem
        out[(np.abs(y + 0.52) < 0.05) & (np.floor((x + z + 4) / 0.17) % 2 == 0)] = np.array([0.12, 0.12, 0.15])
    if cut is not None:
        out[y < cut] = skin
        out[(y < cut + 0.07) & (y >= cut)] = base * 0.82
        out[y < -0.45] = sock
    if b["kind"] == "skirt" and abs(n[1]) < 0.5:
        out[(y >= cut) & ((np.floor((x + z + 4) / 0.2) % 2) == 0)] *= 0.9
    out[y < -0.70] = shoe
    out[y < -0.92] = np.array([0.97, 0.97, 0.97]) if b["kind"] in ("shorts", "skirt") else shoe * 0.6
    if n[1] < -0.5:
        out[:] = shoe * 0.5
    if n[1] > 0.5:
        out[:] = base
    return out


def paint(parts, S, W=2048, H=1024):
    img, filled = np.zeros((H, W, 3)), np.zeros((H, W), bool)
    for name, part in KEY.items():
        g = parts[name]
        V, N, P = np.array(g["verts"]), np.array(g["normals"]), np.array(g["uvs"]) * [W, H]
        for f in g["faces"]:
            (x0, y0), (x1, y1), (x2, y2) = P[f[0]], P[f[1]], P[f[2]]
            area = (x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0)
            if abs(area) < 1e-9:
                continue
            xa, xb = max(int(min(x0, x1, x2)) - 1, 0), min(int(max(x0, x1, x2)) + 2, W)
            ya, yb = max(int(min(y0, y1, y2)) - 1, 0), min(int(max(y0, y1, y2)) + 2, H)
            gx, gy = np.meshgrid(np.arange(xa, xb) + 0.5, np.arange(ya, yb) + 0.5)
            w1 = ((gx - x0) * (y2 - y0) - (x2 - x0) * (gy - y0)) / area
            w2 = ((x1 - x0) * (gy - y0) - (gx - x0) * (y1 - y0)) / area
            w0 = 1 - w1 - w2
            m = (w0 >= -0.02) & (w1 >= -0.02) & (w2 >= -0.02)
            if not m.any():
                continue
            p = w0[m][:, None] * V[f[0]] + w1[m][:, None] * V[f[1]] + w2[m][:, None] * V[f[2]]
            nr = np.cross(V[f[1]] - V[f[0]], V[f[2]] - V[f[0]])
            nr = nr / (np.linalg.norm(nr) + 1e-9)
            if np.dot(nr, N[f[0]] + N[f[1]] + N[f[2]]) < 0:
                nr = -nr
            c = paint_leg(p[:, 0], p[:, 1], p[:, 2], nr, S) if part == "leg" else \
                paint_top(part, p[:, 0], p[:, 1], p[:, 2], nr, S)
            shade = 1.0 - 0.10 * (1 - (p[:, 1] + 1) / 2) - (0.04 if abs(nr[0]) > 0.5 else 0)
            shade -= 0.025 * np.sin(p[:, 0] * 9 + p[:, 1] * 4) * np.sin(p[:, 1] * 7)           # soft cloth folds
            yy, xx = np.nonzero(m)
            img[yy + ya, xx + xa] = c * shade[:, None]
            filled[yy + ya, xx + xa] = True
    for _ in range(8):                                     # bleed the edges so no black seams show
        acc, cnt = np.zeros_like(img), np.zeros(filled.shape)
        for ax, d in ((0, 1), (0, -1), (1, 1), (1, -1)):
            sh = np.roll(filled, d, ax)
            acc += np.roll(img, d, ax) * sh[:, :, None]
            cnt += sh
        new = ~filled & (cnt > 0)
        img[new] = acc[new] / cnt[new][:, None]
        filled |= new
    return Image.fromarray((np.clip(img, 0, 1) * 255 + 0.5).astype(np.uint8), "RGB").convert("RGBA")


# ------------------------------------------------------------------ hats (head space: x right, y up, -z forward)

def _shell(rows):
    """Rings of points (each the same length) -> closed smooth surface."""
    n = len(rows[0])
    V = [p for r in rows for p in r]
    F = []
    for i in range(len(rows) - 1):
        for j in range(n):
            a, b, c, d = i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j
            F += [[a, b, c], [a, c, d]]
    V, F = np.array(V, float), F
    N = np.zeros_like(V)
    for f in F:
        nr = np.cross(V[f[1]] - V[f[0]], V[f[2]] - V[f[0]])
        for q in f:
            N[q] += nr
    N /= np.linalg.norm(N, axis=1)[:, None] + 1e-9
    return V, N, F


def _acc(name, mesh, color):
    V, N, F = mesh
    if np.sum(N * (V - V.mean(0))) < 0:
        N, F = -N, [[a, c, b] for a, b, c in F]
    return dict(id=0, name=name, part="Head", texture=None, tint=[float(v) for v in rgb(color)],
                verts=np.round(V, 4).tolist(), normals=np.round(N, 4).tolist(), uvs=[[0, 0]] * len(V), faces=F)


def _ring(rx, rz, y, cz=0.0, n=28, tilt=0.0):
    return [(rx * math.cos(a), y + tilt * math.sin(a) * rz, cz + rz * math.sin(a))
            for a in (2 * math.pi * j / n for j in range(n))]


def _brim(y, r0, w, reach, drop, thick=0.05):
    """Half-moon brim at the front (-z)."""
    n, rows = 28, []
    def ring(k, dy):
        out = []
        for j in range(n):
            u = j / (n - 1)
            a = math.pi * (1.02 + 0.96 * u)
            q = max(0.0, -math.sin(a)) ** 0.8
            r = r0 + k * reach * q
            out.append((w * math.cos(a) * (r0 + k * 0.05), y + dy - drop * k * q, r * math.sin(a)))
        return out
    rows = [ring(0, thick), ring(0.5, thick), ring(1, thick * 0.6), ring(1, -thick * 0.6), ring(0.5, -thick), ring(0, -thick),
            ring(0, thick)]
    return _shell(rows)


def hat(h):
    k = h["kind"]
    if k == "cap":
        rows = [_ring(0.735 * math.cos(q), 0.735 * math.cos(q), 0.30 + 0.62 * math.sin(q), 0.03)
                for q in np.linspace(0, math.pi / 2 * 0.99, 9)]
        band = [_ring(0.735, 0.735, 0.18, 0.03), _ring(0.735, 0.735, 0.30, 0.03)]
        return [_acc("cap", _shell(band + rows), h["color"]), _acc("cap brim", _brim(0.30, 0.70, 1.0, 0.40, 0.05), h["brim"]),
                _acc("cap button", _shell([_ring(0.09 * math.cos(q), 0.09 * math.cos(q), 0.91 + 0.06 * math.sin(q), 0.03, 12)
                                           for q in np.linspace(0, 1.55, 4)]), h["brim"])]
    if k == "visor":
        g, up = h.get("size", 1.0), 0.16 if "size" in h else 0.0       # size > 1: worn over big hair
        rows = [_ring(r * g, r * g, y + up, 0.0) for r, y in ((0.70, 0.20), (0.74, 0.20), (0.73, 0.44), (0.69, 0.44), (0.70, 0.20))]
        return [_acc("visor", _shell(rows), h["color"]), _acc("visor brim", _brim(0.28 + up, 0.70 * g, 1.0, 0.40, 0.05), h["brim"])]
    if k == "flat":
        rows = [_ring(0.66, 0.66, 0.30, 0.0), _ring(0.80, 0.86, 0.40, -0.04), _ring(0.80, 0.88, 0.55, -0.08, tilt=0.16),
                _ring(0.62, 0.68, 0.70, -0.04, tilt=0.16), _ring(0.3, 0.34, 0.76, 0.0, tilt=0.16), _ring(0.01, 0.01, 0.77, 0.0)]
        return [_acc("flat cap", _shell(rows), h["color"]), _acc("flat cap brim", _brim(0.36, 0.68, 1.0, 0.28, 0.05), h["brim"])]
    if k == "propeller":                                   # a beanie in six colours with a propeller on top
        out = []
        for i, c in enumerate(("#ef4444", "#ffd21f", "#2563eb") * 2):
            a0 = math.pi / 3 * i
            rows = [[(0.76 * math.cos(q) * math.cos(a0 + math.pi / 3 * j / 6), 0.40 + 0.50 * math.sin(q),
                      0.03 + 0.76 * math.cos(q) * math.sin(a0 + math.pi / 3 * j / 6)) for j in range(7)]
                    for q in np.linspace(0, 1.55, 9)]
            out.append(_acc("beanie", _shell(rows), c))
        rows = [_ring(0.70, 0.70, 0.32, 0.03), _ring(0.80, 0.80, 0.32, 0.03), _ring(0.80, 0.80, 0.46, 0.03), _ring(0.70, 0.70, 0.46, 0.03)]
        return out + [_acc("beanie band", _shell(rows), "#ffffff"),
                      _acc("propeller pin", _shell([_ring(0.05, 0.05, y, 0.03, 10) for y in (0.86, 1.22)] + [_ring(0.12, 0.12, 1.22, 0.03, 10),
                                                    _ring(0.12, 0.12, 1.32, 0.03, 10), _ring(0.01, 0.01, 1.36, 0.03, 10)]), "#ffffff"),
                      _acc("propeller", _blocks([((0.78, 0.06, 0.24), (0.42, 1.24, 0.03), 14)]), "#ef4444"),
                      _acc("propeller", _blocks([((0.78, 0.06, 0.24), (-0.42, 1.24, 0.03), -14)]), "#22c55e")]
    if k == "crown":                                       # far too big for him, on purpose
        n, spikes = 60, 6
        def ring(r, y, zig=0.0):
            return [(r * math.cos(a) * (1 + 0.10 * z), y + 0.1 + zig * z, r * math.sin(a) * (1 + 0.10 * z))
                    for a, z in ((2 * math.pi * j / n + math.pi / 2, abs(1 - 2 * ((j * spikes / n) % 1.0))) for j in range(n))]
        gold = _shell([ring(1.02, 0.50), ring(1.10, 0.50), ring(1.24, 1.05), ring(1.38, 1.35, 1.05), ring(1.28, 1.35, 1.05), ring(1.14, 1.05), ring(1.02, 0.50)])
        fur = _shell([_ring(1.0 + 0.17 * math.cos(q), 1.0 + 0.17 * math.cos(q), 0.6 + 0.17 * math.sin(q), 0.0, 40)
                      for q in np.linspace(-math.pi, math.pi, 11)])
        out = [_acc("crown", gold, h["color"]), _acc("crown fur", fur, h["brim"]),
               _acc("crown velvet", _shell([_ring(1.06 * math.cos(q), 1.06 * math.cos(q), 0.6 + 0.75 * math.sin(q), 0.0, 30)
                                            for q in np.linspace(0, 1.55, 7)]), "#a3122c")]
        for i in range(spikes):
            a = 2 * math.pi * i / spikes + math.pi / 2
            out.append(_acc("crown ball", _ball((1.46 * math.cos(a), 2.58, 1.46 * math.sin(a)), 0.17), "#fff3b0"))
            b = a + math.pi / spikes
            out.append(_acc("gem", _ball((1.22 * math.cos(b), 1.05, 1.22 * math.sin(b)), 0.19), ("#38bdf8", "#22c55e", "#e11d48")[i % 3]))
            out.append(_acc("gem", _ball((1.27 * math.cos(a), 1.25, 1.27 * math.sin(a)), 0.23), ("#e11d48", "#a855f7", "#38bdf8")[i % 3]))
        return out
    return []


def _ball(c, r, n=14):
    return _shell([[(c[0] + r * math.cos(q) * math.cos(a), c[1] + r * math.sin(q), c[2] + r * math.cos(q) * math.sin(a))
                    for a in (2 * math.pi * j / n for j in range(n))] for q in np.linspace(-1.56, 1.56, 8)])


def _blocks(boxes):
    """[(size, centre, tilt about z in degrees), ...] -> one mesh with hard edges."""
    V, N, F = [], [], []
    for size, c, tilt in boxes:
        s, co = math.sin(math.radians(tilt)), math.cos(math.radians(tilt))
        for ax in range(3):
            for sg in (-1, 1):
                u, w = (ax + 1) % 3, (ax + 2) % 3
                b = len(V)
                nr = np.zeros(3)
                nr[ax] = sg
                for (p, q) in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
                    v = np.zeros(3)
                    v[ax], v[u], v[w] = sg * size[ax] / 2, p * size[u] / 2, q * size[w] / 2
                    V.append([v[0] * co - v[1] * s + c[0], v[0] * s + v[1] * co + c[1], v[2] + c[2]])
                    N.append([nr[0] * co - nr[1] * s, nr[0] * s + nr[1] * co, nr[2]])
                F += [[b, b + 1, b + 2], [b, b + 2, b + 3]] if sg > 0 else [[b, b + 2, b + 1], [b, b + 3, b + 2]]
    return np.array(V), np.array(N), F


def cape(color):
    """A long cape on the torso (+z = the back), with a white fur collar."""
    rows, n = [], 14
    for k in np.linspace(0, 1, 8):
        w, y, z = 1.12 + 0.42 * k, 0.98 - 3.45 * k, 0.60 + 0.55 * k ** 1.4
        xs = [(-1 + 2 * j / (n - 1)) for j in range(n)]
        fold = lambda x: 0.07 * k * math.sin(x * 9)  # noqa: E731,B023
        rows.append([(x * w, y, z + fold(x) - 0.12 * x * x) for x in xs] + [(x * w, y, z + 0.07 + fold(x) - 0.12 * x * x) for x in xs[::-1]])
    collar = _shell([[((0.82 + 0.2 * math.cos(q)) * math.cos(a), 1.0 + 0.2 * math.sin(q), (0.58 + 0.2 * math.cos(q)) * math.sin(a))
                      for a in (2 * math.pi * j / 32 for j in range(32))] for q in np.linspace(-math.pi, math.pi, 11)])
    out = [_acc("cape", _shell(rows), color), _acc("fur collar", collar, "#ffffff")]
    for a in out:
        a["part"] = "Torso"
    return out


def build(name):
    S = CAST[name]
    out = os.path.join(BUILT, name)
    os.makedirs(out, exist_ok=True)
    src, _, only = (S.get("hair") or "ben").partition(":")
    d = json.load(open(os.path.join(BUILT, src, "avatar.json")))
    acc = [a for a in d["accessories"] if (only in a["name"] if only else True) and a["part"] == "Head"]
    for a in acc:
        if S.get("hair_tint"):
            a["tint"] = [float(v) for v in rgb(S["hair_tint"])]
        if a["texture"]:
            shutil.copy(os.path.join(BUILT, src, a["texture"]), os.path.join(out, a["texture"]))
    shutil.copy(os.path.join(BUILT, src, "face.png"), os.path.join(out, "face.png"))
    d["parts"]["Head"]["color"] = [float(v) for v in rgb(S["skin"])]
    hats = (hat(S["hat"]) if S.get("hat") else []) + (cape(S["cape"]) if S.get("cape") else [])
    if S.get("hat") and S["hat"]["kind"] in ("cap", "flat", "propeller"):      # keep the hair inside the hat
        for a in acc:
            if "mustache" in a["name"]:
                continue
            V = np.array(a["verts"])
            up = V[:, 1] > 0.25
            r = np.hypot(V[:, 0], V[:, 2])
            V[up, 1] = np.minimum(V[up, 1], 0.45)
            k = np.where(up & (r > 0.6), 0.6 / np.maximum(r, 1e-6), 1.0)
            V[:, 0] *= k
            V[:, 2] *= k
            a["verts"] = np.round(V, 4).tolist()
    for a in acc if S.get("fringe") else []:                      # lift the fringe so the eyes show
        V = np.array(a["verts"])
        f = (V[:, 2] < -0.35) & (np.abs(V[:, 0]) < 0.52) & (V[:, 1] < S["fringe"])
        V[f, 1] = S["fringe"] + 0.15 * (V[f, 1] - S["fringe"])
        a["verts"] = np.round(V, 4).tolist()
    d.update(name=name, height=S["height"], accessories=acc + hats)
    paint(d["parts"], S).save(os.path.join(out, "body.png"))
    json.dump(d, open(os.path.join(out, "avatar.json"), "w"))
    json.dump(dict(name=name, role=S["role"], height=S["height"], painted=True, made_by="tools/painted_cast.py",
                   body_colors={p: S["skin"] for p in ("head", "torso", "left_arm", "right_arm", "left_leg", "right_leg")},
                   accessories=[a["id"] for a in acc if a["id"]]),
              open(os.path.join(SPECS, name + ".json"), "w"), indent=2)
    print("built", name)


if __name__ == "__main__":
    for n in sys.argv[1:] or CAST:
        build(n)
