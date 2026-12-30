"""Mini Golf Town kit (the second golf series): the crocodile of hole nine, Tiny Town, and their props.

Sets (actors around the origin, camera on +y):
  mini_nine    hole nine of the minigolf park. The lane runs from the tee (0, 0) away from the camera. Put the crocodile
               on it: {"style": "croc:...", "at": [0, -16, 0], "scale": 1.3}; a putt with yaw 90 rolls toward it.
  croc_mouth   INSIDE the mouth, for people smaller than a golf ball: the tongue runs along y, the way out is at y -26 (add
               the prop mouth_teeth at (0, -26): z 15 = open, z 5 = shut), the hole down the throat is at (0, 20).
  tiny_town    the town at the bottom of the hole: houses made of golf balls, lunchboxes and cupcakes, King Putt's castle far away.
Creature "croc[:shut|:half|:open|:wide][:laugh|:sneeze|:mad|:tickle][:notooth][:notongue]"; front lip at y +6.8 x scale.
Props: lunchbox (open, a shrunk person fits inside), cupcake (with a door), croc_tooth (hollow, with a round hole for the face:
worn like a mascot costume), mouth_teeth.
"""
import math
import random

import bpy

import golf_kit as G
import sets as S
import sets_school as K
from sets import Batch, mat, emit_mat

GREEN, GREEN2, BELLY = "#2fa84f", "#1f8a3e", "#f2e58a"


def _pivot(k, loc, rot=(0, 0, 0)):
    p = bpy.data.objects.new(k.name + "_pivot", None)
    bpy.context.scene.collection.objects.link(p)
    p.parent = k.root
    p.location, p.rotation_euler = loc, tuple(math.radians(a) for a in rot)
    return p


# ------------------------------------------------------------------ the crocodile

