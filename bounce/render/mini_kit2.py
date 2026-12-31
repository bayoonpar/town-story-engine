"""Mini Golf Town kit, part 2 (episodes 2 to 5): the ant, the bunker desert, King Putt's own green, and their props.

Sets: bunker_desert (a sand trap for people smaller than a golf ball), king_green (King Putt's hole in Tiny Town: cup at (0, -9),
throne behind it, two trophy stands at (-7.5, -10) and (7.5, -10), top 1.2 high: "place": [x, y, yaw, -1.2] stands somebody on one).
Creature "ant[:open][:mad][:happy][:watch][:leg][:sit]", ~6 tall and 11 long at scale 1. Riders: z 4.4 at its y -0.4, z 5.7 at y -3.6.
Props: ball_mom, ball_note (golf balls with writing, radius 2.5, origin = the centre), cupcake_flat, lunchbox_flat, ruler (13 long,
along y), tee_board, sand_swirl, big_crown, chef_hat, big_cookie, wig, matchbox_bed, night_window, pencil_leg, dad_watch.
"""
import math
import random

import bpy

import golf_kit as G
import mini_kit as M
import sets as S
import sets_school as K
from sets import Batch, mat


def _lib():
    return __import__("proplib")


def _node(k, name, loc, rot=(0, 0, 0), parent=None):
    p = bpy.data.objects.new(name, None)
    bpy.context.scene.collection.objects.link(p)
    p.parent = parent or k.root
    p.location, p.rotation_euler = loc, tuple(math.radians(a) for a in rot)
    return p


# ------------------------------------------------------------------ the ant

def _watch(k, parent, loc, rot, s=1.0):
    n = _node(k, "watch", loc, rot, parent)
    n.scale = (s, s, s)
    for o in (k.torus(0.62, 0.17, (0, 0, 0), "#5b3416", seg=24),
              k.cyl(0.62, 0.3, (0, 0.72, 0), "#ffc81e", rot=(90, 0, 0), rough=0.25),
              k.cyl(0.5, 0.06, (0, 0.89, 0), "#fffdf5", rot=(90, 0, 0), bevel=0, emit=0.25),
              k.box((0.08, 0.05, 0.36), (0, 0.94, 0.14), "#111111", bevel=0),
              k.box((0.28, 0.05, 0.08), (0.12, 0.94, 0), "#e11d48", bevel=0)):
        o.parent = n
    return n


