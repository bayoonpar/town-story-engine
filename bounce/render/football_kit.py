"""Football kit for the series "Sent Off": the town pitch, the lost stadium, a garden, the white nowhere, cards, a cat.

Sets (actors around the origin, camera on +y):
  foot_pitch   match day. Goal centred at (0, -20), penalty spot (0, -8), the stand with the crowd and the broken clock behind it
               (clock face at (0, -29.4, 20)). Bench seats at (15|18|21, -23.4): "sit" on "bench1|bench2|bench3". Nan's place: (-17, -23.4).
  foot_empty   the same at sunset, everybody gone.
  foot_garden  a front garden: house, path, picket fence (y -7), hedge, gnome, flower beds.
  foot_lost    the lost stadium: a huge foggy bowl full of everybody who ever vanished.
  foot_gate    the same bowl with the broken clock where the sign was: for the golden gate and the penalties (props gate_frame, goal_net).
  foot_white   nothing but white (the moment after a red card).
Creature "cat[:mad|:sing|:happy]" (scale 0.9). Props: red_card, yellow_card, gold_whistle (hand); giant_red_card, giant_yellow_card,
red_puff (somebody vanishes: grow it with the path's scale), nan_scarf, ref_hat, music_note, shout_ring, cobweb, fans, fans2 (blocks of singing
fans: bob them with a path).
"""
import math
import random

import bpy

import golf_kit as G
import sets as S
import sets_school as K
from sets import Batch, mat

RED, YEL, PURPLE, GOLD = "#ff1f2e", "#ffd400", "#7c3aed", "#ffc21a"
CLOTH = ("#7c3aed", "#ffd21f", "#7c3aed", "#ff7a1a", "#f8fafc", "#38bdf8", "#22c55e", "#ff5fa8", "#ef4444")
SKIN = ("#f5cdb0", "#a0704b", "#6b4430", "#eab892", "#ffd9b8")
HAIR = ("#3a2416", "#111318", "#d9925a", "#e8c25a", "#b8bfca", "#7a2f1d")


# ------------------------------------------------------------------ the crowd (one mesh per colour: hundreds of people are cheap)

def _fan(B, x, y, z, rng, up=None, tone="day", face=True, scarf=0.25):
    """A little blocky fan, feet at z, looking at +y."""
    q = lambda n, c: mat("fan_%s_%s" % (n, c), c, 0.75)  # noqa: E731
    cl, sk, ha = q("c", rng.choice(CLOTH)), q("s", rng.choice(SKIN)), q("h", rng.choice(HAIR))
    ink = mat("fan_ink", "#16181f", 0.6)
    up = rng.random() < 0.4 if up is None else up
    B.box((x, y, z + 0.6), (1.35, 0.7, 1.2), q("p", rng.choice(("#334155", "#1f2937", "#475569", "#8a5a34"))))
    B.box((x, y, z + 2.0), (1.45, 0.75, 1.7), cl)
    B.box((x, y, z + 3.4), (1.02, 0.95, 1.05), sk)
    B.box((x, y - 0.05, z + 3.98), (1.12, 1.05, 0.3), ha)
    B.box((x, y - 0.42, z + 3.55), (1.12, 0.35, 0.9), ha)
    for sx in (-1, 1):
        if up:
            B.box((x + sx * 1.02, y, z + 3.3), (0.5, 0.55, 1.5), cl)
            B.box((x + sx * 1.02, y, z + 4.25), (0.48, 0.5, 0.45), sk)
        else:
            B.box((x + sx * 1.0, y, z + 2.05), (0.5, 0.6, 1.6), cl)
        if face:
            B.box((x + sx * 0.22, y + 0.49, z + 3.5), (0.12, 0.05, 0.24), ink)
    if face:
        B.box((x, y + 0.49, z + 3.16), (0.3, 0.05, 0.22 if up else 0.09), ink)
    if rng.random() < scarf:
        for i in range(4):
            B.box((x - 0.6 + 0.4 * i, y + 0.42, z + 2.78), (0.4, 0.2, 0.34), q("c", (PURPLE, "#ffd21f")[i % 2]))


def _fans(k, seed, cols=5, rows=2):
    rng, B = random.Random(seed), Batch(k.name)
    for r in range(rows):
        for c in range(cols):
            _fan(B, (c - (cols - 1) / 2) * 2.5 + rng.uniform(-0.2, 0.2), -r * 2.3, r * 1.1, rng, up=True, scarf=0.4)
        if r:
            B.box((0, -r * 2.3, r * 0.55 - 0.02), (cols * 2.5 + 0.6, 2.2, r * 1.1), mat("fan_step", "#8b93a7", 0.9))
    for o in B.build():
        o.parent = k.root


def fans(k):
    _fans(k, 5)


def fans2(k):
    _fans(k, 23)


# ------------------------------------------------------------------ props

def _card(k, c, dark):
    k.box((1.3, 0.12, 1.8), (0, 0, 0.9), c, bevel=0.05, rough=0.35, emit=0.45)
    k.box((1.34, 0.09, 1.84), (0, 0, 0.9), dark, bevel=0.05, rough=0.5)


def _big_card(k, c, dark):
    k.box((5.4, 0.62, 7.8), (0, 0, 3.9), c, bevel=0.22, rough=0.3, emit=0.3)
    k.box((5.52, 0.46, 7.92), (0, 0, 3.9), dark, bevel=0.2, rough=0.5)


def gold_whistle(k):
    k.cyl(0.34, 0.42, (0, 0, 0.36), GOLD, rot=(0, 90, 0), rough=0.22)
    k.box((0.36, 0.72, 0.24), (0, -0.5, 0.56), GOLD, bevel=0.05, rough=0.22)               # the mouthpiece points at the face
    k.box((0.24, 0.16, 0.06), (0, -0.14, 0.7), "#6b4a00", bevel=0.01)
    k.torus(0.13, 0.04, (0, 0.44, 0.36), "#e0a106", rot=(0, 90, 0), seg=14, ring=6)