def croc(k, jaw="open", face="", tooth=True, tongue=True):
    """The minigolf crocodile, ~8 studs tall and 24 long at scale 1. His mouth is hole nine; the flag is on his tail."""
    ang = {"shut": 0.0, "half": 14.0, "open": 30.0, "wide": 46.0}[jaw]
    hz = 2.35 if jaw == "shut" else 2.7                                                      # height of the hinge
    # body, legs, tail
    k.box((7.4, 10.5, 4.6), (0, -7.6, 3.1), GREEN, bevel=1.1, rough=0.6)
    k.box((6.0, 9.0, 1.0), (0, -7.6, 0.75), BELLY, bevel=0.4, rough=0.7)
    for i in range(5):
        for sx in (-1, 1):
            k.cyl(0.75, 1.3, (sx * 1.5, -3.9 - i * 2.0, 5.9), "#ffd23f", r2=0.02, sides=4, bevel=0, rough=0.6)
    for sx in (-1, 1):
        for y in (-4.2, -10.8):
            k.box((2.3, 2.6, 2.4), (sx * 4.2, y, 1.4), GREEN2, bevel=0.6, rough=0.6)
            k.box((2.5, 3.2, 0.9), (sx * 4.5, y + 0.7, 0.45), GREEN, bevel=0.35, rough=0.6)
            for j in (-1, 0, 1):
                k.cyl(0.24, 0.7, (sx * 4.5 + j * 0.75, y + 2.4, 0.35), "#fffbe8", r2=0.02, rot=(-90, 0, 0), sides=6, bevel=0)
    pts = [(0.4, -13.4, 3.0), (1.6, -15.3, 3.1), (3.4, -16.8, 3.6), (5.4, -17.6, 4.7), (7.0, -17.7, 6.3), (7.9, -17.6, 8.2)]
    for i, p in enumerate(pts):
        r = 2.3 - i * 0.33
        k.sphere(r, p, GREEN if i % 2 else GREEN2, scale=(1.0, 1.05, 0.95), rough=0.6)
        k.cyl(0.5, 0.9, (p[0], p[1], p[2] + r * 0.95), "#ffd23f", r2=0.02, sides=4, bevel=0, rough=0.6)
    k.cyl(0.13, 6.0, (8.2, -17.6, 11.2), "#f8fafc", sides=10)
    k.box((3.4, 0.12, 2.2), (6.5, -17.6, 13.0), "#ef4444", bevel=0.04)
    n9 = K.text("9", (6.5, -17.5, 12.95), 1.9, "#ffffff")
    n9.parent = k.root
    # skull
    k.box((7.2, 4.6, 5.0), (0, -1.9, 3.4), GREEN, bevel=1.0, rough=0.6)
    # lower jaw
    k.box((6.6, 7.0, 1.5), (0, 3.1, 1.05), GREEN, bevel=0.45, rough=0.6)
    k.box((6.0, 6.6, 0.5), (0, 3.2, 0.35), BELLY, bevel=0.2, rough=0.7)
    k.box((5.7, 6.0, 0.2), (0, 2.9, 1.82), "#8e1230", bevel=0.05, rough=0.7)
    k.box((6.0, 0.4, 1.0 if jaw == "shut" else 3.6), (0, 0.25, 2.0 if jaw == "shut" else 3.3), "#5d0a20", bevel=0.05, rough=0.9)                # back of the mouth
    white = "#fffdf0"
    for i in range(6):
        x = -2.65 + i * 1.06
        k.cyl(0.42, 1.05, (x, 6.15, 2.2), white, r2=0.05, sides=10, bevel=0, rough=0.25)
    for sx in (-1, 1):
        for i in range(4):
            k.cyl(0.42, 1.05, (sx * 2.85, 1.3 + i * 1.2, 2.2), white, r2=0.05, sides=10, bevel=0, rough=0.25)
    if tongue and jaw != "shut":
        c = "#ff6f91"
        k.box((3.5, 5.6, 0.42), (0, 3.7, 2.05), c, bevel=0.18, rough=0.5)
        k.box((3.5, 3.3, 0.42), (0, 7.75, 1.12), c, rot=(-36, 0, 0), bevel=0.18, rough=0.5)     # rolls out like a ramp
        k.box((0.22, 5.2, 0.1), (0, 3.7, 2.27), "#e04f74", bevel=0.03)
        k.cyl(1.0, 0.06, (0, 1.5, 2.28), "#ffffff", sides=28, bevel=0)                         # the cup
        k.cyl(0.8, 0.08, (0, 1.5, 2.3), "#12060a", sides=28, bevel=0)
    # eyes: on top of the jaw, but always looking forward, so they show over the open mouth
    a = math.radians(ang)
    up_ = {"shut": 3.0, "half": 3.9, "open": 5.0, "wide": 5.0}[jaw]
    e = _pivot(k, (0, 3.4 * math.cos(a) - up_ * math.sin(a), hz + 3.4 * math.sin(a) + up_ * math.cos(a)))
    E, shut_eye = [], face in ("laugh", "sneeze", "tickle")
    for sx in (-1, 1):
        E.append(k.sphere(1.7, (sx * 1.85, -0.75, -0.25), GREEN, rough=0.6))
        E.append(k.cyl(1.6, 3.2, (sx * 1.85, -0.55, -1.7), GREEN, sides=20, rough=0.6))
        E.append(k.sphere(1.45, (sx * 1.85, 0, 0.1), GREEN2 if shut_eye else "#ffffff", rough=0.25, emit=0.0 if shut_eye else 0.15))
        if shut_eye:
            for q in (-1, 1):
                E.append(k.box((1.5, 0.3, 0.36), (sx * 1.85, 1.42, 0.1 + q * 0.42), "#10240f", rot=(0, sx * q * 32, 0), bevel=0.1) if face == "sneeze"
                         else k.box((1.15, 0.3, 0.36), (sx * 1.85 + q * 0.42, 1.42, 0.25), "#10240f", rot=(0, q * 42, 0), bevel=0.1))
            continue
        E.append(k.cyl(0.95, 0.5, (sx * 1.7, 1.24, 0.05), "#ffc81e", rot=(90, 0, 0), sides=40, rough=0.3))
        E.append(k.sphere(0.72, (sx * 1.66, 1.42, 0.05), "#111111", scale=(0.42, 0.4, 1.05), rough=0.15))
        E.append(k.sphere(0.2, (sx * 1.66 - 0.3, 1.66, 0.5), "#ffffff", emit=0.6))
        E.append(k.box((2.8, 1.7, 0.75), (sx * 1.85, 0.35, 1.2), GREEN2, rot=(8, sx * (-24 if face == "mad" else 6), 0), bevel=0.3))
    for o in E:
        o.parent = e
    # upper jaw on its hinge
    up = _pivot(k, (0, 0.0, hz), (ang, 0, 0))
    P = [k.box((6.8, 7.3, 2.0), (0, 3.2, 0.85), GREEN, bevel=0.6, rough=0.6),
         k.box((5.8, 6.4, 0.2), (0, 2.9, -0.13), "#a11638", bevel=0.05, rough=0.7)]
    for sx in (-1, 1):
        P.append(k.sphere(0.95, (sx * 0.95, 5.7, 1.75), GREEN, scale=(1, 1, 0.8), rough=0.6))
        P.append(k.sphere(0.34, (sx * 0.95, 6.5, 1.95), "#0e3a1a", rough=0.9))
        for i in range(3):
            P.append(k.box((0.5, 0.9, 0.25), (sx * 0.9, 1.4 + i * 1.35, 1.9), GREEN2, bevel=0.1, rough=0.6))
        for i in range(4):
            P.append(k.cyl(0.46, 1.2, (sx * 3.1, 1.0 + i * 1.25, -0.5), white, r2=0.05, rot=(180, 0, 0), sides=10, bevel=0, rough=0.25))
    for i, x in enumerate((-2.55, -1.55, -0.62, 0.62, 1.55, 2.55)):
        big = i in (2, 3)
        if i == 3 and not tooth:                                    # the one that falls out: a pink gap
            P.append(k.sphere(0.42, (x, 6.4, -0.1), "#ff6f91", scale=(1, 0.8, 0.5), rough=0.4))
            continue
        P.append(k.cyl(0.62 if big else 0.46, 1.9 if big else 1.2, (x, 6.45, -0.8 if big else -0.5), white, r2=0.08, rot=(180, 0, 0),
                       sides=12, bevel=0, rough=0.25))
    for o in P:
        o.parent = up


# ------------------------------------------------------------------ props

