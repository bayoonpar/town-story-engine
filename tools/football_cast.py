"""The people of the football series "Sent Off" (painted kits; same method as tools/painted_cast.py).

    python tools/football_cast.py                (re)build all of them
    python tools/football_cast.py benny nan      just these

benny (shirt 99, far too big), benny_scarf (the same with Nan's scarf), nan, nan_ref (dressed in black), referee (black bowler hat),
referee_bare (his hat is off: use with the prop ref_hat), helper1 / helper2 (the Referee's helpers), pe_teacher (tracksuit, whistle),
old_player (still playing, long grey beard), and players danny, tansy (purple) and sid, gwen (orange).
"""
import json
import math
import os
import shutil
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import painted_cast as P  # noqa: E402

rgb, _acc, _shell, _ring, _ball, _blocks = P.rgb, P._acc, P._shell, P._ring, P._ball, P._blocks
PURPLE, YELLOW, ORANGE, NAVY, INK, WHITE, GOLD = "#7c3aed", "#ffd21f", "#ff7a1a", "#16305c", "#1d2027", "#ffffff", "#ffc21a"
CAST = {}


def _player(name, role, skin, hair, number, team=PURPLE, trim=YELLOW, shorts=WHITE, height=1.0, **kw):
    CAST[name] = dict(role=role, height=height, skin=skin, hair=hair, hat=None,
                      top=dict(kind="kit", color=team, trim=trim, number=str(number), cut=kw.pop("cut", 0.1)),
                      bottom=dict(kind="kit", color=shorts, shoes=INK, socks=team, trim=trim, long=kw.pop("long", None)), **kw)


_player("benny", "Benny, the substitute (narrator of Sent Off): shirt 99, far too big", "#F0BE96", "remy", 99, height=0.86, cut=-0.45,
        long=-0.05, hair_tint="#d9925a", fringe=0.36)
CAST["benny_scarf"] = dict(CAST["benny"], role="Benny wearing his nan's giant scarf", scarf="side")
_player("danny", "football player, purple team, number 9", "#6B4430", "kai", 9)
_player("tansy", "football player, purple team, number 7", "#F5CDB0", "zoe", 7)
_player("sid", "football player, orange team, number 4", "#F5CDB0", "jax", 4, ORANGE, WHITE, NAVY)
_player("gwen", "football player, orange team, number 10", "#A0704B", "nora", 10, ORANGE, WHITE, NAVY)
_player("old_player", "a player who has been on the pitch far too long (grey beard to the belly)", "#EAB892", "gary", 8, height=1.1)
for _n, _s, _h, _t in (("referee", "#F5CDB0", "principal:Stache", "#e8edf5"), ("referee_bare", "#F5CDB0", "principal:Stache", "#e8edf5"),
                       ("nan_ref", "#F2C6A8", "grandma", None), ("helper1", "#A0704B", "kai", None), ("helper2", "#EAB892", "skye:Sam", None)):
    CAST[_n] = dict(height=1.3 if "referee" in _n else 1.1, skin=_s, hair=_h, hair_tint=_t, whistle=True,
                    role={"referee": "the Referee: tall, black kit, silver moustache, golden whistle, bowler hat",
                          "referee_bare": "the Referee without his hat", "nan_ref": "Nan, dressed in black, with a golden whistle"}.get(
                        _n, "one of the Referee's helpers"),
                    hat=dict(kind="bowler", color=INK, brim=GOLD) if _n == "referee" else None,
                    top=dict(kind="ref", color=INK, trim=WHITE), bottom=dict(kind="kit", color=INK, shoes=INK, socks=INK, trim=WHITE))
CAST["pe_teacher"] = dict(role="the PE teacher: tracksuit and whistle", height=1.2, skin="#E0AC86", hair="teacher", whistle=True, hat=None,
                          top=dict(kind="track", color="#0fa3a3", trim=WHITE), bottom=dict(kind="track", color="#0fa3a3", trim=WHITE, shoes=WHITE, socks=WHITE))

# episodes 2 to 5: people who became full referees (they wear the bowler hat), Nan losing her temper, more players
for _n, _s, _h, _t, _hat, _r in (("pe_ref", "#E0AC86", "teacher", None, 1, "the PE teacher, turned into a referee"),
                                 ("postman_ref", "#F5CDB0", "fogg", None, 1, "the postman, turned into a referee"),
                                 ("nan_red", "#ff5a4d", "grandma", None, 0, "Nan, red with anger"),
                                 ("nan_purple", "#a855f7", "grandma", None, 0, "Nan, purple with anger"),
                                 ("nan_boss", "#F2C6A8", "grandma", None, 1, "Nan, the new referee (bowler hat)")):
    CAST[_n] = dict(height=1.1, skin=_s, hair=_h, hair_tint=_t, whistle=True, role=_r, hat=dict(kind="bowler", color=INK, brim=GOLD) if _hat else None,
                    top=dict(kind="ref", color=INK, trim=WHITE), bottom=dict(kind="kit", color=INK, shoes=INK, socks=INK, trim=WHITE))