def ant(k, open_=False, mad=False, happy=False, watch=False, leg=False):
    c, d, l_ = "#a63a20", "#6f2413", "#c9552f"
    k.sphere(2.5, (0, -4.3, 3.4), c, scale=(0.95, 1.25, 0.92), rough=0.28)
    for i, y in enumerate((-3.0, -4.4, -5.8)):
        k.torus((2.24, 2.36, 1.96)[i], 0.14, (0, y, 3.4), d, rot=(90, 0, 0), seg=36, rough=0.4)
    k.sphere(1.5, (0, -0.3, 3.1), l_, scale=(1, 1.35, 0.9), rough=0.3)
    k.sphere(0.8, (0, -1.9, 3.1), d, rough=0.4)
    h = _node(k, "ant_head", (0, 2.9, 4.0))
    P = [k.sphere(1.95, (0, 0, 0), c, scale=(1.08, 0.95, 1.0), rough=0.28)]
    for sx in (-1, 1):
        P.append(k.sphere(0.92, (sx * 0.98, 1.22, 0.62), "#ffffff", scale=(0.95, 0.72, 1.1), rough=0.15, emit=0.1))
        P.append(k.sphere(0.46, (sx * 0.86, 1.78, 0.56), "#111111", scale=(1, 0.5, 1.1), rough=0.1))
        P.append(k.sphere(0.15, (sx * 0.72, 1.98, 0.84), "#ffffff", emit=0.8))
        if mad:
            P.append(k.box((1.5, 0.5, 0.34), (sx * 1.0, 1.45, 1.62), d, rot=(0, sx * -24, 0), bevel=0.1))
        if happy:
            P.append(k.sphere(0.34, (sx * 1.5, 1.3, -0.35), "#ff8f7a", scale=(1, 0.4, 0.8), rough=0.7))
        P.append(k.cyl(0.13, 1.7, (sx * 0.75, 0.5, 2.35), d, rot=(-24, sx * 24, 0), sides=10, bevel=0))        # antennae
        P.append(k.cyl(0.11, 1.5, (sx * 1.2, 1.35, 3.5), d, rot=(-50, sx * 18, 0), sides=10, bevel=0))
        P.append(k.sphere(0.27, (sx * 1.42, 1.98, 3.98), "#ffc928", rough=0.4))
        g = 1.05 if open_ else 0.5                                                                         # soft pincers
        P.append(k.cyl(0.3, 1.0, (sx * g, 1.7, -1.2), d, rot=(-72, 0, sx * -14), r2=0.2, sides=12, bevel=0))
        P.append(k.sphere(0.24, (sx * (g - 0.05), 2.15, -1.08), d))
    if open_:
        P.append(k.sphere(0.78, (0, 1.5, -0.62), "#4a0d12", scale=(1.05, 0.5, 0.85), rough=0.9))
        P.append(k.sphere(0.46, (0, 1.78, -0.92), "#ff7f97", scale=(1, 0.4, 0.5), rough=0.5))
    else:
        for i in range(15):                                                                                  # a smile
            a = math.radians(205 + 130 * i / 14)
            x, z = 0.95 * math.cos(a), 0.05 + 0.75 * math.sin(a)
            P.append(k.sphere(0.085, (x, 1.86 * math.sqrt(1 - (x / 2.1) ** 2 - (z / 1.95) ** 2) + 0.02, z), "#3a0d08", rough=0.5))
    for o in P:
        o.parent = h
    for sx in (-1, 1):
        for i, (y, sp) in enumerate(((0.9, 26), (-0.4, 0), (-1.6, -26))):
            held = leg and sx < 0 and i == 0
            piv = _node(k, "leg_held" if held else "walkleg", (sx * 1.0, y, 3.0), (0, 0, sx * sp))
            piv["phase"] = float((i + (sx > 0)) % 2)
            piv["base"] = math.radians(sx * sp)
            if held:                                                        # held out to the front, to show the watch
                piv.rotation_euler = (0, 0, 0)
                parts = [k.cyl(0.3, 2.9, (-1.0, 1.35, 0.0), d, rot=(-60, -30, 0), sides=12, bevel=0), k.sphere(0.4, (-1.75, 2.55, 0.0), l_),
                         k.cyl(0.27, 3.0, (-1.75, 2.55, 1.5), d, sides=12, bevel=0), k.sphere(0.4, (-1.75, 2.55, 3.1), l_)]
                _watch(k, piv, (-1.75, 2.55, 1.55), (0, 0, 0), 1.15)
            else:
                parts = [k.cyl(0.27, 2.2, (sx * 0.95, 0, 0.55), d, rot=(0, sx * 58, 0), sides=12, bevel=0),
                         k.sphere(0.34, (sx * 1.9, 0, 1.1), l_),
                         k.cyl(0.2, 4.1, (sx * 2.45, 0, -0.95), d, rot=(0, sx * -15, 0), r2=0.26, sides=12, bevel=0),
                         k.sphere(0.36, (sx * 2.95, 0.1, -2.75), d, scale=(1, 1.3, 0.7))]
                if watch and sx < 0 and i == 0:
                    _watch(k, piv, (sx * 2.42, 0, -0.75), (0, 0, 0), 1.0)
            for o in parts:
                o.parent = piv


def creature(k, style, arg):
    o = set(a for a in arg.split(":") if a)
    ant(k, "open" in o, "mad" in o, "happy" in o, "watch" in o, "leg" in o)


# ------------------------------------------------------------------ props