def red_puff(k, cols=(RED, "#ff6b72", "#ffffff"), card=RED):
    """The cloud somebody leaves behind: red and white puffs with little cards flying out."""
    rng = random.Random(9)
    for i in range(26):
        a, h = i * 2.4, 0.5 + 4.6 * (i / 26)
        r = 1.0 + 0.9 * math.sin(math.pi * i / 26)
        k.sphere(rng.uniform(0.6, 1.05), (r * math.cos(a), 0.7 * r * math.sin(a), h), cols[i % 3], rough=0.9, emit=0.35)
    for i in range(9):
        a = 0.7 * i
        k.box((0.42, 0.06, 0.6), (3.0 * math.cos(a), 0.6, 2.8 + 2.7 * math.sin(a)), card, rot=(0, 40 * i, 20), bevel=0.02, emit=0.4)


def nan_scarf(k):
    """The scarf in a heap on the grass, purple and yellow, ends with a fringe."""
    pts = [(-2.3, 0.5, 0.18), (-1.5, 0.95, 0.2), (-0.7, 0.55, 0.3), (-0.2, -0.25, 0.45), (0.45, -0.5, 0.62), (0.95, 0.0, 0.7), (0.55, 0.55, 0.62),
           (-0.15, 0.5, 0.66), (-0.5, -0.05, 0.8), (0.1, -0.4, 0.9), (0.8, -0.1, 0.72), (1.45, 0.45, 0.35), (2.1, 0.85, 0.2), (2.8, 0.55, 0.18)]
    n = 0
    for (x0, y0, z0), (x1, y1, z1) in zip(pts, pts[1:]):
        for j in range(2):
            u = (j + 0.5) / 2
            k.box((math.hypot(x1 - x0, y1 - y0) / 2 + 0.16, 0.78, 0.26), (x0 + (x1 - x0) * u, y0 + (y1 - y0) * u, z0 + (z1 - z0) * u),
                  (PURPLE, "#ffd21f")[n % 2], rot=(0, 0, math.degrees(math.atan2(y1 - y0, x1 - x0))), bevel=0.09, rough=0.95)
            n += 1
    for (x, y, d) in ((-2.6, 0.35, -1), (3.1, 0.42, 1)):
        for j in range(5):
            k.box((0.45, 0.08, 0.1), (x + 0.1 * d, y - 0.26 + 0.14 * j, 0.14), "#ffffff", bevel=0.02)


def ref_hat(k):
    """The Referee's bowler hat, the size he wears (his head is about 1.5 wide)."""
    k.sphere(0.97, (0, 0, 0.32), "#1d2027", scale=(1, 1, 0.98), rough=0.55)
    k.cyl(0.99, 0.34, (0, 0, 0.32), GOLD, sides=32, rough=0.3)
    k.cyl(1.42, 0.12, (0, 0, 0.12), "#1d2027", sides=36, rough=0.55)
    k.torus(1.4, 0.1, (0, 0, 0.16), "#2b2f3a", seg=36, rough=0.5)


def music_note(k):
    c = "#6d28d9"
    k.sphere(0.42, (-0.5, 0, 0.35), c, scale=(1.15, 0.6, 0.85), emit=0.1)
    k.sphere(0.42, (0.75, 0, 0.55), c, scale=(1.15, 0.6, 0.85), emit=0.1)
    for (x, z) in ((-0.08, 1.35), (1.17, 1.55)):
        k.box((0.15, 0.2, 2.0), (x, 0, z), c, bevel=0.03, emit=0.1)
    k.box((1.42, 0.22, 0.4), (0.55, 0, 2.4), c, rot=(0, -9, 0), bevel=0.05, emit=0.1)


def shout_ring(k):
    """A ring of sound: grow it with the path's scale value."""
    k.torus(1.0, 0.07, (0, 0, 0), "#ffe14d", rot=(90, 0, 0), seg=40, ring=8, emit=0.9)


def football(k):
    """A match ball, centre at the origin (so it can spin)."""
    k.sphere(0.72, (0, 0, 0), "#ffffff", rough=0.35)
    g = (1 + 5 ** 0.5) / 2
    for v in [(0, a, b * g) for a in (-1, 1) for b in (-1, 1)] + [(a, b * g, 0) for a in (-1, 1) for b in (-1, 1)] + [(b * g, 0, a) for a in (-1, 1) for b in (-1, 1)]:
        n = math.sqrt(1 + g * g)
        k.sphere(0.235, tuple(0.55 * c / n for c in v), "#15171d", rough=0.35)