_player("keeper", "a goalkeeper, green shirt, number 1", "#A0704B", "dex", 1, "#16a34a", WHITE, INK, height=1.15)
_player("dave", "Dave, sent off long ago (blue shirt, number 6)", "#F5CDB0", "gary", 6, "#2563eb", WHITE, WHITE, height=1.05)


# ------------------------------------------------------------------ clothes

def _digits(txt, w, h):
    """Mask of the shirt number."""
    f = ImageFont.truetype(os.path.join(P.ROOT, "assets", "fonts", "Montserrat-900.ttf"), 400)
    l, t, r, b = f.getbbox(txt)
    im = Image.new("L", (r - l, b - t))
    ImageDraw.Draw(im).text((-l, -t), txt, font=f, fill=255)
    return np.asarray(im.resize((w, h))) > 127


def _number(out, x, y, txt, color, sgn, cy=0.0, H=1.15, W=1.45):
    if len(txt) == 1:
        W *= 0.52
    m = _digits(txt, 300, 300)
    u, v = 0.5 - sgn * x / W, 0.5 - (y - cy) / H
    ok = (u >= 0) & (u < 1) & (v >= 0) & (v < 1)
    hit = np.zeros(len(x), bool)
    hit[ok] = m[(v[ok] * 299).astype(int), (u[ok] * 299).astype(int)]
    out[hit] = color


_top, _leg, _hat = P.paint_top, P.paint_leg, P.hat


def paint_top(part, x, y, z, n, S):
    t, skin = S["top"], rgb(S["skin"])
    if t["kind"] not in ("kit", "ref", "track"):
        return _top(part, x, y, z, n, S)
    base, trim, side = rgb(t["color"]), rgb(t["trim"]), abs(n[1]) < 0.5
    out = np.tile(base, (len(x), 1))
    front, back = n[2] < -0.5, n[2] > 0.5
    if part == "arm":
        cut = t.get("cut", -0.62)
        out[(y < cut + 0.16) & (y >= cut)] = trim
        if t["kind"] == "track" and side and not front and not back:
            out[np.abs(np.abs(z) - 0.17) < 0.07] = trim
        out[y < cut] = skin
        if n[1] < -0.5:
            out[:] = skin
        return out
    if t["kind"] == "kit":
        if side:
            out[y > 0.86] = trim
        if front:
            out[np.abs(x) < (y - 0.66) * 0.9] = trim
            out[np.abs(x) < (y - 0.78) * 0.9] = skin
        if front or back:
            _number(out, x, y, t["number"], trim if t["color"] == PURPLE else rgb(WHITE), 1 if front else -1, cy=-0.08 if front else 0.0)
    elif t["kind"] == "ref":
        if front:
            ax = np.abs(x)
            out[(ax < 0.5) & (y > 0.68 + 0.4 * np.abs(ax - 0.26))] = trim
            out[ax < (y - 0.74) * 0.8] = skin
            out[(ax < 0.02) & (y < 0.6)] = base * 2.2
            pk = (np.abs(x + 0.5) < 0.27) & (np.abs(y - 0.12) < 0.3)              # the pocket, with a card peeping out
            out[pk] = base * 2.4
            out[(np.abs(x + 0.5) < 0.23) & (np.abs(y - 0.09) < 0.27)] = base * 1.35
            out[(np.abs(x + 0.5) < 0.16) & (y > 0.42) & (y < 0.56)] = rgb("#ff1f2e")
        if side:
            out[y < -0.9] = trim
    else:
        if front:
            out[np.abs(x) < 0.05] = trim
            out[(np.abs(x) < 0.5) & (y > 0.76)] = trim
        if side:
            out[(y > 0.05) & (y < 0.22)] = trim
    if n[1] > 0.5:
        out[:] = trim if t["kind"] == "kit" else base
    return out


def paint_leg(x, y, z, n, S):
    b, skin = S["bottom"], rgb(S["skin"])
    if b["kind"] not in ("kit", "track"):
        return _leg(x, y, z, n, S)
    base, trim, shoe, sock, side = rgb(b["color"]), rgb(b["trim"]), rgb(b["shoes"]), rgb(b["socks"]), abs(n[1]) < 0.5
    out = np.tile(base, (len(x), 1))
    if b["kind"] == "track":
        if side and abs(n[0]) > 0.5:
            out[np.abs(np.abs(z) - 0.17) < 0.07] = trim
    else:
        out[y < 0.12] = skin
        out[(y < 0.2) & (y >= 0.12)] = trim if b["color"] != WHITE else rgb(PURPLE)
        out[y < -0.18] = sock
        out[(y < -0.18) & (y > -0.3)] = trim
        if b.get("long") is not None:                                             # the shirt hangs down to his knees
            shirt = rgb(S["top"]["color"])
            out[y > b["long"]] = shirt
            out[(y > b["long"]) & (y < b["long"] + 0.14)] = rgb(S["top"]["trim"])
    out[y < -0.72] = shoe
    out[y < -0.93] = rgb(WHITE)
    if n[1] < -0.5:
        out[:] = shoe * 0.5
    return out