def lunchbox(k):
    """Open lunchbox, floor at z 0.2: a shrunk person (size ~0.35) stands inside."""
    c, d = "#38bdf8", "#0e7bc0"
    k.box((4.4, 2.4, 0.25), (0, 0, 0.13), d, bevel=0.08)
    for sx in (-1, 1):
        k.box((0.25, 2.4, 1.5), (sx * 2.1, 0, 0.8), c, bevel=0.08)
    k.box((4.4, 0.25, 1.5), (0, 1.1, 0.8), c, bevel=0.08)
    k.box((4.4, 0.25, 1.5), (0, -1.1, 0.8), c, bevel=0.08)
    k.box((4.4, 0.35, 2.3), (0, -1.75, 2.45), c, rot=(18, 0, 0), bevel=0.12)                 # the lid, standing open
    k.box((3.7, 0.1, 1.7), (0, -1.56, 2.5), "#bfe9ff", rot=(18, 0, 0), bevel=0.04)
    k.sphere(0.42, (-0.95, 1.25, 0.8), "#ef4444", scale=(1, 0.3, 1), rough=0.4)              # stickers
    k.box((0.75, 0.08, 0.75), (0.95, 1.25, 0.8), "#ffd21f", rot=(0, 45, 0), bevel=0.03)
    k.box((0.7, 0.2, 0.45), (0, 1.3, 1.4), "#f8fafc", bevel=0.05)
    k.sphere(0.55, (1.45, 0.25, 0.75), "#ef4444", rough=0.3)                                 # an apple, as big as her
    k.cyl(0.05, 0.3, (1.45, 0.25, 1.4), "#5b3a1e", sides=6, bevel=0)
    k.box((1.0, 1.1, 0.75), (-1.4, 0.2, 0.62), "#f0c987", bevel=0.12)
    k.box((1.06, 1.16, 0.14), (-1.4, 0.2, 0.66), "#7bc043", bevel=0.03)


def cupcake(k):
    """The baker's home: a cupcake with a front door, a window and a cherry."""
    k.cyl(1.35, 1.9, (0, 0, 0.95), "#ff8fc0", r2=1.75, sides=26, bevel=0, rough=0.7)
    for i in range(26):
        a = 2 * math.pi * i / 26
        k.box((0.13, 0.13, 1.9), (1.57 * math.cos(a), 1.57 * math.sin(a), 0.95), "#ffd0e5", bevel=0.02)
    for (r, z, c) in ((1.95, 2.2, "#fff4e0"), (1.6, 2.85, "#ffffff"), (1.15, 3.45, "#fff4e0"), (0.65, 3.95, "#ffffff")):
        k.sphere(r, (0, 0, z), c, scale=(1, 1, 0.46), rough=0.6)
    k.sphere(0.48, (0, 0, 4.55), "#e11d48", rough=0.15)
    k.cyl(0.04, 0.8, (0.12, 0, 5.2), "#2f6b2a", rot=(0, 14, 0), sides=6, bevel=0)
    rng = random.Random(4)
    for _ in range(26):
        a, q = rng.uniform(0, 6.283), rng.uniform(0.0, 0.9)
        r = 1.95 - 1.1 * q
        k.box((0.3, 0.1, 0.1), (r * 0.93 * math.cos(a), r * 0.93 * math.sin(a), 2.5 + 1.35 * q),
              rng.choice(("#ef4444", "#3b82f6", "#22c55e", "#facc15", "#a855f7")), rot=(0, 0, rng.uniform(0, 180)), bevel=0.03)
    k.box((0.85, 0.2, 1.35), (0, 1.55, 0.72), "#7c4a24", bevel=0.06)
    k.sphere(0.07, (0.27, 1.68, 0.7), "#ffd23f", rough=0.2)
    for sx in (-1, 1):
        k.box((0.52, 0.16, 0.52), (sx * 0.95, 1.38, 1.15), "#ffffff", rot=(0, 0, -sx * 34), bevel=0.04)
        k.box((0.38, 0.2, 0.38), (sx * 0.97, 1.4, 1.15), "#ffe9a0", rot=(0, 0, -sx * 34), bevel=0.02, emit=0.8)


