"""Kit for the "And this really happened" stories (true sports stories, told the town way). First story: examples/true1 (the hungry bed).

Set: race_road (a long straight country road along y; the runners come toward the camera, x -7..7; potato field at screen left, houses far away).
Props: bed_low + bed_lid + bed_eyes (the hungry bed: put them down with true_stage.bed(), the lid's origin is its hinge), leg_red / leg_farm (somebody's leg
sticking out of the mouth, along +y), night_table, alarm_clock, straw_hat, potato, potato_sack, race_start, race_finish, tape, money_bag, true_board.
"""
import math
import random

import football_kit as FK
import golf_kit as G
import sets as S
import sets_school as K
from sets import Batch, mat

RED, BLUE, GOLD, WHITE, INK, WOOD = "#ff2d3d", "#2563eb", "#ffc21a", "#ffffff", "#141021", "#8a4b22"
QUILT = ("#ff4d5e", "#2f7df6", "#ffd21f", "#29c46a", "#a855f7", "#ff8c2b")


def _lib():
    return __import__("proplib")


def _write(k, body, loc, size, color, emit=0.0):
    t = K.text(body, (0, 0, 0), size, color, emit=emit)
    t.parent, t.location = k.root, loc
    return t


# ------------------------------------------------------------------ the hungry bed (front = +y; 6.6 wide, 8.6 long, the headboard 7 high)

def _tooth(k, x, y, z, h, up, r=0.42):
    k.cyl(r if up else 0.03, h, (x, y, z + (h / 2 if up else -h / 2)), "#fffdf2", r2=0.03 if up else r, sides=14, rough=0.25, bevel=0.0, emit=0.12)


def bed_low(k):
    for sx in (-1, 1):
        for y in (-3.6, 3.5):
            k.cyl(0.42, 0.9, (sx * 2.7, y, 0.45), WOOD, r2=0.52, sides=16)
            k.sphere(0.56, (sx * 2.7, y + 0.15, 0.25), WOOD, scale=(1, 1.35, 0.6))
        k.box((0.45, 8.4, 1.0), (sx * 3.1, 0, 1.3), WOOD, bevel=0.12)
    k.box((6.6, 0.5, 1.15), (0, 4.05, 1.35), WOOD, bevel=0.15)
    k.box((6.0, 8.0, 1.0), (0, 0, 1.95), "#eef2ff", bevel=0.25)
    k.box((5.5, 7.4, 0.08), (0, 0.1, 2.47), "#a3122c", bevel=0.02)                      # inside the mouth
    k.box((3.4, 5.2, 0.34), (0, 1.2, 2.55), "#ff6f91", bevel=0.16)                      # the tongue
    k.box((0.12, 4.4, 0.06), (0, 1.3, 2.74), "#e0456c", bevel=0.02)
    for i in range(7):
        _tooth(k, -2.55 + 0.85 * i, 3.75, 2.4, 0.95 if i % 2 else 0.75, True)
    for sx in (-1, 1):
        for i in range(4):
            _tooth(k, sx * 2.72, 2.6 - 1.4 * i, 2.4, 0.6, True, 0.34)
    k.box((7.0, 0.7, 5.8), (0, -4.35, 3.6), WOOD, bevel=0.25)                            # the headboard
    k.cyl(3.5, 0.7, (0, -4.35, 6.2), WOOD, rot=(90, 0, 0), sides=40)
    for sx in (-1, 1):
        k.sphere(0.6, (sx * 3.4, -4.35, 6.9), GOLD, rough=0.25)


