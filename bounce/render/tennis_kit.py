"""Tennis kit for the series "Out!": the town court, the court painted white, a hill, Specs' house, shops, rackets, a very old ball.

Sets (actors around the origin, camera on +y; the near baseline is at y 2.6, the net at y -13):
  tennis_court   match day: clay court, net, umpire's chair (sit on "chair"), bench (sit on "bench1|bench2"), stand full of people.
  tennis_white   the same court painted white from edge to edge.
  tennis_empty   the court at sunset, everybody gone. tennis_moon: the same under the moon.
  tennis_first   the very first day: the court in a meadow, no stand yet.
  tennis_home    a street with a lawn at (0, -12), like town_lot, with a seat "bath" at (0, 0) for the prop bathtub.
  tennis_hill    the edge of town: a big round hill at the back (its height: hill_z(y)).
Props: see PROPS at the bottom; sizes in core/propinfo.py.
"""
import math
import random

import bpy

import football_kit as FK
import golf_kit as G
import sets as S
import sets_school as K
from sets import Batch, mat

CLAY, CLAY2, BALL, RED, NAVY, GOLD = "#d9652f", "#c4551f", "#d8f52a", "#e11d2e", "#1b2f6b", "#ffc21a"
NET_Y, NEAR, FAR, HALF = -13.0, 2.6, -28.6, 11.0


def _label(k, body, loc, size, color, emit=0.0):
    o = K.text(body, loc, size, color, emit=emit)
    o.parent = k.root
    return o


# ------------------------------------------------------------------ the court

def _net(k_or_none=None):
    B = Batch("tn_net")
    wh, net, post = mat("tn_white", "#ffffff", 0.5, 0.1), mat("tn_mesh", "#22303a", 0.8), mat("tn_post", "#2f855a", 0.5)
    for sx in (-1, 1):
        B.box((sx * 13.4, NET_Y, 1.8), (0.4, 0.4, 3.6), post)
    B.box((0, NET_Y, 3.25), (26.6, 0.2, 0.42), wh)
    B.box((0, NET_Y, 1.65), (0.35, 0.16, 3.2), wh)
    for i in range(54):
        B.box((-13.2 + i * 0.5, NET_Y, 1.65), (0.06, 0.06, 3.0), net)
    for j in range(7):
        B.box((0, NET_Y, 0.25 + j * 0.45), (26.6, 0.06, 0.06), net)
    B.build()


def _lines(B):
    m = mat("tn_line", "#ffffff", 0.7, 0.18)

    def ln(x0, y0, x1, y1, w=0.42):
        B.box(((x0 + x1) / 2, (y0 + y1) / 2, 0.05), (abs(x1 - x0) + w, abs(y1 - y0) + w, 0.05), m)
    ln(-HALF, NEAR, HALF, NEAR, 0.6)
    ln(-HALF, FAR, HALF, FAR, 0.6)
    for sx in (-1, 1):
        ln(sx * HALF, FAR, sx * HALF, NEAR)
        ln(sx * (HALF - 2.4), FAR, sx * (HALF - 2.4), NEAR)
    for y in (NET_Y + 8.2, NET_Y - 8.2):
        ln(-HALF + 2.4, y, HALF - 2.4, y)
    ln(0, NET_Y - 8.2, 0, NET_Y + 8.2)


def _chair(B, x=9.2, y=NET_Y - 0.6):
    """The umpire's high chair, looking along +y."""
    wood, wh = mat("tn_wood", "#2f855a", 0.6), mat("tn_white", "#ffffff", 0.5, 0.1)
    for sx in (-1, 1):
        for sy in (-1, 1):
            B.box((x + sx * 1.35, y + sy * 1.2, 2.9), (0.3, 0.3, 5.8), wood)
        B.box((x + sx * 1.35, y, 7.0), (0.25, 2.4, 0.25), wood)
        B.box((x + sx * 1.35, y + 1.1, 6.4), (0.25, 0.25, 1.4), wood)
    for z in (1.2, 2.6, 4.0):
        B.box((x, y + 1.2, z), (2.7, 0.3, 0.28), wh)
    B.box((x, y, 5.75), (3.0, 2.7, 0.3), wood)
    B.box((x, y - 1.25, 7.8), (3.0, 0.25, 4.2), wood)


def _bench(B, x=-8.6, y=NET_Y + 2.4):
    wood, met = mat("tn_bench", "#c98a4b", 0.7), mat("tn_white", "#ffffff", 0.5, 0.1)
    B.box((x, y, 1.45), (6.4, 1.5, 0.26), wood)
    B.box((x, y - 0.8, 2.7), (6.4, 0.22, 1.1), wood)
    for sx in (-2.8, 2.8):
        B.box((x + sx, y, 0.7), (0.3, 1.3, 1.4), met)
        B.box((x + sx, y - 0.8, 1.9), (0.25, 0.25, 2.4), met)