def _ball(k, r=2.5):
    k.sphere(r, (0, 0, 0), "#ffffff", rough=0.25, emit=0.1)
    for i in range(110):
        th, ph = math.acos(1 - 2 * (i + 0.5) / 110), math.pi * (1 + 5 ** 0.5) * i
        d = (math.sin(th) * math.cos(ph), math.sin(th) * math.sin(ph), math.cos(th))
        if not (d[1] > 0.35 and abs(d[2]) < 0.62):
            k.sphere(r * 0.105, tuple(0.93 * r * q for q in d), "#cfd6e2", rough=0.6)


def _wrapped(k, text, size, z, col, r=2.5):
    """Letters laid one by one round the ball, so long words follow the curve."""
    n, step = len(text), size * 0.72 / r
    for i, ch in enumerate(text):
        if ch == " ":
            continue
        a = (i - (n - 1) / 2) * step
        rr = math.sqrt(max(0.1, r * r - z * z)) + 0.04
        t = K.text(ch, (0, 0, 0), size, col)
        t.parent = k.root
        t.location = (-rr * math.sin(a), rr * math.cos(a), z)
        t.rotation_euler = (t.rotation_euler[0] - math.asin(max(-1, min(1, z / r))) * 0.9, 0, t.rotation_euler[2] + a)


def ball_mom(k):
    _ball(k)
    _wrapped(k, "MOM", 1.9, 0.0, "#e11d48")


def ball_note(k):
    _ball(k)
    _wrapped(k, "DON'T", 1.15, 0.72, "#1d4ed8")
    _wrapped(k, "PUTT!", 1.15, -0.62, "#1d4ed8")


def _squash(k, fn, sx, sz):
    fn(k)
    p = _node(k, "squash", (0, 0, 0))
    p.scale = (sx, sx, sz)
    for o in list(k.root.children):
        if o is not p:
            o.parent = p


def cupcake_flat(k):
    _squash(k, M.cupcake, 1.35, 0.3)


def lunchbox_flat(k):
    _squash(k, M.lunchbox, 1.2, 0.24)


def ruler(k):                                              # along y, its middle at the origin (so a pitch tips it like a seesaw)
    k.box((2.6, 13.0, 0.3), (0, 0, 0), "#ffd76a", bevel=0.06, rough=0.5)
    for i in range(25):
        k.box((1.1 if i % 4 == 0 else 0.6, 0.09, 0.05), (1.3 - (0.55 if i % 4 == 0 else 0.3), -6 + i * 0.5, 0.16), "#5b3a1e", bevel=0)


def tee_board(k):                                          # a golf tee as a surfboard: the cup in front (+y)
    k.cyl(0.55, 7.4, (0, -0.6, 0.55), "#ff4d4d", rot=(-90, 0, 0), r2=0.72, sides=20, bevel=0, rough=0.35)
    k.cyl(0.05, 1.5, (0, -5.0, 0.55), "#ff4d4d", rot=(-90, 0, 0), r2=0.55, sides=20, bevel=0, rough=0.35)
    k.cyl(0.72, 1.1, (0, 3.6, 0.62), "#ff4d4d", rot=(-90, 0, 0), r2=1.5, sides=26, bevel=0, rough=0.35)
    k.cyl(1.55, 0.3, (0, 4.25, 0.62), "#ff7a7a", rot=(-90, 0, 0), sides=26, rough=0.35)
    for sx in (-1, 1):                                     # sand spray at the nose
        for i in range(3):
            k.sphere(0.5 - 0.1 * i, (sx * (1.5 + 0.6 * i), 2.8 - 1.1 * i, 0.25), "#f6dca0", scale=(1, 1.4, 0.8), rough=1.0)