def croc_tooth(k):
    """A big hollow cartoon tooth: a round body, two stubby roots on top and a big round cavity in front. Worn like a
    mascot costume, the person's face looks out of the cavity. Base at z 0. (Keep the face visible and the top wide: an
    earlier pointed white one with two eye holes looked like a hood.)"""
    w = "#ffeeb4"
    prof = ((1.45, 0.0), (1.72, 0.35), (1.86, 1.1), (1.84, 2.4), (1.72, 3.6), (1.66, 4.4), (1.5, 4.95), (1.0, 5.2), (0.01, 5.25))
    n, hz, hr = 72, 2.85, 1.02
    rows = []                                                                                  # finer rows, so the hole is round
    for (r0, z0), (r1, z1) in zip(prof, prof[1:]):
        m = max(1, int((z1 - z0) / 0.1))
        rows += [(r0 + (r1 - r0) * i / m, z0 + (z1 - z0) * i / m) for i in range(m)]
    rows.append(prof[-1])
    V = [(r * math.cos(2 * math.pi * i / n), 0.86 * r * math.sin(2 * math.pi * i / n), z) for r, z in rows for i in range(n)]
    F = []
    for j in range(len(rows) - 1):
        for i in range(n):
            f = (j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i)
            x, y, z = (sum(V[q][c] for q in f) / 4 for c in range(3))
            if not (y > 0 and x * x + (z - hz) ** 2 < hr * hr):
                F.append(f)
    me = bpy.data.meshes.new("croc_tooth")
    me.from_pydata(V, [], F)
    for p in me.polygons:
        p.use_smooth = True
    me.materials.append(mat("croc_enamel", w, 0.25))
    S._link(bpy.data.objects.new("croc_tooth", me)).parent = k.root
    for i in range(28):                                                                        # a soft rim around the hole
        a = 2 * math.pi * i / 28
        x, z = 1.06 * math.cos(a), hz + 1.06 * math.sin(a)
        k.sphere(0.19, (x, 0.86 * math.sqrt(max(0.1, 1.76 ** 2 - x * x)) + 0.02, z), "#fff7d6", rough=0.3)
    k.sphere(1.3, (0, -0.95, hz), "#5a3418", scale=(1, 0.25, 1.0), rough=0.9)                   # dark inside
    for sx in (-1, 1):                                                                         # the roots
        k.cyl(0.78, 1.3, (sx * 0.86, 0, 5.35), w, r2=0.5, rot=(0, sx * 10, 0), sides=24, bevel=0, rough=0.25)
        k.sphere(0.52, (sx * 0.98, 0, 6.0), w, rough=0.25)


def mouth_teeth(k):
    """The crocodile's upper front teeth, seen from inside: a gum bar 27 wide, the tips 7 below z 0."""
    k.box((33, 3.4, 16.0), (0, 0, 7.9), "#d8456b", bevel=1.0, rough=0.5)
    for i in range(7):
        k.cyl(1.9, 7.2, (-11.4 + i * 3.8, 0, -3.4), "#fffdf0", r2=0.3, rot=(180, 0, 0), sides=14, bevel=0, rough=0.25)


# ------------------------------------------------------------------ sets

def _path_mat():
    return S._noise_mat("mg_path", "#f6d3a6", "#efc48f", scale=26.0, rough=0.9, speck="#c99a66", bump=0.1)