def _boards():
    B = Batch("tn_boards")
    names, cols = ("SOCKS", "TOWN BAKERY", "NICE SHOT!", "PIES", "HOT SOUP", "LOUD SOCKS"), ("#2563eb", "#7c3aed", "#0f9d6b", "#e11d74", "#ff9f1a", "#2563eb")
    for i, (n, c) in enumerate(zip(names, cols)):
        x = -30 + i * 12
        B.box((x, -33.0, 1.15), (11.8, 0.4, 2.3), mat("fp_ad" + c, c, 0.5))
        K.text(n, (x, -32.76, 1.12), 1.4, "#ffffff")
    B.build()


def court(rng, crowd=True, white=False, stand=True):
    S.plane("rough", -900, -900, 900, 900, 0.0, G._turf("rough", "#4fae2c", 0.62))
    if white:
        w = S._noise_mat("tn_paint", "#ffffff", "#f1f4fa", scale=14.0, rough=0.75, bump=0.03)
        S.plane("tn_clay", -26, -31, 26, 24, 0.015, w)
    else:
        S.plane("tn_out", -26, -31, 26, 24, 0.012, S._noise_mat("tn_outm", CLAY2, "#cb5c26", scale=24.0, rough=0.95, bump=0.05))
        S.plane("tn_in", -HALF, FAR, HALF, NEAR, 0.02, S._noise_mat("tn_inm", CLAY, "#e2723a", scale=24.0, rough=0.95, bump=0.05))
    B = Batch("tn_marks")
    if not white:
        _lines(B)
    _chair(B)
    _bench(B)
    B.build()
    _net()
    if stand:
        _boards()
        FK._stand(rng, rows=11, half=44, y0=-35.0, crowd=crowd, clock=False)
        side, sf = Batch("tn_side"), Batch("tn_sfans")
        for sx in (-1, 1):
            for r in range(6):
                side.box((sx * (32 + r * 2.4), -4, (1.6 + r * 1.5) / 2), (2.4, 50, 1.6 + r * 1.5), mat("fp_step" if r % 2 else "fp_step2", "#aab4c8", 0.9))
                for c in range(18 if crowd else 0):
                    yy = -27 + c * 2.7
                    cl, sk = FK.CLOTH[(c + r) % len(FK.CLOTH)], FK.SKIN[(c * 3 + r) % 5]
                    sf.box((sx * (32 + r * 2.4), yy, 1.6 + r * 1.5 + 1.3), (0.9, 1.5, 2.6), mat("fan_c_" + cl, cl, 0.75))
                    sf.box((sx * (32 + r * 2.4), yy, 1.6 + r * 1.5 + 3.1), (0.95, 1.0, 1.05), mat("fan_s_" + sk, sk, 0.75))
        side.build()
        sf.build(shadows=False)
    else:
        G._flowers(rng, [(-19, -20, 10), (19, -24, 10), (-17, -2, 7), (18, 0, 7), (0, -36, 14)])
        G._trees(rng, lambda x, y: abs(x) < 30 and -38 < y < 26)


def home(rng):
    G.lot(rng)


def hill_z(y):
    d = 1600 - (y + 46) ** 2
    return max(0.0, math.sqrt(d) - 30) if d > 0 else 0.0


def hill(rng):
    S.plane("rough", -900, -900, 900, 900, 0.0, G._turf("rough", "#4fae2c", 0.62))
    S.plane("tn_lawn", -40, -20, 40, 30, 0.012, G._turf("fp_g2", "#7edb45", 0.8))
    o = G._ball("tn_hill", 0, -46, -30, 40, G._turf("tn_hillg", "#6fd03a", 0.8))
    import bmesh
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=6, radius=40)
    bm.to_mesh(o.data)
    bm.free()
    for f in o.data.polygons:
        f.use_smooth = True
    o.scale = (1.7, 1.0, 1.0)
    S._link(o)
    B = Batch("tn_edge")                                   # the end of town: a sign and a bit of fence
    wood = mat("tn_fence", "#ffffff", 0.6)
    for x in range(-40, 41, 2):
        if abs(x) > 9:
            B.box((x, -16, 1.4), (0.5, 0.2, 2.8), wood)
    for sx in (-1, 1):
        for z in (0.9, 2.0):
            B.box((sx * 25, -16, z), (31, 0.16, 0.3), wood)
    B.build()
    G._flowers(rng, [(-14, -13, 9), (14, -13, 9), (-20, -4, 6), (20, -4, 6)])
    G._trees(rng, lambda x, y: abs(x) < 62 and -90 < y < 20)


# ------------------------------------------------------------------ props

def tennis_ball(k, r=0.45, c=BALL):
    """Centre at the origin (so it can spin)."""
    k.sphere(r, (0, 0, 0), c, rough=0.9, emit=0.12)
    for sx in (-1, 1):
        k.torus(r * 0.72, r * 0.07, (sx * r * 0.7, 0, 0), "#ffffff", rot=(0, 90, 0), seg=28, ring=6)