def sand_swirl(k):                                         # quicksand rings round somebody who sinks
    for i, (r, c) in enumerate(((4.3, "#e6bd70"), (3.3, "#d6a856"), (2.3, "#c4933f"))):
        k.cyl(r, 0.05, (0, 0, 0.03 + i * 0.03), c, sides=40, bevel=0, rough=1.0)
    for i, (R, t) in enumerate(((4.3, 0.22), (3.35, 0.17), (2.4, 0.14))):
        k.torus(R, t, (0, 0, 0.05 + 0.03 * i), "#f7dfa4", seg=40, rough=1.0)
    for i in range(12):
        a = i * 0.9
        r = 1.6 + i * 0.22
        k.box((0.9, 0.16, 0.1), (r * math.cos(a), r * math.sin(a), 0.14), "#fbe9bb", rot=(0, 0, math.degrees(a) + 80), bevel=0.03)


def big_crown(k):                                          # King Putt's crown, lying about: ~5 wide
    n = 6
    k.torus(2.1, 0.42, (0, 0, 0.4), "#ffffff", seg=36, rough=0.9)
    k.cyl(2.05, 1.5, (0, 0, 1.2), "#ffc81e", r2=2.35, sides=36, bevel=0, rough=0.25)
    k.sphere(1.95, (0, 0, 1.4), "#a3122c", scale=(1, 1, 0.55), rough=0.9)
    for i in range(n):
        a = 2 * math.pi * i / n + math.pi / 2
        x, y = 2.3 * math.cos(a), 2.3 * math.sin(a)
        k.cyl(0.95, 2.0, (x, y, 2.7), "#ffc81e", r2=0.05, sides=4, bevel=0, rough=0.25)
        k.sphere(0.32, (x, y, 3.8), "#fff3b0", rough=0.25)
        k.sphere(0.36, (2.33 * math.cos(a), 2.33 * math.sin(a), 1.35), ("#e11d48", "#a855f7", "#38bdf8")[i % 3], rough=0.12)


def chef_hat(k):
    k.cyl(0.95, 1.2, (0, 0, 0.6), "#ffffff", sides=28, rough=0.8)
    for i in range(7):
        a = 2 * math.pi * i / 7
        k.sphere(0.62, (0.62 * math.cos(a), 0.62 * math.sin(a), 1.55), "#ffffff", rough=0.85)
    k.sphere(0.85, (0, 0, 1.75), "#ffffff", rough=0.85)


def wig(k):                                                # the baker's hair: a ring of brown curls, open at the front. Origin = head middle
    rng = random.Random(5)
    for j, (z, r, n) in enumerate(((-0.55, 1.12, 13), (0.0, 1.2, 14), (0.5, 1.05, 12), (0.95, 0.62, 7))):
        for i in range(n):
            a = 2 * math.pi * (i + 0.5 * (j % 2)) / n
            if math.sin(a) > 0.62 and j < 2:
                continue
            k.sphere(rng.uniform(0.42, 0.52), (r * math.cos(a), r * math.sin(a) - 0.1, z), ("#7a3f16", "#8f4d1e")[(i + j) % 2], rough=0.8)
    k.sphere(0.6, (0, -0.1, 1.15), "#8f4d1e", rough=0.8)


def big_cookie(k):
    k.cyl(2.3, 0.7, (0, 0, 2.3), "#d99a4e", rot=(-90, 0, 0), sides=34, bevel=0.2, rough=0.85)
    rng = random.Random(3)
    for i in range(16):
        a, r = i * 2.4, 0.5 + 1.45 * ((i % 5) / 4)
        k.sphere(rng.uniform(0.2, 0.32), (r * math.cos(a), 0.36, 2.3 + r * math.sin(a)), "#4b2412", scale=(1, 0.5, 1), rough=0.5)


def matchbox_bed(k):                                       # lie along x with z 1.55
    k.box((6.6, 3.4, 1.0), (0, 0, 0.5), "#2563eb", bevel=0.08)
    k.box((6.3, 3.1, 0.5), (0, 0, 1.15), "#fff7e6", bevel=0.2, rough=0.9)
    k.box((1.5, 2.5, 0.45), (-2.2, 0, 1.55), "#ffffff", bevel=0.2, rough=0.95)
    k.box((6.62, 0.05, 0.5), (0, 1.71, 0.5), "#b5651d", bevel=0)