def mini_nine(rng):
    """Hole nine: the crocodile's lane, with the rest of the minigolf park behind it."""
    S.plane("rough", -900, -900, 900, 900, 0.0, G._turf("rough", "#4fae2c", 0.62))
    S.plane("mg_plaza", -70, -60, 70, 60, 0.02, _path_mat())
    lane = G._turf("mg_lane", "#8fe04f", 0.86)
    S.plane("lane", -4.2, -30, 4.2, 5.5, 0.05, lane)
    S.plane("lane_end", -9.5, -36, 9.5, -14, 0.055, lane)
    B = Batch("mg_rails")
    red, wh = mat("mg_red", "#ef4444", 0.5), mat("mg_white", "#ffffff", 0.5)
    for i in range(10):                                                        # candy-striped rails beside the lane
        for sx in (-1, 1):
            B.box((sx * 4.5, 4.5 - i * 2.0, 0.3), (0.6, 2.0, 0.6), red if i % 2 else wh)
    for i in range(3):
        for sx in (-1, 1):
            B.box((sx * (5.6 + 1.7 * i), -14.4, 0.3), (1.7, 0.6, 0.6), red if i % 2 else wh)
    B.box((0, 2.6, 0.09), (4.0, 3.0, 0.08), mat("mg_tee", "#2563eb", 0.8))
    for x in (7.0, 12.4):                                                      # the sign
        B.box((x, -9.0, 2.2), (0.45, 0.45, 4.4), mat("sg_post", "#8a5a34", 0.7))
    B.box((9.7, -9.0, 5.0), (7.2, 0.5, 4.3), mat("mg_sign", "#7c3aed", 0.5))
    B.box((9.7, -8.85, 5.0), (6.6, 0.4, 3.7), mat("mg_sign2", "#5b21b6", 0.5))
    B.build()
    K.text("HOLE 9", (9.7, -8.55, 5.8), 1.55, "#ffffff")
    K.text("PAR ???", (9.7, -8.55, 4.1), 1.4, "#ffe14d")
    # the park behind: a castle, a volcano, a loop, giant mushrooms
    P = Batch("mg_park")
    st, bl, ro = mat("mg_castle", "#cfd4ff", 0.8), mat("mg_blue", "#3b82f6", 0.6), mat("mg_roof", "#ff5fa8", 0.6)
    cx, cy = -24, -44
    P.box((cx, cy, 5), (16, 8, 10), st)
    for (dx, h) in ((-8, 14), (8, 14), (0, 18)):
        P.cone((cx + dx, cy, 0), 3.0, 3.0, h, st, 14)
        P.cone((cx + dx, cy, h), 3.9, 0.0, 6, ro, 14)
        P.box((cx + dx, cy + 3.0, h - 3), (1.2, 0.5, 2.0), bl)
    P.box((cx, cy + 4.1, 2.6), (4.4, 0.5, 5.2), mat("mg_gate", "#6b3f1d", 0.8))
    for i in range(6):                                                         # volcano with lava on top
        P.cone((26, -46, i * 3.0), 13 - i * 1.7, 11.3 - i * 1.7, 3.0, mat("mg_rock%d" % (i % 2), ("#8a5a44", "#7a4c3a")[i % 2], 0.95), 12)
    P.cone((26, -46, 18), 2.8, 2.2, 0.7, mat("mg_lava", "#ff7a1a", 0.4, 1.5), 12)
    for (a0, n) in ((60, 4), (95, 6), (125, 3)):                               # lava running down in steps
        for i in range(n):
            r_, a_ = 3.6 + i * 0.85, math.radians(a0)
            P.box((26 + r_ * math.cos(a_), -46 + r_ * math.sin(a_), 17.4 - i * 1.5), (1.5, 1.3, 1.7), mat("mg_lava", "#ff7a1a", 0.4, 1.5), a0 - 90)
    for (x, y, s, c) in ((-14, -24, 1.0, "#ef4444"), (-18.5, -20, 0.7, "#a855f7"), (17, -24, 0.9, "#ff8c2b"), (21, -19, 0.6, "#ef4444"), (-28, -20, 1.2, "#22c1c3")):
        P.cone((x, y, 0), 1.0 * s, 0.8 * s, 4.0 * s, mat("mg_stalk", "#fff4dc", 0.8), 12)
        cm = mat("mg_cap" + c, c, 0.5)
        for (r0, r1, z, h) in ((3.2, 3.0, 3.8, 0.8), (3.0, 2.2, 4.6, 0.9), (2.2, 0.6, 5.5, 0.7)):
            P.cone((x, y, z * s), r0 * s, r1 * s, h * s, cm, 14)
        for (dx, dz) in ((-1.3, 4.9), (0.9, 5.2), (0.0, 4.3)):
            P.box((x + dx * s, y + 2.75 * s, dz * s), (0.8 * s, 0.4 * s, 0.7 * s), wh)
    P.build()
    k = __import__("proplib").Kit("mg_loop")                                   # the loop-the-loop
    k.torus(5.2, 0.9, (5, -46, 6.2), "#facc15", rot=(90, 0, 14), seg=36)
    F = Batch("mg_flags")                                                      # bunting on poles
    cols = [mat("mg_fl%d" % i, c, 0.6) for i, c in enumerate(("#ef4444", "#facc15", "#22c55e", "#3b82f6", "#ff5fa8"))]
    for x0 in (-45, -15, 15):
        for i in range(12):
            u = (i + 0.5) / 12
            z = 11.5 - 9.0 * u * (1 - u)
            F.cone((x0 + 30 * u, -30, z - 1.3), 0.02, 0.75, 1.3, cols[i % 5], 4)
            F.box((x0 + 30 * u, -30, z), (2.55, 0.12, 0.12), wh)
    for x in (-45, -15, 15, 45):
        F.box((x, -30, 6), (0.5, 0.5, 12), wh)
    F.build()
    G._flowers(rng, [(-15, -9, 6), (19, -11, 6), (-30, -12, 7)])
    G._trees(rng, lambda x, y: abs(x) < 46 and -58 < y < 16)


def _arch(name, rx, rz, y0, y1, m, n=24, rows=14, wob=0.25, close=False, part=(0, 24)):
    """A soft ribbed tunnel over the floor."""
    V, F = [], []
    for j in range(rows + 1):
        u = j / rows
        q = math.sqrt(max(0.02, 1 - (u - 0.55) ** 2 / 0.2071)) if close and u > 0.55 else 1.0
        rib = 1 + 0.018 * math.sin(j * 2.6)
        for i in range(n + 1):
            a = math.pi * i / n
            V.append((rx * q * rib * math.cos(a), y0 + (y1 - y0) * u, rz * q * rib * math.sin(a) + wob * math.sin(i * 1.7 + j)))
    for j in range(rows):
        for i in range(*part):
            a = j * (n + 1) + i
            F.append((a, a + 1, a + n + 2, a + n + 1))
    me = bpy.data.meshes.new(name)
    me.from_pydata(V, [], F)
    for p in me.polygons:
        p.use_smooth = True
    me.materials.append(m)
    o = S._link(bpy.data.objects.new(name, me))
    o.visible_shadow = False
    return o