def big_ball(k):
    tennis_ball(k, 1.8)


def ace_ball(k):
    """The old, chewed ball (radius 1.5, so its name can be read), centre at the origin."""
    c = "#a9b33a"
    k.sphere(1.5, (0, 0, 0), c, rough=1.0)
    k.torus(1.1, 0.09, (0.95, 0, 0), "#e9e4d0", rot=(0, 90, 0), seg=30, ring=6)
    k.torus(1.1, 0.09, (-0.95, 0, 0), "#e9e4d0", rot=(0, 90, 0), seg=30, ring=6)
    rng = random.Random(3)
    for i in range(9):                                     # bite marks and mud
        a, b = rng.uniform(0, 6.28), rng.uniform(-1.2, 1.2)
        v = (1.42 * math.cos(b) * math.cos(a), 1.42 * math.cos(b) * math.sin(a), 1.42 * math.sin(b))
        if v[1] < 0.9:
            k.sphere(rng.uniform(0.16, 0.3), v, ("#6b4a2a", "#7f8730")[i % 2], rough=1.0)
    for x in (-0.95, 1.0):
        k.box((0.34, 0.2, 0.34), (x, 1.03, 0.85), "#6b4a2a", rot=(0, 30, 0), bevel=0.08)
    _label(k, "ACE", (0, 1.47, -0.08), 0.95, "#1b1b1b")


def tennis_basketball(k):
    k.sphere(1.0, (0, 0, 0), "#f07a1f", rough=0.8)
    for rot in ((90, 0, 0), (0, 90, 0), (0, 0, 0)):
        k.torus(1.0, 0.035, (0, 0, 0), "#1d1410", rot=rot, seg=40, ring=6)
    for sx in (-1, 1):
        k.torus(0.8, 0.035, (sx * 0.6, 0, 0), "#1d1410", rot=(0, 90, 0), seg=36, ring=6)


def _racket(k, frame="#ff2d55", grip="#1b1d24"):           # held like the golf club: z 0 at the grip, the head at the far end
    k.cyl(0.13, 1.2, (0, 0, 0.35), grip, sides=12)
    for sx in (-1, 1):
        k.box((0.09, 0.12, 0.75), (sx * 0.17, 0, 1.25), frame, rot=(0, sx * 24, 0), bevel=0.02)
    k.torus(0.72, 0.085, (0, 0, 2.25), frame, rot=(90, 0, 0), seg=32, ring=8)
    for i in range(-3, 4):
        h = 2 * math.sqrt(max(0.01, 0.7 ** 2 - (i * 0.19) ** 2))
        k.box((0.03, 0.03, h), (i * 0.19, 0, 2.25), "#ffffff", bevel=0)
        k.box((h, 0.03, 0.03), (0, 0, 2.25 + i * 0.19), "#ffffff", bevel=0)


def racket(k):
    _racket(k)


def racket_jax(k):
    _racket(k, "#1d6bff", "#ffffff")


def bathtub(k):
    """Someone can sit in it (seat top 0.7): foam, water, a duck. 6.4 wide."""
    wh, t = "#ffffff", 0.35
    for (sz, loc) in (((6.4, t, 2.3), (0, 2.1, 1.45)), ((6.4, t, 2.3), (0, -2.1, 1.45)), ((t, 4.4, 2.3), (3.1, 0, 1.45)), ((t, 4.4, 2.3), (-3.1, 0, 1.45))):
        k.box(sz, loc, wh, bevel=0.12, rough=0.2)
    for (sz, loc) in (((7.0, 0.6, 0.35), (0, 2.15, 2.65)), ((7.0, 0.6, 0.35), (0, -2.15, 2.65)), ((0.6, 4.8, 0.35), (3.2, 0, 2.65)), ((0.6, 4.8, 0.35), (-3.2, 0, 2.65))):
        k.box(sz, loc, "#f4f7ff", bevel=0.14, rough=0.2)
    for sx in (-1, 1):
        for sy in (-1, 1):
            k.sphere(0.36, (sx * 2.6, sy * 1.7, 0.3), GOLD, rough=0.25)
    k.box((6.0, 4.0, 0.2), (0, 0, 1.95), "#5cc8f5", bevel=0.02, rough=0.1)
    rng = random.Random(5)
    for i in range(34):
        a = i * 2.4
        x, y = 2.5 * math.cos(a) * rng.uniform(0.55, 1), 1.55 * math.sin(a) * rng.uniform(0.6, 1)
        if abs(x) < 1.0 and y < 0.7:
            continue
        k.sphere(rng.uniform(0.28, 0.62), (x, y, 2.2 + rng.uniform(0, 0.35)), ("#ffffff", "#eef7ff")[i % 2], rough=0.5, emit=0.08)
    k.box((0.3, 0.3, 1.5), (-2.8, -1.9, 3.4), "#cbd5e1", bevel=0.08, rough=0.2)
    k.box((0.28, 1.1, 0.28), (-2.8, -1.5, 4.1), "#cbd5e1", bevel=0.08, rough=0.2)
    k.sphere(0.5, (1.9, 1.3, 2.85), "#ffd92e", scale=(1.2, 1, 0.85))
    k.sphere(0.36, (1.9, 1.5, 3.45), "#ffd92e")
    k.box((0.3, 0.3, 0.12), (1.9, 1.85, 3.4), "#ff8f1f", bevel=0.04)
    for sx in (-1, 1):
        k.sphere(0.06, (1.9 + sx * 0.14, 1.82, 3.56), "#111111")