def pencil_leg(k):                                         # a pencil with a golden boot: one of the King's legs. Lies along x
    k.cyl(0.34, 4.2, (0, 0, 0.36), "#ffc928", rot=(0, 90, 0), sides=6, bevel=0)
    k.cyl(0.36, 0.4, (-2.2, 0, 0.36), "#cfd6e2", rot=(0, 90, 0), sides=12, rough=0.25)
    k.cyl(0.35, 0.5, (-2.65, 0, 0.36), "#ff7d9c", rot=(0, 90, 0), sides=12)
    k.box((1.0, 1.7, 1.2), (2.4, 0.3, 0.6), "#ffc81e", bevel=0.2, rough=0.25)
    k.box((0.5, 1.3, 1.3), (1.8, 0, 0.65), "#ffffff", bevel=0.2, rough=0.9)


def pencil_legs(k):                                        # the pair, standing: what was under the robe. Top at z 4.6
    for sx in (-1, 1):
        k.cyl(0.36, 4.0, (sx * 0.75, 0, 2.5), "#ffc928", sides=6, bevel=0)
        k.cyl(0.38, 0.35, (sx * 0.75, 0, 4.4), "#cfd6e2", sides=12, rough=0.25)
        k.box((1.15, 1.7, 0.85), (sx * 0.78, 0.25, 0.42), "#ffc81e", bevel=0.2, rough=0.25)


def dad_watch(k):
    n = _watch(k, k.root, (0, 0, 1.0), (0, 0, 0), 1.0)
    n.scale = (1.4,) * 3


def night_window(k):                                       # a bedroom window at night, and somebody big is looking in
    k.box((8.6, 0.3, 8.0), (0, -1.6, 4.0), "#14235a", bevel=0, emit=0.35)
    for i in range(16):
        k.sphere(0.07, (-3.9 + (i * 2.7) % 7.8, -1.4, 0.8 + (i * 1.93) % 6.6), "#ffffff", emit=1.6)
    k.sphere(3.3, (0.4, -1.3, 3.2), "#a63a20", scale=(1.08, 0.3, 1.0), rough=0.3)
    for sx in (-1, 1):
        k.sphere(1.45, (0.4 + sx * 1.6, -0.55, 4.2), "#ffffff", scale=(1, 0.3, 1.1), rough=0.15, emit=0.35)
        k.sphere(0.72, (0.4 + sx * 1.4, -0.22, 4.1), "#111111", scale=(1, 0.3, 1.1), rough=0.1)
        k.sphere(0.24, (0.4 + sx * 1.2, -0.02, 4.55), "#ffffff", emit=1.0)
    k.torus(1.0, 0.13, (0.4, -0.35, 2.35), "#3a0d08", rot=(90, 0, 0), seg=28)
    k.box((2.6, 0.5, 1.2), (0.4, -0.35, 2.95), "#a63a20", bevel=0.3, rough=0.3)
    for (sz, p) in (((9.6, 0.6, 0.7), (0, 0.1, 8.2)), ((9.6, 0.9, 0.7), (0, 0.2, -0.1)), ((0.7, 0.6, 8.4), (-4.45, 0.1, 4.0)),
                    ((0.7, 0.6, 8.4), (4.45, 0.1, 4.0)), ((0.35, 0.4, 8.0), (0, 0.15, 4.0)), ((8.4, 0.4, 0.35), (0, 0.15, 5.9))):
        k.box(sz, p, "#ffffff", bevel=0.08)
    for sx in (-1, 1):
        for i in range(3):
            k.box((0.75, 0.5, 9.0), (sx * (5.0 + i * 0.6), 0.45 + 0.12 * (i % 2), 4.2), ("#60a5fa", "#3b82f6")[i % 2], bevel=0.2, rough=0.9)


# ------------------------------------------------------------------ sets