def croc_mouth(rng):
    """Inside the crocodile. Tongue under your feet, teeth all around, daylight behind (-y), the hole in front (0, 20)."""
    S.plane("outside", -900, -900, 900, 900, -3.0, G._turf("rough", "#5cc236", 0.62))
    flesh, gum = mat("cm_flesh", "#b8324f", 0.45, 0.10), mat("cm_gum", "#e0567a", 0.4, 0.10)
    side = {}
    for sx, part in ((1, (0, 8)), (0, (8, 16)), (-1, (16, 24))):              # the side the camera is behind is left out
        side[sx] = [_arch("cm_roof", 16.5, 19, -29, 34, flesh, close=True, part=part)]
    S.plane("cm_floor", -17, -29, 17, 36, -0.35, mat("cm_floor", "#8e1f3b", 0.35, 0.08))
    # the tongue: a long soft slab with bumps and a groove
    k = __import__("proplib").Kit("cm_tongue")
    k.box((17, 44, 1.6), (0, -5, -0.8), "#ff7597", bevel=0.7, rough=0.35, emit=0.06)
    k.sphere(8.4, (0, 16.5, -2.2), "#ff7597", scale=(1, 0.75, 0.27), rough=0.35, emit=0.06)
    for i in range(12):
        k.box((0.5, 3.0, 0.08), (0.25 * math.sin(i), -25 + i * 3.4, 0.02), "#ee5a80", bevel=0.03, rough=0.4)
    for i in range(60):
        x, y = rng.uniform(-7.8, 7.8), rng.uniform(-25, 14)
        if abs(x) > 1.2:
            k.sphere(rng.uniform(0.25, 0.5), (x, y, 0.0), "#ff8fab", scale=(1, 1, 0.35), rough=0.35)
    # teeth: lower rows at the sides, upper rows hanging down, the lower front teeth with a gap in the middle
    en = mat("cm_enamel", "#fffdf0", 0.25, 0.10)
    for sx in (-1, 1):
        T = Batch("cm_teeth")
        T.box((sx * 14.0, -6, 0.5), (4.6, 46, 2.4), gum)
        T.box((sx * 14.6, -6, 13.4), (4.6, 46, 2.6), gum)
        for i in range(9):
            y = -25 + i * 4.7
            T.cone((sx * 13.2, y, 1.6), 1.8, 0.35, 5.0, en, 12)
            T.cone((sx * 13.8, y + 2.3, 8.0), 0.35, 1.8, 5.0, en, 12)
        side[sx] += T.build(shadows=False)
        S.cutaway(side[sx], (sx * 13.0, 0, 10.0), (-sx * 0.92, 0, -0.39))
    S.cutaway(side[0], (0, 0, 17.0), (0, 0, -1))
    T = Batch("cm_teeth")
    T.box((0, -27.5, 0.2), (28, 3, 2.0), gum)
    for i in range(7):
        if i != 3:
            T.cone((-11.4 + i * 3.8, -27.5, 1.1), 1.7, 0.3, 4.6, en, 12)
    T.build(shadows=False)
    # the hole down the throat: lights shine up from Tiny Town
    k.cyl(5.2, 0.35, (0, 20, 0.42), "#c02c50", sides=32, rough=0.4)
    k.cyl(4.3, 0.3, (0, 20, 0.5), "#160408", sides=32, bevel=0, rough=0.9)
    k.torus(4.5, 0.55, (0, 20, 0.55), "#ff7597", rough=0.35)
    k.sphere(1.7, (0, 27, 10.5), "#ff5c84", scale=(0.8, 0.8, 1.6), rough=0.3)                   # the dangly thing
    k.cyl(0.6, 4.5, (0, 27, 14.5), "#e0476e", sides=14, rough=0.3)
    # the very old sandwich
    s = __import__("proplib").Kit("cm_sandwich")
    s.root.location, s.root.rotation_euler = (-9.4, -5, 0.3), (math.radians(6), math.radians(10), math.radians(24))
    s.box((6.4, 5.6, 1.1), (0, 0, 0.6), "#c9a25e", bevel=0.35, rough=0.9)
    s.box((6.8, 6.0, 0.35), (0, 0, 1.35), "#6f9e2f", bevel=0.15, rough=0.8)
    s.box((6.2, 5.4, 0.45), (0, 0, 1.75), "#ff9db5", bevel=0.15, rough=0.6)
    s.box((6.6, 5.8, 0.25), (0, 0.1, 2.1), "#ffd23f", bevel=0.1, rough=0.5)
    s.box((6.4, 5.6, 1.1), (0.2, 0, 2.8), "#c9a25e", rot=(0, 0, 5), bevel=0.35, rough=0.9)
    for i in range(14):
        s.sphere(rng.uniform(0.25, 0.6), (rng.uniform(-2.9, 2.9), rng.uniform(-2.4, 2.8), 3.3), "#4f9e6a", scale=(1, 1, 0.3), rough=0.95)
    s.box((0.8, 0.12, 0.5), (3.3, 2.5, 3.6), "#ffffff", bevel=0.03)
    K.area_light((0, -4, 14), (16, 30), 1500.0, "#ffd9d0", shadow=False)
    K.area_light((0, 20, 1.2), (6, 6), 900.0, "#ffd27a", shadow=False, rot=(math.pi, 0, 0))