HW, HR, HD = "#ffe6bd", "#e2493b", "#2f7df6"


def _roof(k, w, d, z, c=HR, n=6, h=0.85):
    for i in range(n):
        k.box((w - i * w / (n + 0.6), d - i * d / (n + 2.2), h + 0.02), (0, 0, z + h * (i + 0.5)), c, bevel=0.06, rough=0.8)


def house_walls(k):
    """Specs' house without its front, 13 wide: a bathroom you can look into. The bathtub goes at its origin."""
    k.box((13, 8.4, 0.3), (0, -0.6, 0.02), "#cfe8ff", bevel=0.03)
    k.box((13, 0.5, 9.2), (0, -4.6, 4.6), "#aee3f0", bevel=0.05, rough=0.7)
    for sx in (-1, 1):
        k.box((0.5, 8.4, 9.2), (sx * 6.5, -0.6, 4.6), HW, bevel=0.05, rough=0.8)
        k.box((0.12, 8.0, 9.0), (sx * 6.2, -0.6, 4.6), "#aee3f0", bevel=0)
    for i in range(9):
        k.box((0.06, 0.05, 9.0), (-5.6 + i * 1.4, -4.32, 4.6), "#ffffff", bevel=0)
    for j in range(7):
        k.box((12.6, 0.05, 0.06), (0, -4.32, 0.7 + j * 1.4), "#ffffff", bevel=0)
    k.box((3.0, 0.2, 3.0), (3.6, -4.25, 5.8), "#ffffff", bevel=0.05)
    k.box((2.5, 0.24, 2.5), (3.6, -4.2, 5.8), "#7cc6ff", bevel=0.02, rough=0.1, emit=0.2)
    k.box((2.2, 0.2, 2.8), (-3.6, -4.25, 6.0), "#ffd21f", bevel=0.06)
    k.box((1.8, 0.24, 2.4), (-3.6, -4.2, 6.0), "#e8f6ff", bevel=0.02, rough=0.05)


def house_roof(k):
    k.root.location = (0, 0, 0)
    _roof(k, 15.0, 10.6, 9.2)
    k.box((1.7, 1.7, 5.0), (4.2, -1.5, 12.4), "#b0604a", bevel=0.08)


def house_mini(k):
    """The same house from the street, closed: 13 wide, ~15 tall, blue door."""
    k.box((13, 8.0, 9.2), (0, -0.4, 4.6), HW, bevel=0.06, rough=0.8)
    _roof(k, 15.0, 10.6, 9.2)
    k.box((1.7, 1.7, 5.0), (4.2, -1.5, 12.4), "#b0604a", bevel=0.08)
    k.box((3.0, 0.3, 5.6), (0, 3.65, 2.8), "#ffffff", bevel=0.05)
    k.box((2.4, 0.34, 5.1), (0, 3.7, 2.6), HD, bevel=0.05)
    k.sphere(0.16, (0.8, 3.95, 2.6), GOLD)
    for sx in (-1, 1):
        k.box((3.2, 0.3, 3.2), (sx * 4.2, 3.65, 5.2), "#ffffff", bevel=0.05)
        k.box((2.7, 0.34, 2.7), (sx * 4.2, 3.68, 5.2), "#8fd3f5", bevel=0.02, rough=0.12)
        k.box((0.16, 0.36, 2.7), (sx * 4.2, 3.72, 5.2), "#ffffff", bevel=0)
        k.box((3.4, 0.8, 0.7), (sx * 4.2, 3.9, 3.3), "#8a5a34", bevel=0.06)
        for i in range(5):
            k.sphere(0.34, (sx * 4.2 - 1.3 + i * 0.65, 4.0, 3.8), ("#ff5d8f", "#ffd23f", "#b388ff")[i % 3], rough=0.8)