def bed_lid(k):
    """The quilt is the upper jaw. Hinge at the origin; it lies along +y (8 long). Path pitch 0 = shut, 65 = wide open."""
    k.box((6.7, 8.0, 0.9), (0, 4.0, 0.75), "#ff4d5e", bevel=0.35)
    rng = random.Random(4)
    for i in range(5):
        for j in range(5):
            c = QUILT[(i * 2 + j * 3 + rng.randint(0, 1)) % 6]
            k.box((1.22, 1.46, 0.2), (-2.56 + 1.28 * i, 0.9 + 1.52 * j, 1.2), c, bevel=0.09, rough=0.95)
    for i in range(5):
        k.box((1.22, 0.2, 0.7), (-2.56 + 1.28 * i, 7.98, 0.76), QUILT[(i * 2 + 1) % 6], bevel=0.08, rough=0.95)
    k.box((5.8, 7.4, 0.1), (0, 4.0, 0.27), "#7a0c22", bevel=0.02)
    for i in range(6):
        _tooth(k, -2.2 + 0.88 * i, 7.62, 0.32, 0.9 if i % 2 else 0.7, False)
    for sx in (-1, 1):
        for i in range(4):
            _tooth(k, sx * 2.85, 6.4 - 1.4 * i, 0.32, 0.6, False, 0.34)


def bed_eyes(k, mood="mad"):
    """Big frog eyes that sit on the front edge of the quilt and always look at us (origin = the middle of that edge)."""
    for sx in (-1, 1):
        k.sphere(1.18, (sx * 1.5, 0, 1.0), WHITE, rough=0.15, emit=0.18)
        if mood == "sleep":
            k.sphere(1.24, (sx * 1.5, 0.02, 1.02), "#ff4d5e", rough=0.6)
            k.box((1.7, 0.2, 0.14), (sx * 1.5, 1.18, 0.75), INK, bevel=0.03)
            continue
        r = 0.36 if mood == "shock" else 0.55
        k.sphere(r, (sx * 1.38, 0.95 if mood != "shock" else 1.02, 0.95), INK, rough=0.1)
        k.sphere(0.17, (sx * 1.38 + 0.2, 1.42, 1.18), WHITE, emit=0.9)
        z, tilt = (2.55, 14) if mood == "shock" else (1.95, -22)
        k.box((2.0, 0.6, 0.42), (sx * 1.55, 0.75 if mood != "shock" else 0.4, z), "#5a1020", rot=(0, sx * tilt, 0), bevel=0.14)


def bed_eyes_shock(k):
    bed_eyes(k, "shock")


def bed_eyes_sleep(k):
    bed_eyes(k, "sleep")


def _leg(k, trouser, skin, sock, shoe, long_=False):
    """A leg along +y with the shoe at the end, toes up."""
    if long_:
        k.box((1.0, 1.5, 1.0), (0, 0.5, 0), trouser, bevel=0.1)
    else:
        k.box((1.0, 0.7, 1.0), (0, 0.1, 0), trouser, bevel=0.1)
        k.box((0.96, 0.9, 0.96), (0, 0.8, 0), skin, bevel=0.1)
    k.box((1.0, 0.45, 1.0), (0, 1.35, 0), sock, bevel=0.1)
    k.box((1.06, 0.62, 1.55), (0, 1.8, 0.24), shoe, bevel=0.16)
    k.box((1.1, 0.16, 1.62), (0, 2.14, 0.24), WHITE, bevel=0.06)


def leg_red(k):
    _leg(k, RED, "#A0704B", WHITE, GOLD)


def leg_farm(k):
    _leg(k, "#3f6fb0", "#EAB892", "#3f6fb0", "#6b3f1f", True)


def leg_purple(k):
    _leg(k, "#7c3aed", "#6B4430", "#7c3aed", INK)


def leg_orange(k):
    _leg(k, "#ff7a1a", "#F5CDB0", "#ff7a1a", INK)


# ------------------------------------------------------------------ things

def zzz(k):
    """Three Zs that climb to screen right."""
    for i, (x, z, q) in enumerate(((0.9, 0, 1.0), (-0.1, 1.1, 1.4), (-1.5, 2.5, 1.9))):
        _write(k, "Z", (x, 0, z), q, ("#bfe3ff", "#ffffff", "#ffe27a")[i], 1.4)