def _ball_house(P, x, y, r, door="#ef4444", yaw=0.0):
    """A golf ball with a door, two windows and a chimney."""
    k = __import__("proplib").Kit("ball_house")
    k.root.location, k.root.rotation_euler = (x, y, 0), (0, 0, math.radians(yaw))
    k.sphere(r, (0, 0, r * 0.88), "#ffffff", rough=0.35)
    for i in range(90):
        th, ph = math.acos(1 - 2 * (i + 0.5) / 90), math.pi * (1 + 5 ** 0.5) * i
        d = (math.sin(th) * math.cos(ph), math.sin(th) * math.sin(ph), math.cos(th))
        if d[2] > -0.6 and not (d[1] > 0.7 and d[2] < 0.45):
            k.sphere(r * 0.12, tuple(0.895 * r * c + (r * 0.88 if j == 2 else 0) for j, c in enumerate(d)), "#cdd5e2", rough=0.6)
    k.box((r * 0.5, 0.5, r * 0.86), (0, r * 0.93, r * 0.43), door, bevel=0.12)
    k.box((r * 0.62, 0.4, r * 0.98), (0, r * 0.88, r * 0.45), "#fff4dc", bevel=0.12)
    k.sphere(r * 0.04, (r * 0.15, r * 0.93 + 0.32, r * 0.42), "#ffd23f")
    for sx in (-1, 1):
        k.box((r * 0.32, 0.4, r * 0.32), (sx * r * 0.52, r * 0.80, r * 0.98), "#8a5a34", rot=(0, 0, -sx * 28), bevel=0.06)
        k.box((r * 0.24, 0.5, r * 0.24), (sx * r * 0.525, r * 0.81, r * 0.98), "#ffe08a", rot=(0, 0, -sx * 28), bevel=0.02, emit=1.1)
    k.box((r * 0.26, r * 0.26, r * 0.6), (r * 0.45, -0.1, r * 1.8), "#c4503f", bevel=0.08)
    return k