def house_window(k):
    """The front of the house up close with one big open window (x -3.4..3.4, z 2.2..7.4): people stand behind it at y -1.4."""
    for (sz, loc) in (((4.6, 0.6, 11), (-5.7, 0, 5.5)), ((4.6, 0.6, 11), (5.7, 0, 5.5)), ((6.8, 0.6, 2.2), (0, 0, 1.1)), ((6.8, 0.6, 3.6), (0, 0, 9.2))):
        k.box(sz, loc, HW, bevel=0.02, rough=0.8)
    for (sz, loc) in (((0.5, 0.9, 5.6), (-3.5, 0.1, 4.8)), ((0.5, 0.9, 5.6), (3.5, 0.1, 4.8)), ((7.5, 0.9, 0.5), (0, 0.1, 7.6)), ((8.0, 1.5, 0.45), (0, 0.4, 2.1))):
        k.box(sz, loc, "#ffffff", bevel=0.06, rough=0.5)
    k.box((16, 0.4, 11), (0, -5.0, 5.5), "#ffcf8a", bevel=0, rough=0.9)
    for sx in (-1, 1):
        k.box((1.0, 0.25, 5.2), (sx * 2.95, -0.35, 4.85), "#ff7a90", bevel=0.1, rough=0.9)
        k.box((2.2, 0.2, 2.6), (sx * 4.6, -4.7, 6.4), "#ffffff", bevel=0.05)
    k.box((17.5, 5.0, 1.0), (0, 0.6, 11.4), HR, bevel=0.1)
    k.box((16.5, 5.0, 1.0), (0, 0.0, 12.3), HR, bevel=0.1)
    k.box((8.0, 1.0, 0.9), (0, 1.0, 1.5), "#8a5a34", bevel=0.08)
    for i in range(11):
        k.sphere(0.42, (-3.5 + i * 0.7, 1.1, 2.15), ("#ff5d8f", "#ffd23f", "#b388ff", "#ffffff")[i % 4], rough=0.8)


def house_door(k):
    """The front of the house up close, the door is a separate thing (door_slab): opening x -1.9..1.9, z 0..7."""
    for sx in (-1, 1):
        k.box((5.6, 0.6, 11), (sx * 4.7, 0, 5.5), HW, bevel=0.02, rough=0.8)
        k.box((0.45, 0.9, 7.2), (sx * 2.1, 0.1, 3.6), "#ffffff", bevel=0.05)
        k.box((2.6, 0.7, 2.9), (sx * 5.2, 0.05, 5.4), "#ffffff", bevel=0.05)
        k.box((2.1, 0.76, 2.4), (sx * 5.2, 0.06, 5.4), "#8fd3f5", bevel=0.02, rough=0.12)
    k.box((3.8, 0.6, 4), (0, 0, 9.2), HW, bevel=0.02, rough=0.8)
    k.box((4.8, 0.9, 0.45), (0, 0.1, 7.2), "#ffffff", bevel=0.05)
    k.box((3.8, 0.3, 7), (0, -4, 3.5), "#ffcf8a", bevel=0)
    k.box((17.5, 5.0, 1.0), (0, 0.6, 11.4), HR, bevel=0.1)
    k.box((16.5, 5.0, 1.0), (0, 0.0, 12.3), HR, bevel=0.1)
    k.box((5.2, 2.6, 0.35), (0, 1.5, 0.1), "#cfc6b4", bevel=0.08)


def door_slab(k):                                          # hinge at x 0, 3.7 wide
    k.box((3.7, 0.3, 6.9), (1.85, 0, 3.5), HD, bevel=0.05)
    for z in (2.0, 5.0):
        k.box((2.6, 0.38, 2.0), (1.85, 0, z), "#4b93ff", bevel=0.08)
    k.sphere(0.2, (3.2, 0.25, 3.4), GOLD)


def bakery(k):
    G._clod(k, 10.4, 7.2)
    wall, c = "#ffe9c9", "#ff8fb1"
    k.box((9.0, 5.6, 5.0), (0, -0.2, 4.1), wall, bevel=0.06, rough=0.85)
    k.box((9.6, 6.2, 0.6), (0, -0.2, 6.85), c, bevel=0.1)
    k.box((4.6, 0.3, 2.4), (1.6, 2.55, 4.0), "#7c4a24", bevel=0.05)
    k.box((4.2, 0.34, 2.0), (1.6, 2.56, 4.0), "#ffe3a0", bevel=0.02, emit=0.5)
    for i in range(3):
        k.sphere(0.45, (0.4 + i * 1.2, 2.75, 3.45), "#d9913e", scale=(1.2, 0.5, 0.75), rough=0.8)
    k.box((1.9, 0.3, 3.4), (-2.8, 2.6, 3.3), "#7c4a24", bevel=0.05)
    for i in range(9):
        k.box((1.02, 1.9, 0.22), (-4.1 + i * 1.02, 3.4, 5.9), c if i % 2 == 0 else "#ffffff", rot=(-24, 0, 0), bevel=0.03)
    k.box((7.6, 0.35, 1.8), (0, 2.7, 8.1), "#7c4a24", bevel=0.1)
    _label(k, "BAKERY", (0, 2.96, 8.1), 1.45, "#ffffff")
    for i in range(7):                                     # a giant croissant on the roof
        a = math.radians(200 + 20 * i + 0)
        k.sphere(0.95 - 0.12 * abs(i - 3), (2.1 * math.cos(math.radians(20 + 23.3 * i)), 0.8, 9.3 + 1.9 * math.sin(math.radians(20 + 23.3 * i))),
                 ("#d9913e", "#eaa94f")[i % 2], scale=(1, 0.85, 1), rough=0.7)