def _face_ball(k, who, mood):
    """A football that used to be somebody: the face looks at +y. Origin at its centre, radius 0.72."""
    football(k)
    k.sphere(0.7, (0, 0.09, 0), "#ffffff", rough=0.4)                               # a clean white patch for the face
    ink = "#15171d"
    for sx in (-1, 1):
        if mood == "joy":
            for q in (-1, 1):
                k.box((0.17, 0.08, 0.06), (sx * 0.27 + q * 0.06, 0.73, 0.17), ink, rot=(0, q * 40, 0), bevel=0.01)
        else:
            k.sphere(0.175, (sx * 0.26, 0.63, 0.16), "#ffffff", scale=(1, 0.75, 1.1), rough=0.2, emit=0.2)
            k.sphere(0.085, (sx * 0.26, 0.76, 0.16), ink, rough=0.2)
            k.torus(0.175, 0.02, (sx * 0.26, 0.69, 0.16), ink, rot=(90, 0, 0), seg=20, ring=6)
        if who == "nan":                                                          # her glasses and her two grey buns
            k.torus(0.225, 0.03, (sx * 0.27, 0.77, 0.15), GOLD, rot=(90, 0, 0), seg=22, ring=6, rough=0.2)
            k.sphere(0.25, (sx * 0.4, -0.05, 0.92), "#8f96a5", rough=0.8)
        else:
            k.box((0.27, 0.1, 0.07), (sx * 0.27, 0.68, 0.43), "#8a8f9c", rot=(0, sx * (-14 if mood == "sad" else 10), 0), bevel=0.02)
    if who == "nan":
        k.sphere(0.72, (0, -0.1, 0.13), "#a9afbb", scale=(1.03, 0.95, 0.98), rough=0.8)
        k.sphere(0.66, (0, 0.02, 0.36), "#a9afbb", scale=(1.0, 1.0, 0.8), rough=0.8)
        k.box((0.12, 0.05, 0.035), (0, 0.8, 0.17), GOLD, bevel=0)
        for sx in (-1, 1):
            k.sphere(0.12, (sx * 0.42, 0.58, -0.1), "#ff9db0", scale=(1, 0.5, 0.7), rough=0.8)
    if mood == "sad":
        k.box((0.3, 0.06, 0.06), (0, 0.75, -0.24), ink, bevel=0.02)
        for sx in (-1, 1):
            k.box((0.12, 0.06, 0.06), (sx * 0.18, 0.73, -0.28), ink, rot=(0, sx * 35, 0), bevel=0.02)
    else:
        k.sphere(0.24, (0, 0.62, -0.24), "#5d0a20", scale=(1.15, 0.6, 0.8 if mood == "joy" else 0.55), rough=0.6)
        k.box((0.36, 0.05, 0.08), (0, 0.76, -0.14), "#ffffff", bevel=0.02)


def gate_frame(k):
    """The golden gate: posts, arch and a sign. The two leaves are the prop gate_leaf (hinges at x -4.4 and 4.4)."""
    for sx in (-1, 1):
        k.box((1.5, 1.5, 11), (sx * 5.3, 0, 5.5), GOLD, bevel=0.12, rough=0.25, emit=0.15)
        k.box((2.0, 2.0, 0.7), (sx * 5.3, 0, 0.35), "#d99a00", bevel=0.1, rough=0.3)
        k.box((2.0, 2.0, 0.6), (sx * 5.3, 0, 10.9), "#d99a00", bevel=0.1, rough=0.3)
        k.sphere(0.85, (sx * 5.3, 0, 11.9), GOLD, rough=0.2, emit=0.2)
    k.box((12.6, 0.9, 2.3), (0, 0, 12.4), "#7c3aed", bevel=0.15, rough=0.4)
    k.box((13.0, 0.7, 2.7), (0, -0.05, 12.4), GOLD, bevel=0.15, rough=0.25)
    o = K.text("WAY HOME", (0, 0.52, 12.4), 1.5, "#ffffff", emit=1.0)
    o.parent = k.root


def gate_leaf(k):
    """One leaf of the golden gate, 4.4 wide, hinged at x 0. Turn it with a path yaw."""
    for z in (0.5, 5.0, 9.6):
        k.box((4.4, 0.35, 0.45), (2.2, 0, z), GOLD, bevel=0.05, rough=0.25, emit=0.15)
    for i in range(6):
        k.box((0.3, 0.3, 9.8), (0.25 + 0.78 * i, 0, 4.95), GOLD, bevel=0.05, rough=0.25, emit=0.15)
        k.cyl(0.24, 0.7, (0.25 + 0.78 * i, 0, 10.1), "#d99a00", r2=0.02, sides=8, bevel=0, rough=0.3)
    k.sphere(0.32, (4.0, 0.3, 4.6), "#7c3aed", rough=0.3)


def brick_wall(k):
    """What is behind the golden gate."""
    k.box((9.4, 0.8, 10.6), (0, 0, 5.3), "#e7d3c4", bevel=0.05, rough=0.9)
    for r in range(10):
        for c in range(6):
            x = -4.6 + 1.72 * c + (0.86 if r % 2 else 0)
            w = 1.6 if x < 3.9 else 0.8
            if x > 4.4:
                continue
            k.box((w, 0.3, 0.9), (x + (0 if w > 1 else -0.4), 0.4, 0.55 + 1.05 * r), ("#c2452d", "#b23a25", "#cf5238")[(r * 2 + c) % 3], bevel=0.05, rough=0.9)


def goal_net(k):
    """A goal that can stand anywhere: 12.8 wide, 6.8 high, the net behind it (-y)."""
    B = Batch(k.name)
    _goal(0.0, B=B)
    for o in B.build():
        o.parent = k.root


def chalk_line(k):
    """The offside line, 26 wide, freshly painted."""
    k.box((26, 0.75, 0.09), (0, 0, 0.05), "#ffffff", bevel=0.02, rough=0.7, emit=0.3)


def paint_roller(k):
    """The thing that paints lines (hold it, or push it)."""
    k.box((1.5, 1.5, 1.0), (0, 0, 0.9), "#ef4444", bevel=0.12, rough=0.4)
    k.cyl(0.42, 1.1, (0, 0.8, 0.42), "#ffffff", rot=(0, 90, 0), rough=0.6)
    for sx in (-1, 1):
        k.cyl(0.35, 0.2, (sx * 0.8, -0.5, 0.35), "#16181f", rot=(0, 90, 0), rough=0.6)
        k.box((0.13, 0.13, 3.0), (sx * 0.5, -1.3, 2.2), "#cbd5e1", rot=(35, 0, 0), bevel=0.02)
    k.box((1.3, 0.2, 0.2), (0, -2.1, 3.4), "#16181f", bevel=0.05)