def hat(h):
    if h["kind"] != "bowler":
        return _hat(h)
    y0 = 0.34
    dome = [_ring(0.74, 0.74, y0, 0.02)] + [_ring(0.76 * math.cos(q) ** 0.7, 0.76 * math.cos(q) ** 0.7, y0 + 0.2 + 0.62 * math.sin(q), 0.02)
                                           for q in np.linspace(0, 1.54, 10)]
    brim = [_ring(r, r * 0.96, y0 + dy, 0.02) for r, dy in ((0.72, -0.04), (0.95, -0.05), (1.12, 0.05), (1.14, 0.11), (1.1, 0.12), (0.94, 0.03), (0.72, 0.04), (0.72, -0.04))]
    band = [_ring(r, r, y, 0.02) for r, y in ((0.74, y0 + 0.03), (0.785, y0 + 0.03), (0.785, y0 + 0.21), (0.74, y0 + 0.21), (0.74, y0 + 0.03))]
    return [_acc("bowler", _shell(dome), h["color"]), _acc("bowler brim", _shell(brim), h["color"]), _acc("bowler band", _shell(band), h["brim"])]


P.paint_top, P.paint_leg, P.hat = paint_top, paint_leg, hat


# ------------------------------------------------------------------ things worn on the body (torso space: x right, y up, -z forward)

def scarf(style="front"):
    """Nan's giant scarf, purple and yellow. "front": two long ends down the front. "side": one end over the shoulder (the number shows)."""
    out, n = [], 14
    for i in range(n):
        rows = []
        for j in range(5):
            a = 2 * math.pi * (i + j / 4) / n
            rows.append([((0.72 + 0.25 * math.cos(q)) * math.cos(a), 0.93 + 0.22 * math.sin(q) + 0.15 * math.sin(a), (0.62 + 0.25 * math.cos(q)) * math.sin(a))
                         for q in (2 * math.pi * k / 12 for k in range(12))])
        out.append(_acc("scarf", _shell(rows), (PURPLE, YELLOW)[i % 2]))
    ends = ((0.42, -0.70, 9), (-0.40, -0.74, 7)) if style == "front" else ((0.72, -0.68, 4),)
    for (x, z, m) in ends:
        for c in (0, 1):
            bx = [((0.56, 0.27, 0.16), (x + 0.012 * k, 0.74 - 0.27 * k, z), 0) for k in range(m) if k % 2 == c]
            out.append(_acc("scarf end", _blocks(bx), (YELLOW, PURPLE)[c]))
        fr = [((0.07, 0.24, 0.1), (x + 0.012 * m - 0.22 + 0.11 * k, 0.74 - 0.27 * m + 0.03, z), 0) for k in range(5)]
        out.append(_acc("scarf fringe", _blocks(fr), WHITE))
    return out


def whistle():
    out = [_acc("cord", _blocks([((0.06, 0.95, 0.05), (sx * 0.24, 0.56, -0.54), -sx * 27) for sx in (-1, 1)]), "#ef4444"),
           _acc("golden whistle", _ball((0.0, 0.0, -0.66), 0.21), GOLD),
           _acc("golden whistle", _blocks([((0.42, 0.17, 0.2), (-0.24, 0.09, -0.66), 0)]), GOLD)]
    return out


def build(name):
    S = CAST[name]
    P.CAST[name] = S
    P.build(name)
    extra = (scarf(S["scarf"]) if S.get("scarf") else []) + (whistle() if S.get("whistle") else [])
    _add(name, extra)
    p = os.path.join(P.SPECS, name + ".json")
    d = json.load(open(p))
    d["made_by"] = "tools/football_cast.py"
    json.dump(d, open(p, "w"), indent=2)


def _add(name, extra):
    p = os.path.join(P.BUILT, name, "avatar.json")
    d = json.load(open(p))
    for a in extra:
        a["part"] = "Torso"
    d["accessories"] += extra
    json.dump(d, open(p, "w"))


def build_nan():
    """Nan = grandma's real clothes + the giant scarf."""
    dst = os.path.join(P.BUILT, "nan")
    shutil.copytree(os.path.join(P.BUILT, "grandma"), dst, dirs_exist_ok=True)
    p = os.path.join(dst, "avatar.json")
    d = json.load(open(p))
    d["name"] = "nan"
    json.dump(d, open(p, "w"))
    _add("nan", scarf("front"))
    s = json.load(open(os.path.join(P.SPECS, "grandma.json")))
    s.update(name="nan", role="Benny's nan, the loudest fan in town (giant scarf)", made_by="tools/football_cast.py")
    json.dump(s, open(os.path.join(P.SPECS, "nan.json"), "w"), indent=2)
    print("built nan")


if __name__ == "__main__":
    for n in sys.argv[1:] or ["nan"] + list(CAST):
        build_nan() if n == "nan" else build(n)