def night_table(k):
    k.box((2.6, 2.2, 0.35), (0, 0, 2.5), WOOD, bevel=0.1)
    k.box((2.2, 1.8, 1.1), (0, 0, 1.8), "#a45f30", bevel=0.08)
    k.sphere(0.16, (0, 0.98, 1.8), GOLD)
    for sx in (-1, 1):
        for sy in (-1, 1):
            k.box((0.3, 0.3, 1.4), (sx * 0.9, sy * 0.7, 0.7), WOOD, bevel=0.05)


def alarm_clock(k):
    """A red alarm clock with two bells, 3.3 high. A moon on its face: nobody can say for sure what time it showed."""
    k.cyl(1.25, 0.95, (0, 0, 1.55), RED, rot=(90, 0, 0), sides=44, rough=0.25, bevel=0.1)
    k.cyl(1.03, 0.06, (0, 0.49, 1.55), "#fffdf2", rot=(90, 0, 0), sides=40, bevel=0.0, emit=0.3)
    for i in range(12):
        a = math.radians(30 * i)
        k.box((0.09, 0.05, 0.2), (0.86 * math.sin(a), 0.54, 1.55 + 0.86 * math.cos(a)), INK, rot=(0, 30 * i, 0), bevel=0.0)
    k.cyl(0.42, 0.05, (0, 0.55, 1.55), "#ffd21f", rot=(90, 0, 0), sides=30, bevel=0.0, emit=0.4)
    k.cyl(0.38, 0.05, (-0.2, 0.57, 1.66), "#fffdf2", rot=(90, 0, 0), sides=30, bevel=0.0, emit=0.3)
    for sx in (-1, 1):
        k.sphere(0.56, (sx * 0.78, 0, 2.72), GOLD, scale=(1, 1, 0.72), rough=0.2)
        k.cyl(0.07, 0.4, (sx * 0.62, 0, 2.45), "#8a5a10", rot=(0, sx * 25, 0), sides=10)
        k.cyl(0.15, 0.6, (sx * 0.75, 0, 0.28), RED, rot=(0, sx * -28, 0), r2=0.2, sides=14)
    k.box((0.14, 0.14, 0.6), (0, 0, 3.0), "#334155", bevel=0.02)
    k.sphere(0.2, (0, 0, 3.32), "#334155")
    k.torus(0.42, 0.07, (0, 0, 3.4), "#334155", rot=(90, 0, 0), seg=22)


def straw_hat(k):
    c, d = "#f2cc5c", "#d9a93a"
    k.cyl(1.45, 0.14, (0, 0, 0.07), c, sides=40, rough=0.95, bevel=0.04)
    k.cyl(0.78, 0.7, (0, 0, 0.45), c, r2=0.64, sides=32, rough=0.95, bevel=0.1)
    k.cyl(0.8, 0.2, (0, 0, 0.26), RED, r2=0.76, sides=32)
    k.torus(1.42, 0.07, (0, 0, 0.08), d, seg=40)


def _spud(k, x, y, z, r, seed):
    g = random.Random(seed)
    k.sphere(r, (x, y, z), ("#c98f4e", "#b97e40", "#d6a062")[seed % 3], scale=(1.3, 0.95, 0.9), rough=0.95)
    for i in range(4):
        a, q = g.uniform(0, 6.28), g.uniform(-0.6, 0.6)
        k.sphere(r * 0.11, (x + 1.18 * r * math.cos(a) * math.cos(q), y + 0.88 * r * math.sin(a) * math.cos(q), z + 0.85 * r * math.sin(q)), "#8a5a2c", rough=1.0)


def potato(k):
    _spud(k, 0, 0, 0, 0.55, 0)