def bunker_desert(rng):
    """A sand trap, seen by people smaller than a golf ball: dunes, a wall of turf far away, lost things half buried."""
    sand = S._noise_mat("bd_sand", "#f4d58e", "#eac678", scale=22.0, rough=1.0, speck="#cfa050", bump=0.18)
    S.plane("bd_floor", -900, -900, 900, 900, 0.0, sand)
    k = _lib().Kit("bd_dunes")
    for (x, y, rx, ry, rz) in ((-34, -40, 30, 17, 9), (18, -52, 40, 18, 12), (58, -34, 26, 15, 8), (-78, -58, 40, 22, 14), (-12, -28, 15, 8, 3.2),
                               (36, -22, 13, 7, 2.8), (90, -70, 44, 24, 16), (-50, -20, 13, 7, 2.6)):
        o = k.sphere(1.0, (x, y, -0.4), "#f0ce84", scale=(rx, ry, rz), rough=1.0)
        o.data.materials.clear()
        o.data.materials.append(sand)
    B = Batch("bd_ripples")
    rip = mat("bd_rip", "#e3bb69", 1.0)
    for i in range(46):                                                        # rake lines: it is still a bunker
        B.box((-60 + (i * 17.3) % 120, -24 + (i * 7.9) % 34, 0.02), (rng.uniform(4, 9), 0.16, 0.07), rip, rng.uniform(-6, 6))
    B.build()
    W = Batch("bd_lip")                                                        # the lip of the bunker: earth, then grass as tall as trees
    earth, g1, g2 = mat("bd_earth", "#8a5f3a", 0.95), mat("bd_g1", "#59bf35", 0.8), mat("bd_g2", "#3f9f27", 0.8)
    for i in range(34):
        a = math.radians(188 + i * 5.0)
        x, y = 135 * math.cos(a), 118 * math.sin(a) + 10
        W.box((x, y, 8), (15, 15, 17), earth, math.degrees(a))
        W.box((x, y, 17.5), (16, 17, 3.5), g1, math.degrees(a))
        for j in range(5):
            q = a + math.radians(rng.uniform(-2.6, 2.6))
            W.cone((133 * math.cos(q), 116 * math.sin(q) + 10, 18.5), rng.uniform(1.1, 1.8), 0.05, rng.uniform(9, 19), (g1, g2)[j % 2], 5)
    W.build(shadows=False)
    f = _lib().Kit("bd_flag")
    f.cyl(1.0, 74, (34, -124, 48), "#f8fafc", sides=14)
    f.box((22, 0.8, 13), (45.5, -124, 76), "#ef4444", bevel=0.2)
    q = _lib().Kit("bd_lost")                                                  # lost things
    q.sphere(6.0, (-22, -25, 2.6), "#ffffff", rough=0.3)
    for i in range(70):
        th, ph = math.acos(1 - 2 * (i + 0.5) / 70), math.pi * (1 + 5 ** 0.5) * i
        d = (math.sin(th) * math.cos(ph), math.sin(th) * math.sin(ph), math.cos(th))
        if d[2] > -0.3:
            q.sphere(0.62, (-22 + 5.65 * d[0], -25 + 5.65 * d[1], 2.6 + 5.65 * d[2]), "#cfd6e2", rough=0.6)
    q.cyl(0.35, 15, (24, -26, 7), "#d9a066", rot=(0, 12, 0), sides=10)         # a cocktail umbrella
    q.cyl(8.0, 3.6, (25.5, -26, 14.6), "#ff5fa8", r2=0.3, rot=(0, 12, 0), sides=12, bevel=0, rough=0.7)
    for i in range(6):
        a = math.pi * i / 3
        q.sphere(0.8, (25.0 + 6.6 * math.cos(a), -26 + 6.6 * math.sin(a), 13.6 - 1.4 * math.cos(a)), "#ffe14d", scale=(1, 1, 0.5))
    for x in (8.2, 14.8):                                                      # a warning on two pencils
        q.cyl(0.32, 6.5, (x, -12, 3.2), "#facc15", sides=6, bevel=0)
    q.box((8.6, 0.35, 3.7), (11.5, -11.7, 5.4), "#fffbe8", bevel=0.1)
    K.text("KEEP", (11.5, -11.45, 6.2), 1.45, "#e11d48")
    K.text("MOVING", (11.5, -11.45, 4.7), 1.45, "#e11d48")