def ice_van(k):
    """An ice cream van seen from its side, 11 long."""
    p = "#ffb3d1"
    k.box((8.4, 4.4, 4.8), (-0.8, 0, 3.4), "#fff6e6", bevel=0.25, rough=0.4)
    k.box((8.5, 4.5, 1.5), (-0.8, 0, 1.7), p, bevel=0.2, rough=0.4)
    k.box((2.8, 4.2, 2.6), (4.2, 0, 2.2), p, bevel=0.3, rough=0.4)
    k.box((1.5, 3.8, 1.9), (3.7, 0, 4.2), "#8fd3f5", bevel=0.2, rough=0.1)
    k.box((4.6, 0.3, 2.3), (-1.2, 2.15, 4.2), "#7c4a24", bevel=0.05)
    k.box((4.2, 0.34, 1.9), (-1.2, 2.17, 4.2), "#ffe3a0", bevel=0.02, emit=0.4)
    for i in range(6):
        k.box((0.86, 1.5, 0.18), (-3.35 + i * 0.86, 2.7, 5.6), "#ff5fa8" if i % 2 == 0 else "#ffffff", rot=(-24, 0, 0), bevel=0.03)
    _label(k, "ICES", (3.0, 2.3, 3.0), 1.0, "#e11d74")
    for x in (-3.6, 3.4):
        k.cyl(1.05, 4.8, (x, 0, 1.05), "#20242c", rot=(90, 0, 0))
        k.cyl(0.5, 4.9, (x, 0, 1.05), "#e2e8f0", rot=(90, 0, 0))
    k.cyl(0.18, 2.8, (-1, 0, 7.2), "#d9913e", r2=1.1, sides=14, bevel=0)
    for i, (r, z, c) in enumerate(((1.35, 9.1, "#ffffff"), (1.1, 10.3, "#ff8fc0"), (0.8, 11.3, "#ffffff"))):
        k.sphere(r, (-1, 0, z), c, rough=0.6)
    k.sphere(0.35, (-1, 0, 12.2), RED, rough=0.3)


def _page_lines(k, x0, x1, zs, y, c="#b9ab91"):
    for i, z in enumerate(zs):
        w = (x1 - x0) * (1.0 if i % 3 else 0.8)
        k.box((w, 0.03, 0.09), ((x0 + x1) / 2 - (x1 - x0 - w) / 2 * -1, y, z), c, bevel=0)


def rule_book(k):
    """The old rule book, open and standing up: 8.4 wide, 6 tall, faces +y."""
    k.box((8.8, 0.5, 6.2), (0, -0.25, 3.1), "#7a2f1d", bevel=0.1, rough=0.7)
    for sx in (-1, 1):
        k.box((4.1, 0.4, 5.7), (sx * 2.12, 0.05, 3.1), "#fbf0d6", rot=(0, 0, sx * 4), bevel=0.06, rough=0.9)
    _label(k, "OLD", (2.1, 0.42, 4.9), 0.9, "#7a2f1d")
    _label(k, "RULES", (2.1, 0.42, 3.9), 0.9, "#7a2f1d")
    _page_lines(k, 0.6, 3.6, [2.9 - 0.32 * i for i in range(7)], 0.4)
    _page_lines(k, -3.6, -0.6, [5.2 - 0.32 * i for i in range(14)], 0.4)


def rule_page(k):
    """Its last page from very close: nothing on it but one tiny line. 9 wide, 9 tall."""
    k.box((9.4, 0.3, 9.4), (0, -0.15, 4.7), "#7a2f1d", bevel=0.1, rough=0.7)
    k.box((8.8, 0.3, 8.9), (0, 0, 4.7), "#fbf0d6", bevel=0.05, rough=0.9)
    _label(k, "THE LAST PAGE", (0, 0.17, 8.2), 0.75, "#7a2f1d")
    k.box((6.8, 0.04, 0.08), (0, 0.16, 7.6), "#7a2f1d", bevel=0)
    _label(k, "HIT THE LINE", (0, 0.17, 5.0), 1.05, RED)
    _label(k, "AND EVERYTHING", (0, 0.17, 3.7), 0.72, "#3a2416")
    _label(k, "COMES BACK", (0, 0.17, 2.8), 0.72, "#3a2416")