def potato_sack(k):
    k.sphere(1.25, (0, 0, 1.15), "#c9a468", scale=(1.05, 0.85, 1.0), rough=1.0)
    k.cyl(1.05, 1.2, (0, 0, 0.6), "#c9a468", r2=1.2, sides=26, rough=1.0, bevel=0.2)
    k.torus(0.92, 0.17, (0, 0, 2.12), "#b08a4e", seg=28, rough=1.0)
    for i, (x, y, z) in enumerate(((0, 0, 2.35), (0.55, 0.15, 2.15), (-0.55, 0.1, 2.18), (0.1, 0.45, 2.1), (-0.1, -0.4, 2.15), (0.15, 0.1, 2.75))):
        _spud(k, x, y, z, 0.4, i)


def money_bag(k):
    k.sphere(1.0, (0, 0, 0.95), "#d9b06a", scale=(1.05, 0.9, 0.95), rough=0.9)
    k.cyl(0.42, 0.45, (0, 0, 1.95), "#d9b06a", r2=0.72, sides=22, rough=0.9)
    k.torus(0.46, 0.1, (0, 0, 1.8), RED, seg=22)
    k.cyl(0.58, 0.06, (0, 0.9, 0.95), GOLD, rot=(90, 0, 0), sides=28, bevel=0.0, emit=0.2)
    _write(k, "$", (0, 0.97, 0.95), 0.9, INK)
    for i, x in enumerate((-0.3, 0.05, 0.34)):
        k.box((0.5, 0.06, 0.75), (x, 0.05 * i, 2.35), "#38c172", rot=(0, 14 * (i - 1), 0), bevel=0.01)


def _gate(k, word, c):
    for sx in (-1, 1):
        k.box((0.9, 0.9, 11.5), (sx * 8.3, 0, 5.75), c, bevel=0.12)
        k.box((2.0, 2.0, 0.6), (sx * 8.3, 0, 0.3), "#334155", bevel=0.12)
        k.sphere(0.8, (sx * 8.3, 0, 11.9), GOLD, rough=0.25)
    k.box((17.6, 0.5, 3.0), (0, 0, 10.0), c, bevel=0.12)
    for r in range(2):
        for i in range(22):
            k.box((0.8, 0.56, 0.36), (-8.4 + 0.8 * i, 0.02, 11.2 - 0.36 * r), INK if (i + r) % 2 else WHITE, bevel=0.0)
            k.box((0.8, 0.56, 0.36), (-8.4 + 0.8 * i, 0.02, 9.0 - 0.36 * r), WHITE if (i + r) % 2 else INK, bevel=0.0)
    _write(k, word, (0, 0.32, 9.95), 1.6, WHITE, 1.3)


def race_start(k):
    _gate(k, "START", BLUE)


def race_finish(k):
    _gate(k, "FINISH", RED)


def tape(k):
    k.box((15.6, 0.08, 0.5), (0, 0, 0), RED, bevel=0.0, emit=0.2)


def true_board(k):
    """The reveal: the real name and the year, golden frame, 13 wide."""
    for sx in (-1, 1):
        k.box((0.6, 0.6, 9.0), (sx * 5.6, -0.2, 0.0), WOOD, bevel=0.08)
    k.box((13.4, 0.7, 7.8), (0, -0.1, 7.6), GOLD, bevel=0.3, rough=0.25)
    k.box((12.6, 0.7, 7.0), (0, 0.08, 7.6), "#12265e", bevel=0.15)
    _write(k, "CLIFF YOUNG", (0, 0.5, 9.85), 1.55, "#ffe27a", 0.9)
    _write(k, "1983", (0, 0.5, 7.55), 2.5, WHITE, 0.9)
    _write(k, "SYDNEY TO MELBOURNE", (0, 0.5, 5.3), 0.88, "#bfe3ff", 0.8)


PROPS = {f.__name__: f for f in (bed_low, bed_lid, bed_eyes, bed_eyes_shock, bed_eyes_sleep, leg_red, leg_farm, leg_purple, leg_orange, zzz, night_table, alarm_clock, straw_hat, potato, potato_sack, money_bag, race_start, race_finish, tape, true_board)}