def offside_chart(k):
    """Dave's chart: arrows everywhere."""
    for sx in (-1, 1):
        k.box((0.25, 0.25, 7.0), (sx * 2.0, -0.3, 3.4), "#8a5a34", rot=(0, sx * -5, 0), bevel=0.04)
    k.box((6.4, 0.25, 4.6), (0, 0, 4.6), "#8a5a34", bevel=0.08)
    k.box((6.0, 0.25, 4.2), (0, 0.06, 4.6), "#ffffff", bevel=0.03, rough=0.6, emit=0.1)
    rng = random.Random(4)
    for i in range(9):
        x, z = -2.3 + 0.58 * i + rng.uniform(-0.2, 0.2), 4.4 + rng.uniform(-1.4, 0.9)
        k.torus(0.24, 0.06, (x, 0.24, z), ("#ef4444", "#2563eb")[i % 2], rot=(90, 0, 0), seg=16, ring=6)
        k.box((1.1, 0.05, 0.1), (x + 0.3, 0.24, z + 0.42), "#16181f", rot=(0, rng.uniform(-60, 60), 0), bevel=0)
    k.box((0.1, 0.05, 3.4), (0.7, 0.24, 4.3), "#16a34a", bevel=0)
    o = K.text("OFFSIDE", (0, 0.24, 6.1), 0.75, "#7c3aed", emit=0.2)
    o.parent = k.root


def pit(k):
    """A round hole in the grass (for things; people get their own when they sink)."""
    k.cyl(2.3, 0.05, (0, 0, 0.05), "#0b0d14", rough=1.0)
    rng = random.Random(2)
    for i in range(15):
        a = 2 * math.pi * i / 15
        k.box((0.95, 0.6, 0.35), (2.35 * math.cos(a), 2.35 * math.sin(a), 0.1), ("#4a3524", "#5d4430", "#3f8f6e")[i % 3],
              rot=(rng.uniform(-20, 20), rng.uniform(-20, 20), math.degrees(a) + 90), bevel=0.06, rough=1.0)


def cobweb(k):
    w = "#f1f5f9"
    for i in range(6):
        a = math.radians(-8 + 21 * i)
        k.box((2.5, 0.03, 0.045), (1.25 * math.cos(a), 0, 1.25 * math.sin(a)), w, rot=(0, -math.degrees(a), 0), bevel=0, emit=0.3)
        if i < 5:
            for r in (0.7, 1.3, 1.9, 2.4):
                b, am = math.radians(21) / 2, a + math.radians(10.5)
                k.box((2 * r * math.sin(b), 0.03, 0.04), (r * math.cos(b) * 0.95 * math.cos(am), 0, r * math.cos(b) * 0.95 * math.sin(am)), w,
                      rot=(0, 90 - math.degrees(am), 0), bevel=0, emit=0.3)
    k.sphere(0.17, (1.15, 0.1, 0.35), "#16181f")
    k.box((0.02, 0.02, 0.9), (1.15, 0.1, 0.85), w, bevel=0)


def cat(k, mood=""):
    """A ginger cat sitting up, tail round its paws."""
    c, d, w = "#f59a3c", "#d9741c", "#fff4e4"
    k.sphere(1.0, (0, -0.35, 0.98), c, scale=(1.0, 1.05, 1.0), rough=0.8)
    k.sphere(0.8, (0, 0.18, 1.6), c, scale=(0.92, 0.9, 1.15), rough=0.8)
    k.sphere(0.56, (0, 0.62, 1.45), w, scale=(0.9, 0.7, 1.25), rough=0.8)
    for sx in (-1, 1):
        k.box((0.42, 0.46, 1.25), (sx * 0.36, 0.72, 0.66), c, bevel=0.16, rough=0.8)
        k.box((0.5, 0.66, 0.3), (sx * 0.36, 0.86, 0.15), w, bevel=0.12, rough=0.8)
        k.cyl(0.44, 0.78, (sx * 0.58, 0.34, 3.58), c, r2=0.04, rot=(0, sx * 14, 0), sides=4, bevel=0, rough=0.8)
        k.cyl(0.24, 0.5, (sx * 0.58, 0.52, 3.52), "#ffb3c1", r2=0.03, rot=(0, sx * 14, 0), sides=4, bevel=0, rough=0.8)
        for j in (-1, 0, 1):
            k.box((0.72, 0.03, 0.04), (sx * 0.95, 1.12, 2.42 + 0.13 * j), "#ffffff", rot=(0, sx * -9 * j, 0), bevel=0)
        if mood in ("sing", "happy"):                                             # eyes shut, blissful
            for q in (-1, 1):
                k.box((0.26, 0.08, 0.09), (sx * 0.4 + q * 0.1, 1.17, 2.88), "#1b1206", rot=(0, q * 38, 0), bevel=0.02)
        else:
            k.sphere(0.27, (sx * 0.4, 0.98, 2.85), "#b8f04a", scale=(1, 0.6, 1.1), rough=0.2, emit=0.25)
            k.sphere(0.15, (sx * 0.4, 1.12, 2.85), "#111111", scale=(0.6, 0.5, 1.3), rough=0.2)
        if mood == "mad":
            k.box((0.62, 0.16, 0.16), (sx * 0.42, 1.12, 3.13), d, rot=(0, sx * -24, 0), bevel=0.05)
    k.sphere(1.02, (0, 0.2, 2.72), c, scale=(1.08, 0.92, 0.9), rough=0.8)
    k.sphere(0.42, (0, 0.98, 2.42), w, scale=(1.15, 0.6, 0.8), rough=0.8)
    k.sphere(0.12, (0, 1.24, 2.6), "#ff7d93", scale=(1.2, 0.7, 0.8), rough=0.4)
    if mood == "sing":
        k.sphere(0.25, (0, 1.17, 2.22), "#5d0a20", scale=(0.9, 0.5, 1.15), rough=0.6)
    else:
        for q in (-1, 1):
            k.box((0.2, 0.06, 0.06), (q * 0.09, 1.23, 2.38), "#5b2c12", rot=(0, q * (24 if mood != "mad" else -24), 0), bevel=0.01)
    for j in range(3):                                                             # stripes
        k.box((0.16, 0.5, 0.1), ((j - 1) * 0.27, 0.72, 3.42 - 0.05 * abs(j - 1)), d, rot=(-36, 0, 0), bevel=0.03, rough=0.8)
        k.box((0.9 - 0.15 * j, 0.3, 0.14), (0, -1.28 + 0.12 * j, 0.95 + 0.42 * j), d, rot=(20, 0, 0), bevel=0.05, rough=0.8)
    for i in range(8):                                                             # the tail
        a = math.radians(-100 + 24 * i)
        k.sphere(0.27 if i < 7 else 0.31, (1.15 * math.cos(a), -0.25 + 1.2 * math.sin(a), 0.28), c if i % 3 else d, rough=0.8)
    k.torus(0.66, 0.09, (0, 0.32, 2.02), PURPLE, rot=(12, 0, 0), rough=0.5)
    k.sphere(0.16, (0, 1.02, 1.86), GOLD, rough=0.2)