def tiny_town(rng):
    """The bottom of hole nine: a whole town made of things people lost on the course. The street runs along x."""
    soil = S._noise_mat("tt_soil", "#8a6242", "#7a5436", scale=14.0, rough=0.95, speck="#5b3c25", bump=0.2)
    S.plane("tt_floor", -120, -120, 120, 120, 0.0, soil)
    S.plane("tt_street", -110, -5.5, 110, 40, 0.03, G._turf("tt_felt", "#7fd04a", 0.85))
    S.plane("tt_lane", -5, -60, 5, -5.5, 0.035, G._turf("tt_felt", "#7fd04a", 0.85))
    # the walls of the hole, open at the top
    n, V, F = 40, [], []
    rows = ((72, -1), (70, 14), (73, 30), (69, 48), (72, 66), (66, 84))
    for (r, z) in rows:
        for i in range(n):
            a = 2 * math.pi * i / n
            q = r + 2.6 * math.sin(i * 2.3 + z)
            V.append((q * math.cos(a), q * math.sin(a), z))
    for j in range(len(rows) - 1):
        for i in range(n):
            i2 = (i + 1) % n
            F.append((j * n + i, j * n + i2, (j + 1) * n + i2, (j + 1) * n + i))
    me = bpy.data.meshes.new("tt_wall")
    me.from_pydata(V, [], F)
    me.materials.append(S._noise_mat("tt_earth", "#6e4a30", "#5c3b25", scale=9.0, rough=0.95, speck="#8f6a48", bump=0.25))
    S._link(bpy.data.objects.new("tt_wall", me)).visible_shadow = False
    W = Batch("tt_stones")
    for i in range(70):
        a, z = rng.uniform(0, 6.283), rng.uniform(3, 70)
        W.cone((69.5 * math.cos(a), 69.5 * math.sin(a), z), 2.6, 1.0, rng.uniform(1.5, 3.5), mat("tt_st%d" % (i % 2), ("#a88763", "#4d3020")[i % 2], 0.95), 6)
    W.build(shadows=False)
    # houses along the street (all behind the actors)
    _ball_house(None, -13, -13.5, 5.6, "#ef4444", -10)
    _ball_house(None, 26, -15, 5.0, "#2563eb", 8)
    _ball_house(None, -39, -17, 6.4, "#7c3aed", -14)
    _ball_house(None, 13, -36, 5.6, "#ff8c2b", 6)
    _ball_house(None, -23, -38, 6.0, "#22c55e", -6)
    lib = __import__("proplib")
    c = lib.build("cupcake")
    c.location, c.scale, c.rotation_euler = (13, -12.5, 0), (3.1,) * 3, (0, 0, math.radians(6))
    H = Batch("tt_houses")
    glow, wd = mat("tt_glow", "#ffe08a", 0.5, 1.1), mat("tt_wood", "#8a5a34", 0.7)
    x, y = -26.5, -14.5                                                        # a milk carton
    H.box((x, y, 6.0), (7.5, 7.5, 12), mat("tt_milk", "#f8fafc", 0.6))
    H.box((x, y + 0.02, 3.4), (7.6, 7.6, 2.4), mat("tt_milk2", "#38bdf8", 0.6))
    for i in range(5):
        H.box((x, y, 12.4 + i * 0.8), (7.6, 7.5 - i * 1.6, 0.82), mat("tt_milk", "#f8fafc", 0.6))
    H.box((x, y, 16.9), (7.6, 0.6, 1.8), mat("tt_milk2", "#38bdf8", 0.6))
    H.box((x, y + 3.9, 2.2), (2.4, 0.3, 4.4), wd)
    H.box((x - 1.9, y + 3.9, 8.6), (1.7, 0.3, 1.9), glow)
    H.box((x + 1.9, y + 3.9, 8.6), (1.7, 0.3, 1.9), glow)
    x, y = 41, -17                                                             # a lunchbox, shut
    H.box((x, y, 5), (14, 7.5, 10), mat("tt_lunch", "#ff5fa8", 0.45))
    H.box((x, y, 6.6), (14.3, 7.8, 0.6), mat("tt_lunch2", "#b83280", 0.45))
    H.box((x, y, 11.4), (5, 0.8, 0.8), mat("tt_lunch2", "#b83280", 0.45))
    for dx in (-2.1, 2.1):
        H.box((x + dx, y, 10.7), (0.8, 0.8, 1.6), mat("tt_lunch2", "#b83280", 0.45))
    H.box((x, y + 3.9, 2.4), (2.6, 0.3, 4.8), wd)
    for dx in (-4.5, 4.5):
        H.box((x + dx, y + 3.9, 3.6), (2.2, 0.3, 2.2), glow)
    for i in range(16):                                                        # pencil fence
        fx = -52 + i * 1.15
        H.cone((fx, -9.2, 0), 0.42, 0.42, 2.6, mat("tt_pen%d" % (i % 3), ("#facc15", "#ef4444", "#22c55e")[i % 3], 0.5), 6)
        H.cone((fx, -9.2, 2.6), 0.42, 0.05, 0.9, mat("tt_tip", "#f3d3a2", 0.7), 6)
    H.build()
    # King Putt's castle at the end of the lane: golf cups for towers, a crown on top
    C = Batch("tt_castle")
    g, g2, wall = mat("tt_gold", "#ffc81e", 0.3), mat("tt_gold2", "#e0a106", 0.35), mat("tt_cwall", "#e9ddff", 0.7)
    cy = -58
    C.box((0, cy, 7), (22, 8, 14), wall)
    for i in range(6):
        C.box((-10 + i * 4, cy + 3.5, 15), (2.2, 1.4, 2.2), wall)
    for (dx, r, h) in ((-12.5, 4.2, 20), (12.5, 4.2, 20), (0, 5.2, 28)):
        C.cone((dx, cy, 0), r, r * 0.86, h, wall, 16)
        C.cone((dx, cy, h), r * 1.1, r * 1.25, 1.4, g2, 16)
        for i in range(7):
            a = 2 * math.pi * i / 7
            C.cone((dx + r * 1.05 * math.cos(a), cy + r * 1.05 * math.sin(a), h + 1.2), r * 0.42, 0.05, r * 0.95, g, 6)
        C.box((dx, cy + r * 0.92, h * 0.7), (1.5, 0.8, 2.8), glow)
    C.box((0, cy + 5.4, 3.8), (5.6, 0.6, 7.6), wd)
    C.build()
    # lamp posts (golf tees with a glowing ball) and strings of lights over the street
    L = Batch("tt_lamps")
    peg, bulb = mat("tt_peg", "#ff5d5d", 0.5), mat("tt_bulb", "#fff0b0", 0.3, 2.2)
    for x in (-33, -5.8, 5.8, 20, 34, -46):
        L.cone((x, -7.6, 0), 0.22, 0.34, 7.4, peg, 10)
        L.cone((x, -7.6, 7.4), 0.4, 1.2, 1.1, peg, 14)
        G_ = lib.Kit("tt_lampball")
        G_.sphere(0.95, (x, -7.6, 9.1), "#fff0b0", emit=2.0)
    for (y, x0) in ((-8.2, -46), (-8.2, -20), (-8.2, 6), (-26, -13)):
        for i in range(13):
            u = (i + 0.5) / 13
            z = 17.5 - 14.0 * u * (1 - u)
            L.box((x0 + 26 * u, y, z), (2.05, 0.09, 0.09), mat("tt_wire", "#2b1a12", 0.9))
            L.cone((x0 + 26 * u, y, z - 0.75), 0.28, 0.28, 0.6, (bulb, mat("tt_b2", "#ff9db5", 0.3, 1.8), mat("tt_b3", "#8fdcff", 0.3, 1.8))[i % 3], 8)
    for x in (-4.6, 4.6):                                                      # the town sign: a scorecard on two pencils
        L.cone((x, -10.5, 0), 0.4, 0.4, 13.2, mat("tt_pen0", "#facc15", 0.5), 6)
        L.cone((x, -10.5, 13.2), 0.4, 0.05, 1.0, mat("tt_tip", "#f3d3a2", 0.7), 6)
    L.box((0, -10.4, 11.0), (10.4, 0.4, 3.9), mat("tt_paper", "#fffbe8", 0.8))
    L.build()
    K.text("TINY TOWN", (0, -10.1, 11.7), 1.6, "#1f7a4c")
    K.text("NOBODY LEAVES", (0, -10.1, 10.0), 0.95, "#e11d48")
    # light falling down the hole
    K.area_light((0, 4, 60), (40, 40), 26000.0, "#fff1c8", shadow=False)


def creature(k, style, arg):
    o = [a for a in arg.split(":") if a]
    croc(k, next((a for a in o if a in ("shut", "half", "open", "wide")), "open"),
         next((a for a in o if a in ("laugh", "sneeze", "mad", "tickle")), ""), "notooth" not in o, "notongue" not in o)


PROPS = dict(lunchbox=lunchbox, cupcake=cupcake, croc_tooth=croc_tooth, mouth_teeth=mouth_teeth)