def paint_bucket(k):
    k.cyl(1.0, 1.9, (0, 0, 0.95), "#cbd5e1", r2=1.15, rough=0.25)
    k.cyl(1.05, 0.12, (0, 0, 1.88), "#ffffff", rough=0.3)
    k.box((1.5, 0.12, 0.9), (0, 1.06, 0.95), "#2563eb", bevel=0.02)
    _label(k, "WHITE", (0, 1.15, 0.95), 0.42, "#ffffff")
    for (x, h) in ((-0.5, 0.9), (0.35, 0.6), (0.75, 1.1)):
        k.box((0.24, 0.16, h), (x, 1.02, 1.9 - h / 2), "#ffffff", bevel=0.07)
    k.torus(0.95, 0.05, (0, 0, 2.3), "#94a3b8", rot=(65, 0, 0), seg=26, ring=6)


def white_splat(k):
    rng = random.Random(8)
    for i in range(15):
        a, r = i * 2.4, 0.5 + 0.16 * i
        k.cyl(rng.uniform(0.5, 1.3), 0.06, (r * math.cos(a), r * math.sin(a), 0.05 + 0.002 * i), "#ffffff", sides=20, bevel=0, rough=0.6, emit=0.1)


def out_puff(k):
    """Something was out: a yellow and white puff with tennis balls flying off."""
    FK.red_puff(k, ("#e4ff3a", "#ffffff", "#ffe14d"), BALL)


def moustache(k):
    """The postman's moustache, 1.5 wide, faces +y, centre at the origin."""
    c = "#4a2a17"
    for sx in (-1, 1):
        for i in range(5):
            k.sphere(0.27 - 0.035 * i, (sx * (0.14 + 0.17 * i), 0.0, -0.02 - 0.09 * i + 0.05 * i * i * 0.55), c, scale=(1.1, 0.6, 0.9), rough=0.9)


def glasses(k):
    """Specs' red glasses, big enough to see: 2.4 wide, they face +y, standing on z 0."""
    for sx in (-1, 1):
        k.torus(0.5, 0.11, (sx * 0.62, 0, 0.62), RED, rot=(90, 0, 0), seg=32, ring=8, rough=0.3)
        k.cyl(0.46, 0.03, (sx * 0.62, 0, 0.62), "#dff3ff", rot=(90, 0, 0), rough=0.05, bevel=0)
        k.box((0.1, 1.5, 0.12), (sx * 1.18, -0.75, 0.75), RED, bevel=0.03)
    k.box((0.3, 0.14, 0.14), (0, 0, 0.75), RED, bevel=0.03)


def big_cake(k):
    for i, (r, z, c) in enumerate(((2.6, 0.9, "#ff9ec4"), (1.9, 2.4, "#ffffff"), (1.2, 3.7, "#ff9ec4"))):
        k.cyl(r, 1.6 - 0.1 * i, (0, 0, z), c, sides=36, rough=0.6, bevel=0.12)
        for j in range(int(r * 7)):
            a = 2 * math.pi * j / int(r * 7)
            k.sphere(0.26, (r * math.cos(a), r * math.sin(a), z + 0.75), ("#ffffff", "#ffe14d", "#7ce0ff")[(i + j) % 3], rough=0.5)
    k.cyl(0.14, 1.0, (0, 0, 5.0), "#7ce0ff", sides=10)
    k.sphere(0.24, (0, 0, 5.7), "#ffb02e", scale=(0.8, 0.8, 1.4), emit=2.0)
    k.cyl(3.2, 0.15, (0, 0, 0.08), "#e2e8f0", sides=40, rough=0.2)


def cake_boom(k):
    """The cake, one second later: cream in every direction (grow it with the path's scale)."""
    rng, cols = random.Random(12), ("#ff9ec4", "#ffffff", "#ffe14d", "#ffffff", "#7ce0ff")
    for i in range(46):
        a, b = i * 2.4, math.asin(-0.15 + 1.1 * (i / 46))
        r = rng.uniform(1.6, 4.2)
        k.sphere(rng.uniform(0.3, 0.95), (r * math.cos(b) * math.cos(a), r * math.cos(b) * math.sin(a) * 0.8, 1.6 + r * math.sin(b)), cols[i % 5], rough=0.6, emit=0.1)


def cream(k):
    """Cream on somebody (over head and chest)."""
    rng = random.Random(4)
    for i in range(16):
        k.sphere(rng.uniform(0.2, 0.42), (rng.uniform(-1.3, 1.3), 0.5 + rng.uniform(0, 0.25), rng.uniform(1.6, 5.4)), ("#ffffff", "#ff9ec4")[i % 3 == 0], scale=(1, 0.5, 1), rough=0.5)
    k.sphere(0.8, (0, 0, 5.75), "#ffffff", scale=(1.1, 1, 0.5), rough=0.5)


def bread(k):
    k.sphere(1.0, (0, 0, 0.55), "#d9913e", scale=(1.7, 0.85, 0.65), rough=0.8)
    for i in range(4):
        k.box((0.14, 0.9, 0.12), (-0.9 + i * 0.6, 0, 1.12 - 0.09 * abs(i - 1.5)), "#fff0cf", rot=(0, 0, 25), bevel=0.04)