# ------------------------------------------------------------------ the town pitch

def _line(B, x0, y0, x1, y1, w=0.34):
    B.box(((x0 + x1) / 2, (y0 + y1) / 2, 0.03), (abs(x1 - x0) + w, abs(y1 - y0) + w, 0.05), mat("fp_line", "#ffffff", 0.7, 0.15))


def _markings(B, y0=-20.0):
    _line(B, -60, y0, 60, y0)
    for (w, d) in ((14.0, 15.0), (8.0, 6.0)):
        _line(B, -w, y0, -w, y0 + d)
        _line(B, w, y0, w, y0 + d)
        _line(B, -w, y0 + d, w, y0 + d)
    B.cone((0, y0 + 10.5, 0.02), 0.4, 0.4, 0.05, mat("fp_line", "#ffffff", 0.7, 0.15), 16)
    for i in range(12):
        a = math.radians(33 + 114 * i / 11)
        B.box((8 * math.cos(a), y0 + 10.5 + 8 * math.sin(a), 0.03), (1.5, 0.34, 0.05), mat("fp_line", "#ffffff", 0.7, 0.15), math.degrees(a) + 90)


def _goal(y=-20.0, w=6.4, h=6.8, B=None):
    own = B is None
    B, wh = B or Batch("fp_goal"), mat("fp_post", "#ffffff", 0.35, 0.1)
    for sx in (-1, 1):
        B.box((sx * w, y, h / 2), (0.42, 0.42, h), wh)
        B.box((sx * w, y - 3.0, 1.7), (0.18, 0.18, 3.4), wh)
        B.box((sx * w, y - 1.5, 0.1), (0.18, 3.0, 0.18), wh)
    B.box((0, y, h), (2 * w + 0.42, 0.42, 0.42), wh)
    net = mat("fp_net", "#e8eef8", 0.8)
    for i in range(int(2 * w / 0.8) + 1):
        x = -w + i * 0.8
        for (yy, z0, z1) in ((y - 3.0, 0, 3.4),):
            B.box((x, yy, (z0 + z1) / 2), (0.05, 0.05, z1 - z0), net)
        for j in range(6):                                                         # the slope of the net, in steps
            u = (j + 0.5) / 6
            B.box((x, y - 3.0 * u, h - (h - 3.4) * u), (0.05, 0.55, 0.05), net)
    for j in range(5):
        B.box((0, y - 3.0, j * 0.8 + 0.1), (2 * w, 0.05, 0.05), net)
    for j in range(6):
        u = j / 6
        B.box((0, y - 3.0 * u, h - (h - 3.4) * u), (2 * w, 0.05, 0.05), net)
    if own:
        B.build()