def king_green(rng):
    """King Putt's own hole in Tiny Town: his green, the cup at (0, -9), his throne, his castle, two trophy stands."""
    soil = S._noise_mat("tt_soil", "#8a6242", "#7a5436", scale=14.0, rough=0.95, speck="#5b3c25", bump=0.2)
    S.plane("kg_floor", -120, -120, 120, 120, 0.0, soil)
    k = _lib().Kit("kg_green")
    g = k.cyl(21, 0.08, (0, -3, 0.0), "#7fd04a", sides=64, bevel=0, rough=0.9)
    g.data.materials.clear()
    g.data.materials.append(G._turf("tt_felt", "#7fd04a", 0.85))
    g2 = k.cyl(22.2, 0.05, (0, -3, 0.0), "#ffc81e", sides=64, bevel=0, rough=0.35)  # noqa: F841
    S.plane("kg_front", -60, 9, 60, 60, 0.03, G._turf("tt_felt", "#7fd04a", 0.85))
    k.cyl(1.15, 0.05, (0, -9, 0.06), "#ffffff", sides=30, bevel=0)
    k.cyl(0.98, 0.05, (0, -9, 0.08), "#0b0b10", sides=30, bevel=0)
    k.cyl(0.13, 9.0, (0.0, -9.9, 4.5), "#f8fafc", sides=10)
    k.box((3.4, 0.14, 2.1), (1.75, -9.9, 7.8), "#7c3aed", bevel=0.05)
    t = K.text("1", (1.75, -9.78, 7.75), 1.7, "#ffe14d")
    t.parent = k.root
    # the walls of the hole
    n, V, F = 40, [], []
    rows = ((62, -1), (60, 14), (63, 30), (59, 48), (62, 66), (56, 84))
    for (r, z) in rows:
        for i in range(n):
            a = 2 * math.pi * i / n
            q = r + 2.4 * math.sin(i * 2.3 + z)
            V.append((q * math.cos(a), q * math.sin(a), z))
    for j in range(len(rows) - 1):
        for i in range(n):
            i2 = (i + 1) % n
            F.append((j * n + i, j * n + i2, (j + 1) * n + i2, (j + 1) * n + i))
    me = bpy.data.meshes.new("kg_wall")
    me.from_pydata(V, [], F)
    me.materials.append(S._noise_mat("tt_earth", "#6e4a30", "#5c3b25", scale=9.0, rough=0.95, speck="#8f6a48", bump=0.25))
    S._link(bpy.data.objects.new("kg_wall", me)).visible_shadow = False
    # the castle front
    C = Batch("kg_castle")
    gold, gold2, wall, wall2 = mat("tt_gold", "#ffc81e", 0.3), mat("tt_gold2", "#e0a106", 0.35), mat("tt_cwall", "#e9ddff", 0.7), mat("kg_w2", "#cbb8f5", 0.7)
    red, glow = mat("kg_red", "#c4122f", 0.8), mat("tt_glow", "#ffe08a", 0.5, 1.1)
    cy = -34
    C.box((0, cy, 9), (44, 6, 18), wall)
    for i in range(12):
        C.box((-20.9 + i * 3.8, cy + 2.4, 19), (2.1, 1.4, 2.2), wall)
    for i in range(9):
        for j in range(3):
            C.box((-20 + i * 5 + (2.5 if j % 2 else 0), cy + 3.02, 3 + j * 5), (3.2, 0.2, 1.6), wall2)
    for (dx, r, h) in ((-22, 5, 25), (22, 5, 25), (-11, 3.4, 22), (11, 3.4, 22)):
        C.cone((dx, cy + 1, 0), r, r * 0.88, h, wall, 18)
        C.cone((dx, cy + 1, h), r * 1.1, r * 1.25, 1.4, gold2, 18)
        for i in range(7):
            a = 2 * math.pi * i / 7
            C.cone((dx + r * 1.05 * math.cos(a), cy + 1 + r * 1.05 * math.sin(a), h + 1.2), r * 0.42, 0.05, r * 0.95, gold, 6)
        C.box((dx, cy + 1 + r * 0.92, h * 0.68), (1.5, 0.8, 2.8), glow)
    for dx in (-6.6, 6.6):                                                    # banners with a putter-gold crown stripe
        C.box((dx, cy + 3.3, 10.5), (3.2, 0.25, 10), red)
        C.box((dx, cy + 3.45, 13.0), (2.0, 0.2, 0.5), gold)
        for i in (-1, 0, 1):
            C.cone((dx + i * 0.75, cy + 3.45, 13.2), 0.34, 0.03, 1.1, gold, 4)
    # throne on steps
    for i in range(3):
        C.box((0, -19.5 - i * 0.9, 0.35 + i * 0.7), (12 - i * 2.2, 7 - i * 1.8, 0.7), (gold2, wall, gold2)[i])
    C.box((0, -22.4, 5.6), (5.4, 1.0, 8.0), gold)
    C.box((0, -21.8, 5.4), (4.2, 0.5, 6.6), red)
    C.box((0, -20.8, 3.0), (4.8, 2.6, 1.4), red)
    for sx in (-1, 1):
        C.box((sx * 2.6, -20.8, 4.0), (0.8, 2.8, 2.4), gold)
        C.cone((sx * 2.5, -22.4, 9.6), 0.8, 0.05, 2.2, gold, 6)
        C.cone((sx * 7.5, -10, 0.0), 2.3, 2.0, 0.5, gold2, 24)                # the trophy stands
        C.cone((sx * 7.5, -10, 0.5), 1.8, 1.8, 0.7, wall, 24)
    C.cone((0, -22.4, 9.6), 1.0, 0.05, 3.0, gold, 6)
    C.build()
    L = Batch("kg_lamps")
    peg, bulb = mat("tt_peg", "#ff5d5d", 0.5), mat("tt_bulb", "#fff0b0", 0.3, 2.2)
    cols = (bulb, mat("tt_b2", "#ff9db5", 0.3, 1.8), mat("tt_b3", "#8fdcff", 0.3, 1.8))
    for x in (-14, 14, -27, 27):
        L.cone((x, -13, 0), 0.22, 0.34, 7.4, peg, 10)
        L.cone((x, -13, 7.4), 0.4, 1.2, 1.1, peg, 14)
        _lib().Kit("kg_lamp").sphere(0.95, (x, -13, 9.1), "#fff0b0", emit=2.0)
    for (y, x0) in ((-24, -26), (-24, 0), (-16, -40), (-16, 14)):
        for i in range(13):
            u = (i + 0.5) / 13
            z = 20.5 - 14.0 * u * (1 - u)
            L.box((x0 + 26 * u, y, z), (2.05, 0.09, 0.09), mat("tt_wire", "#2b1a12", 0.9))
            L.cone((x0 + 26 * u, y, z - 0.75), 0.28, 0.28, 0.6, cols[i % 3], 8)
    L.build()
    M._ball_house(None, -31, -22, 6.0, "#ef4444", -18)
    M._ball_house(None, 32, -22, 6.4, "#2563eb", 18)
    K.area_light((0, 4, 58), (40, 40), 26000.0, "#fff1c8", shadow=False)


PROPS = {f.__name__: f for f in (ball_mom, ball_note, cupcake_flat, lunchbox_flat, ruler, tee_board, sand_swirl, big_crown, chef_hat, big_cookie, wig,
                                 matchbox_bed, pencil_leg, pencil_legs, dad_watch, night_window)}