def broccoli(k):
    k.cyl(0.22, 1.1, (0, 0, 0.4), "#9bd15a", r2=0.3, sides=12)
    rng = random.Random(2)
    for i in range(14):
        a = i * 2.4
        r = 0.16 * math.sqrt(i) * 1.1
        k.sphere(rng.uniform(0.26, 0.36), (r * math.cos(a), r * math.sin(a), 1.25 - 0.3 * r), ("#2f9e3f", "#3cb84e")[i % 2], rough=0.95)


def cloth(k):
    k.box((1.0, 0.18, 1.0), (0, 0, 0.5), "#7ce0ff", rot=(8, 12, 10), bevel=0.05, rough=0.95)


def cake_crumb(k):
    """A bit of cake on somebody's glasses."""
    k.sphere(0.2, (0, 0, 0), "#ff9ec4", scale=(1, 0.6, 1), rough=0.6)
    k.sphere(0.12, (0.13, 0.05, 0.08), "#ffffff", rough=0.6)


def name_list(k):
    """The teacher's list on a board, faces +y: 3.4 wide."""
    k.box((3.4, 0.2, 4.2), (0, -0.1, 2.1), "#8a5a34", bevel=0.06)
    k.box((3.0, 0.2, 3.7), (0, 0, 2.05), "#ffffff", bevel=0.03)
    for i, (n, c) in enumerate((("KAI", "#1f2937"), ("MIA", "#1f2937"), ("SPECS", "#1f2937"), ("ZOE", "#1f2937"))):
        _label(k, n, (0, 0.12, 3.35 - 0.85 * i), 0.62, c)


def red_strike(k):
    k.box((2.9, 0.1, 0.2), (0, 0, 0), RED, rot=(0, -4, 0), bevel=0.03, emit=0.4)


def coin_jar(k):
    k.cyl(0.8, 1.7, (0, 0, 0.85), "#bfe9ff", rough=0.1)
    for i in range(12):
        k.cyl(0.24, 0.07, (0.5 * math.cos(i * 2.4), 0.5 * math.sin(i * 2.4), 1.8 + 0.03 * i), GOLD, rot=(20 * (i % 3), 15 * (i % 2), 0), rough=0.25)


def snow_cap(k):
    """Snow on the ground and in the air, for a town that is suddenly in winter: 40 wide."""
    k.box((60, 40, 0.1), (0, -8, 0.05), "#f4f9ff", bevel=0, rough=0.9)
    rng = random.Random(6)
    for i in range(110):
        k.sphere(rng.uniform(0.09, 0.2), (rng.uniform(-9, 9), rng.uniform(-9, 4), rng.uniform(0.6, 11)), "#ffffff", rough=0.6, emit=0.4)
    for i in range(9):
        k.sphere(rng.uniform(1.2, 2.2), (-17 + 4.2 * i, -7 + rng.uniform(-1, 1), 0), "#ffffff", scale=(1.4, 1, 0.55), rough=0.9)


def sun_big(k):
    """A cartoon sun: centre at the origin, 6 wide."""
    k.sphere(2.0, (0, 0, 0), "#ffd21f", scale=(1, 0.4, 1), emit=1.2, rough=0.5)
    for i in range(12):
        a = 30 * i
        k.box((0.5, 0.3, 1.1), (2.9 * math.sin(math.radians(a)), 0, 2.9 * math.cos(math.radians(a))), "#ffb21f", rot=(0, a, 0), bevel=0.1, emit=1.0)


def ace_dog(k):
    """Ace, Jax's dog, as a thing that can run along a path (his mouth is at (0, 2.7, 1.95))."""
    __import__("creatures").dog(k)
    k.sphere(0.2, (0, 1.12, 1.78), GOLD, rough=0.25)


def collar(k):
    k.torus(0.62, 0.13, (0, 0, 0.14), RED, rough=0.5)
    k.sphere(0.24, (0, 0.72, 0.2), GOLD, rough=0.25)


def tiny_heart(k):
    for sx in (-1, 1):
        k.sphere(0.5, (sx * 0.36, 0, 0.3), "#ff3f6e", scale=(1, 0.5, 1), emit=0.4)
    k.box((0.72, 0.42, 0.72), (0, 0, -0.08), "#ff3f6e", rot=(0, 45, 0), bevel=0.08, emit=0.4)


PROPS = {f.__name__: f for f in (ace_dog, collar, tiny_heart, tennis_ball, big_ball, ace_ball, tennis_basketball, racket, racket_jax, bathtub, house_walls, house_roof, house_mini, house_window, house_door,
                                 door_slab, bakery, ice_van, rule_book, rule_page, paint_bucket, white_splat, out_puff, moustache, glasses, big_cake, cake_boom, cream,
                                 bread, broccoli, cloth, cake_crumb, name_list, red_strike, coin_jar, snow_cap, sun_big)}