def _stand(rng, rows=11, half=50, y0=-29.0, crowd=True, clock=True):
    B, F = Batch("fp_stand"), Batch("fp_fans")
    st, st2, wall = mat("fp_step", "#aab4c8", 0.9), mat("fp_step2", "#98a3ba", 0.9), mat("fp_wall", "#5b3aa6", 0.7)
    seat = (mat("fp_seat", "#7c3aed", 0.6), mat("fp_seat2", "#ffd21f", 0.6))
    B.box((0, y0 + 1.6, 1.3), (2 * half, 0.5, 2.6), wall)
    for r in range(rows):
        y, z = y0 - r * 1.9, 1.6 + r * 1.25
        B.box((0, y, z / 2), (2 * half, 1.9, z), st if r % 2 else st2)
        n = int(2 * half / 2.55)
        for c in range(n):
            x = -half + 1.4 + c * 2.55
            if 23.2 < abs(x) < 25.6:                          # the stairs
                B.box((x, y, z + 0.03), (2.4, 1.9, 0.06), mat("fp_stair", "#ffe9a0", 0.9))
                continue
            if crowd and rng.random() < 0.93:
                _fan(F, x + rng.uniform(-0.25, 0.25), y + 0.1, z - 0.1, rng, face=r < 7)
            else:
                B.box((x, y - 0.3, z + 0.75), (1.7, 0.3, 1.3), seat[(r + c // 6) % 2])
                B.box((x, y + 0.2, z + 0.35), (1.7, 1.0, 0.25), seat[(r + c // 6) % 2])
    top = 1.6 + rows * 1.25
    yb = y0 - rows * 1.9
    B.box((0, yb - 0.5, (top + 9) / 2), (2 * half, 1.0, top + 9), wall)
    B.box((0, (y0 + yb) / 2 - 1, top + 9.3), (2 * half + 4, y0 - yb + 6, 1.0), mat("fp_roof", "#e8ecf6", 0.6))
    B.box((0, y0 + 0.9, top + 9.3), (2 * half + 4, 0.8, 2.0), mat("fp_roof2", "#7c3aed", 0.6))
    for x in (-42, -26, 26, 42):
        B.box((x, y0 - 0.6, (top + 9) / 2), (0.6, 0.6, top + 9), mat("fp_post2", "#dfe5f2", 0.5))
    B.build()
    F.build(shadows=False)
    if clock:
        _clock(0, y0 - 0.4, 19.6)


def _clock(x, y, z):
    """The broken match clock."""
    k = __import__("proplib").Kit("fp_clock")
    k.root.location, k.root.rotation_euler = (x, y, z), (0, math.radians(-3.5), 0)
    k.box((19.5, 1.2, 8.6), (0, 0, 0), "#11141c", bevel=0.35, rough=0.4)
    k.box((20.3, 0.9, 9.4), (0, -0.2, 0), "#ffd21f", bevel=0.4, rough=0.5)
    for t, zz, s, c in (("90 + 9,412", -0.9, 3.5, "#ff9a1f"), ("TIME", 2.85, 1.35, "#ffffff")):
        o = K.text(t, (0, 0.66, zz), s, c, emit=1.5 if s > 2 else 0.8)
        o.parent = k.root
    for (dx, dz, L, r) in ((7.6, 2.7, 3.2, 38), (8.4, 1.5, 1.9, -25), (6.6, 1.5, 1.6, 75)):     # a crack
        k.box((L, 0.1, 0.12), (dx, 0.64, dz), "#cbd5e1", rot=(0, r, 0), bevel=0)
    for sx in (-7, 7):
        k.box((0.4, 0.4, 6), (sx, -0.2, 6.6), "#cbd5e1", bevel=0.05)
    k.box((0.12, 0.12, 2.0), (-8.6, 0.5, -5.3), "#111318", rot=(0, 14, 0), bevel=0)               # a loose wire


def _boards():
    B = Batch("fp_boards")
    names = ("PIES", "SOCKS", "TOWN BAKERY", "GO TOWN!", "HOT SOUP", "MORE PIES", "TOWN BAKERY", "SOCKS")
    cols = ("#ef4444", "#2563eb", "#ff7a1a", "#7c3aed", "#0f9d6b", "#e11d74", "#ff7a1a", "#2563eb")
    for i, (n, c) in enumerate(zip(names, cols)):
        x = -42 + i * 12
        B.box((x, -26.6, 1.15), (11.8, 0.4, 2.3), mat("fp_ad" + c, c, 0.5))
        K.text(n, (x, -26.36, 1.12), 1.45, "#ffffff")
    B.build()


def _bench():
    B = Batch("fp_bench")
    wood, met, roof = mat("fp_wood", "#c98a4b", 0.7), mat("fp_met", "#e2e8f0", 0.4), mat("fp_dug", "#7c3aed", 0.4)
    B.box((18, -23.9, 1.35), (10.5, 1.5, 0.24), wood)
    B.box((18, -24.75, 2.5), (10.5, 0.2, 1.2), wood)
    for x in (13.4, 18, 22.6):
        B.box((x, -23.9, 0.65), (0.3, 1.3, 1.3), met)
    B.box((18, -25.4, 3.4), (12, 0.25, 6.8), mat("fp_dugb", "#a78bfa", 0.4))
    B.box((18, -24.2, 7.0), (12.4, 3.0, 0.35), roof)
    for x in (12, 24):
        B.box((x, -24.2, 3.4), (0.25, 2.6, 6.8), roof)
    B.build()
    b = Batch("fp_bs")
    b.box((18, -22.7, 7.25), (8.4, 0.3, 1.5), roof)
    b.build()
    K.text("SUBSTITUTES", (18, -22.5, 7.22), 1.05, "#ffe14d")


def pitch(rng, crowd=True):
    S.plane("rough", -900, -900, 900, 900, 0.0, G._turf("rough", "#4fae2c", 0.62))
    g = (G._turf("fp_g1", "#5fc92f", 0.8), G._turf("fp_g2", "#7edb45", 0.8))
    for i in range(16):
        S.plane("fp_mow", -64 + i * 8, -26, -56 + i * 8, 70, 0.012, g[i % 2])
    B = Batch("fp_marks")
    _markings(B)
    for sx in (-1, 1):                                                             # corner flags
        B.box((sx * 34, -20, 2.4), (0.16, 0.16, 4.8), mat("fp_post", "#ffffff", 0.35, 0.1))
        B.box((sx * 34 - 0.8, -20, 4.3), (1.6, 0.08, 1.0), mat("fp_fl", RED, 0.6))
    B.build()
    _goal()
    _boards()
    _bench()
    _stand(rng, crowd=crowd)
    side, sf = Batch("fp_side"), Batch("fp_sfans")                                 # smaller stands left and right
    for sx in (-1, 1):
        for r in range(6):
            side.box((sx * (58 + r * 2.4), 4, (1.6 + r * 1.5) / 2), (2.4, 56, 1.6 + r * 1.5), mat("fp_step" if r % 2 else "fp_step2", "#aab4c8", 0.9))
            for c in range(20 if crowd else 0):
                yy = -22 + c * 2.7
                m = mat("fan_c_" + CLOTH[(c + r) % len(CLOTH)], CLOTH[(c + r) % len(CLOTH)], 0.75)
                sf.box((sx * (58 + r * 2.4), yy, 1.6 + r * 1.5 + 1.3), (0.9, 1.5, 2.6), m)
                sf.box((sx * (58 + r * 2.4), yy, 1.6 + r * 1.5 + 3.1), (0.95, 1.0, 1.05), mat("fan_s_" + SKIN[(c * 3 + r) % 5], SKIN[(c * 3 + r) % 5], 0.75))
    for (x, y) in ((-54, -40), (54, -40)):                                         # floodlights
        side.box((x, y, 22), (1.2, 1.2, 44), mat("fp_post2", "#dfe5f2", 0.5))
        side.box((x, y + 0.6, 45), (11, 1.0, 7), mat("fp_lampb", "#64748b", 0.5))
        for i in range(4):
            for j in range(2):
                side.box((x - 3.9 + i * 2.6, y + 1.2, 43.4 + j * 3.2), (2.0, 0.3, 2.4), mat("fp_lamp", "#fff6d0", 0.3, 1.6))
    side.build()
    sf.build(shadows=False)
    if not crowd:                                                                  # what people leave behind
        L = Batch("fp_litter")
        for i in range(46):
            x, y = rng.uniform(-24, 24), rng.uniform(-19, 6)
            if abs(x) > 4 or y < -9:
                c = ("#ffffff", "#ffe14d", "#ff9db5", "#bfe3ff")[i % 4]
                L.box((x, y, 0.06), (rng.uniform(0.3, 0.7), rng.uniform(0.3, 0.5), 0.05), mat("fp_lit" + c, c, 0.9), rng.uniform(0, 180))
        L.build()


# ------------------------------------------------------------------ the postman's garden

def garden(rng):
    S.plane("rough", -900, -900, 900, 900, 0.0, G._turf("rough", "#4fae2c", 0.62))
    S.plane("fg_lawn", -30, -14, 30, 14, 0.012, G._turf("fp_g2", "#7edb45", 0.8))
    B = Batch("fg_house")
    wall, trim, roof, wood = mat("fg_wall", "#ffe2b0", 0.8), mat("fg_trim", "#ffffff", 0.5), mat("fg_roof", "#d9523f", 0.75), mat("fg_door", "#2563eb", 0.5)
    B.box((0, -19, 6), (24, 9, 12), wall)
    for i in range(7):
        B.box((0, -19, 12.4 + i * 0.95), (27 - i * 3.3, 11.6 - i * 1.5, 1.0), roof)
    B.box((7.6, -20, 17.5), (2.0, 2.0, 6), mat("fg_brick", "#b0604a", 0.9))
    B.box((0, -14.4, 3.9), (4.6, 0.3, 7.8), trim)
    B.box((0, -14.25, 3.7), (3.7, 0.3, 7.2), wood)
    B.box((0, -13.6, 0.3), (6, 2.2, 0.6), mat("fg_stone", "#cfc6b4", 0.9))
    for x in (-7.4, 7.4):
        B.box((x, -14.4, 6.2), (5.0, 0.3, 4.6), trim)
        B.box((x, -14.25, 6.2), (4.2, 0.2, 3.8), mat("fg_glass", "#8fd3f5", 0.15))
        B.box((x, -14.1, 6.2), (0.25, 0.2, 3.8), trim)
        B.box((x, -14.0, 3.6), (5.2, 0.9, 0.8), mat("fg_box", "#8a5a34", 0.8))
        for i in range(8):
            c = ("#ff5d8f", "#ffd23f", "#b388ff")[i % 3]
            B.cone((x - 2.2 + i * 0.62, -13.9, 3.9), 0.4, 0.0, 0.8, mat("fg_f" + c, c, 0.8), 6)
    for i in range(6):                                                             # stepping stones
        B.cone((0.4 * (-1) ** i, -11.6 + i * 2.3, 0.0), 1.15, 1.05, 0.12, mat("fg_stone", "#cfc6b4", 0.9), 9)
    for x in range(-30, 31):                                                       # picket fence at the back and the sides
        if abs(x) > 12:
            B.box((x * 1.0, -14, 1.5), (0.62, 0.16, 3.0), trim)
            B.cone((x * 1.0, -14, 3.0), 0.42, 0.0, 0.5, trim, 4, math.pi / 4)
    for sx in (-1, 1):
        B.box((sx * 21.2, -14.1, 1.0), (17.8, 0.14, 0.3), trim)
        B.box((sx * 21.2, -14.1, 2.2), (17.8, 0.14, 0.3), trim)
    hedge = mat("fg_hedge", "#2f8f3f", 0.95)
    B.box((9.0, -7.2, 1.45), (9.0, 2.2, 2.9), hedge)                               # the hedge the Referee pops out of
    for i in range(26):
        B.box((4.8 + rng.uniform(0, 8.4), -7.2 + rng.uniform(-1.0, 1.0), rng.uniform(2.6, 3.0)), (0.9, 0.9, 0.7), mat("fg_hedge2", "#3fae4a", 0.95), rng.uniform(0, 90))
    B.build()
    G._flowers(rng, [(-9, -11.5, 8), (-15, -5, 5), (17, -9.5, 6)])
    k = __import__("proplib").Kit("fg_gnome")                                      # a garden gnome with a football
    k.root.location, k.root.rotation_euler, k.root.scale = (-6.6, -6.2, 0), (0, 0, math.radians(-12)), (0.95,) * 3
    k.cyl(0.75, 1.5, (0, 0, 0.75), "#2563eb", r2=0.5)
    k.sphere(0.55, (0, 0, 1.85), "#f5cdb0")
    k.sphere(0.5, (0, 0.22, 1.55), "#ffffff", scale=(1, 0.7, 1.2))
    k.sphere(0.14, (0, 0.56, 1.9), "#ff9a8a")
    k.cyl(0.62, 1.7, (0, 0, 2.95), RED, r2=0.02, bevel=0)
    for sx in (-1, 1):
        k.sphere(0.07, (sx * 0.2, 0.5, 2.02), "#111111")
    m = Batch("fg_mail")                                                           # the letter box
    m.box((13.5, 1.0, 1.7), (0.4, 0.4, 3.4), wood)
    m.box((13.5, 1.0, 3.9), (1.7, 2.4, 1.5), mat("fg_mb", RED, 0.4))
    m.build()
    M = Batch("fg_far")
    for n, x in enumerate((-62, -38, 38, 62)):
        c = ("#bfe3ff", "#ffc9d6", "#d8f3c4", "#fff0b8")[n]
        M.box((x, -30, 5), (15, 10, 10), mat("fg_h" + c, c, 0.8))
        for i in range(5):
            M.box((x, -30, 10.4 + i * 1.0), (17 - i * 3.2, 12 - i * 2.2, 1.0), mat("fg_r%d" % (n % 2), ("#3b6fb6", "#7a5aa0")[n % 2], 0.8))
    M.build()
    G._trees(rng, lambda x, y: abs(x) < 34 and -40 < y < 16)


# ------------------------------------------------------------------ the lost stadium

def lost(rng, clock=False):
    S.plane("rough", -900, -900, 900, 900, 0.0, mat("ls_dark", "#26315c", 0.95))
    g = (G._turf("ls_g1", "#3f8f6e", 0.85), G._turf("ls_g2", "#4ea37d", 0.85))
    for i in range(14):
        S.plane("ls_mow", -56 + i * 8, -34, -48 + i * 8, 60, 0.012, g[i % 2])
    B = Batch("ls_marks")
    _markings(B, -30.0)
    for i in range(40):                                                            # the centre circle
        a = 2 * math.pi * i / 40
        B.box((11 * math.cos(a), 1 + 11 * math.sin(a), 0.03), (1.8, 0.3, 0.05), mat("fp_line", "#ffffff", 0.7, 0.15), math.degrees(a) + 90)
    B.build()
    T, F = Batch("ls_stand"), Batch("ls_fans")
    st = (mat("ls_s1", "#5a6aa6", 0.9), mat("ls_s2", "#4b5a94", 0.9))
    rows = 17
    for r in range(rows):                                                          # the bowl: flat pieces round the pitch, all behind and beside us
        rad, z = 47 + r * 2.1, 2.4 + r * 1.75
        n = 30
        for i in range(n):
            a = math.radians(168 + 204 * (i + 0.5) / n)
            w = 2 * rad * math.sin(math.radians(204 / n / 2)) + 0.6
            x, y = rad * math.cos(a), 6 + 0.98 * rad * math.sin(a)
            T.box((x, y, z / 2), (w, 2.3, z), st[(r + i) % 2], math.degrees(a) + 90)
            m = max(1, int(w / 2.9))
            for j in range(m):
                u = (j + 0.5) / m - 0.5
                fx, fy = x - math.sin(a) * w * u, y + math.cos(a) * w * u
                if rng.random() < 0.9:
                    if y < -20:
                        _fan(F, fx, fy, z, rng, up=rng.random() < 0.65, face=r < 6)
                    else:
                        c = rng.choice(CLOTH)
                        F.box((fx, fy, z + 1.4), (1.3, 1.3, 2.8), mat("fan_c_" + c, c, 0.75))
                        c = rng.choice(SKIN)
                        F.box((fx, fy, z + 3.3), (1.0, 1.0, 1.0), mat("fan_s_" + c, c, 0.75))
    T.build(shadows=False)
    F.build(shadows=False)
    W = Batch("ls_wall")
    for i in range(30):
        a = math.radians(168 + 204 * (i + 0.5) / 30)
        W.box((45.4 * math.cos(a), 6 + 44.6 * math.sin(a), 1.7), (11.2, 0.5, 3.4), mat("ls_w%d" % (i % 2), ("#6d28d9", "#1e2a5a")[i % 2], 0.6), math.degrees(a) + 90)
    for (x, y) in ((-66, -58), (66, -58), (-24, -84), (24, -84)):                  # floodlights shining through the fog
        W.box((x, y, 29), (1.6, 1.6, 58), mat("ls_mast", "#8fa0d8", 0.6))
        W.box((x, y + 0.6, 60), (15, 1.0, 9), mat("ls_mast", "#8fa0d8", 0.6))
        for i in range(5):
            for j in range(3):
                m = mat("ls_lamp", "#fffbe6", 0.3, 5.0)
                m["no_haze"] = True
                W.box((x - 5.6 + i * 2.8, y + 1.3, 57.2 + j * 2.8), (2.2, 0.3, 2.2), m)
    sg = mat("ls_sign", "#151a3a", 0.5)
    if clock:
        _clock(0, -39.6, 21.8)
    else:
        W.box((0, -39.6, 21.4), (23, 0.8, 6.6), sg)
    for x in (-10, 10):
        W.box((x, -39.9, 9.5), (0.8, 0.8, 19), sg)
    W.build(shadows=False)
    for t, z, s, c in () if clock else (("LOST STADIUM", 22.4, 2.6, "#ffe14d"), ("HOME OF THE SENT OFF", 19.6, 1.35, "#ffffff")):
        o = K.text(t, (0, -39.1, z), s, c, emit=1.4)
        o.data.materials[0]["no_haze"] = True
    fog = mat("ls_fog", "#aebcec", 1.0, 0.25)
    for i in range(44):                                                            # low fog round the edge of the pitch
        a = math.radians(175 + 190 * (i + rng.uniform(0, 1)) / 44)
        r = rng.uniform(33, 41)
        S._link(G._ball("ls_fog", r * math.cos(a), 6 + r * math.sin(a), rng.uniform(-0.8, 0.3), rng.uniform(2.0, 3.6), fog)).visible_shadow = False
    K.area_light((0, 6, 40), (60, 60), 22000.0, "#dfe6ff", shadow=False)


def white(rng):
    S.plane("fw_floor", -900, -900, 900, 900, 0.0, mat("fw_floor", "#ffffff", 1.0, 0.35))


def creature(k, style, arg):
    cat(k, next((a for a in arg.split(":") if a in ("mad", "sing", "happy")), ""))


PROPS = dict(gate_frame=gate_frame, gate_leaf=gate_leaf, brick_wall=brick_wall, goal_net=goal_net, chalk_line=chalk_line,
             paint_roller=paint_roller, offside_chart=offside_chart, pit=pit,
             ball_dave=lambda k: _face_ball(k, "dave", "sad"), ball_nan=lambda k: _face_ball(k, "nan", "smile"),
             ball_nan_joy=lambda k: _face_ball(k, "nan", "joy"),
             football=football, red_card=lambda k: _card(k, RED, "#a80d18"), yellow_card=lambda k: _card(k, YEL, "#c79a00"),
             giant_red_card=lambda k: _big_card(k, RED, "#a80d18"), giant_yellow_card=lambda k: _big_card(k, YEL, "#c79a00"),
             gold_whistle=gold_whistle, red_puff=red_puff, black_puff=lambda k: red_puff(k, ("#23262f", YEL, "#3b404d"), YEL), nan_scarf=nan_scarf, ref_hat=ref_hat, music_note=music_note,
             shout_ring=shout_ring, cobweb=cobweb, fans=fans, fans2=fans2)