# ------------------------------------------------------------------ the road

def road(rng):
    S.plane("rr_grass", -900, -900, 900, 900, 0.0, G._turf("rough", "#58b531", 0.62))
    S.plane("rr_verge", -11, -900, 11, 200, 0.02, S._noise_mat("rr_verge", "#d9b27a", "#cfa468", scale=18.0, rough=1.0, bump=0.1))
    S.plane("rr_road", -8, -900, 8, 200, 0.035, S.asphalt_mat("rr_asphalt"))
    B = Batch("rr_lines")
    for sx in (-1, 1):
        B.box((sx * 7.3, -200, 0.05), (0.32, 700, 0.02), mat("rr_white", WHITE, 0.7))
    for i in range(60):
        B.box((0, 20 - 9 * i, 0.05), (0.36, 4.2, 0.02), mat("rr_white", WHITE, 0.7))
    post, rail = mat("rr_post", "#fbf7ee", 0.8), mat("rr_rail", "#f1e9d8", 0.8)
    for sx in (-1, 1):                                                                # white fences on both sides
        for i in range(32):
            B.box((sx * 13.5, 4 - 6 * i, 1.3), (0.4, 0.4, 2.6), post)
        for z in (1.0, 1.95):
            B.box((sx * 13.5, -90, z), (0.18, 192, 0.34), rail)
    soil, leaf = mat("rr_soil", "#8a5a34", 1.0), mat("rr_leaf", "#2f9e44", 0.9)
    for r in range(9):                                                                # the potato field: rows of soil with plants
        x = 18 + 3.4 * r
        B.box((x, -52, 0.25), (2.0, 96, 0.5), soil)
        for i in range(20):
            y = -6 - 4.8 * i
            for (dx, dy, q) in ((0, 0, 1.0), (0.45, 0.3, 0.7), (-0.45, -0.2, 0.75)):
                B.box((x + dx, y + dy, 0.5 + q * 0.45), (q, q, q * 0.95), leaf, rng.uniform(0, 80))
    cols = ("#ffd9a8", "#bfe3ff", "#ffc9d6", "#fff0b8")
    rf = ("#3b6fb6", "#c4503f", "#5a8f3a", "#7a5aa0")
    for n, (x, y) in enumerate(((-34, -46), (-52, -72), (-32, -96), (46, -124), (-56, -130), (34, -160), (-30, -165), (62, -60))):
        B.box((x, y, 4), (13, 10, 8), mat("th%d" % (n % 4), cols[n % 4], 0.8))
        B.box((x, y + 5.1, 2.2), (2.4, 0.4, 4.4), mat("lot_door", "#7c4a24", 0.7))
        for sx in (-4, 4):
            B.box((x + sx, y + 5.1, 4.6), (2.4, 0.4, 2.2), mat("lot_win", "#9ad8ff", 0.2))
        for i in range(5):
            B.box((x, y, 8.4 + i * 0.95), (14.6 - i * 2.9, 11.8 - i * 2.3, 1.0), mat("thr%d" % (n % 4), rf[n % 4], 0.8))
    B.build()
    G._flowers(rng, [(-17, -6, 6), (-18, -24, 7), (-17, -44, 7)])
    G._trees(rng, lambda x, y: abs(x) < 24 or (0 < x < 54 and y > -104) or y > 14 or any(abs(x - a) < 13 and abs(y - b) < 12 for a, b in ((-34, -46), (-52, -72), (62, -60))))
    k = _lib().Kit("rr_hills")
    for (x, y, a, b, h, c) in ((-130, -330, 120, 40, 34, "#5fae4a"), (120, -350, 140, 40, 42, "#4f9e48"), (-20, -430, 150, 40, 30, "#6fb85a"), (260, -300, 110, 40, 34, "#5fae4a"), (-280, -290, 110, 40, 36, "#4f9e48")):
        k.sphere(1.0, (x, y, -3), c, scale=(a, b, h), rough=1.0)
