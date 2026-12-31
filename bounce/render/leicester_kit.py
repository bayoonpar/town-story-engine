"""Kit for the true story "The Shrinking Team" (examples/leicester): tiny footballers against giants.

Sets (actors round the origin, camera on +y):
  lei_pitch    the town pitch on match day, without the broken clock of "Sent Off"
  lei_snow     the same pitch at Christmas, under snow
  lei_lounge   a living room at night: sofa (seats sofa1 to sofa3, y -5), rug, window with the moon. Put a tv_* prop at (-9.6, -0.6), yaw -60.
  lei_rink     an ice rink with a crowd: skate along x, finish line at x -9
Props: giant_leg (a giant's football boot, sock and leg, toe to screen right), team_shoe (a sneaker people can stand in: opening x -0.5..2.9),
league_low / league_top (US at the bottom / at the top), odds_board (5000-1), big_pizza (flat, 6.6 wide), xmas_tree, snowfall, trophy,
tv_00 tv_20 tv_21 tv_22 tv_end, team_house + team_house_roof (the roof is a separate thing), reveal_board, gold_medal.
"""
import math
import random

import football_kit as F
import golf_kit as G
import sets as S
import sets_school as K
from sets import Batch, cutaway, emit_mat, mat, plane

PURPLE, YEL, ORANGE, NAVY, INK, GOLD, WHITE = "#7c3aed", "#ffd21f", "#ff7a1a", "#16305c", "#1d2027", "#ffc21a", "#ffffff"


def _txt(k, body, loc, size, color, emit=0.0):
    o = K.text(body, loc, size, color, emit=emit)
    o.parent = k.root
    return o


# ------------------------------------------------------------------ props: the giants

def giant_leg(k):
    """Boot 5.6 long (toe toward -x = screen right), 2.6 wide, the leg goes up to z 17."""
    k.box((5.6, 2.6, 0.5), (0, 0, 0.75), "#f8fafc", bevel=0.15)
    k.box((5.3, 2.5, 1.1), (0, 0, 1.5), INK, bevel=0.35, rough=0.35)
    k.box((2.9, 2.4, 1.3), (1.1, 0, 2.5), INK, bevel=0.35, rough=0.35)
    for x in (-2.2, -0.9, 0.9, 2.2):
        for y in (-0.8, 0.8):
            k.cyl(0.26, 0.55, (x, y, 0.27), "#cbd5e1", r2=0.34, sides=12)
    for i in range(4):
        k.box((0.22, 1.7, 0.16), (-0.35 - i * 0.42, 0, 2.12 - i * 0.02), WHITE, bevel=0.05)
    for sy in (-1, 1):
        for i in range(3):
            k.box((0.3, 0.06, 1.3), (0.2 + i * 0.6, sy * 1.26, 1.6), ORANGE, rot=(0, 24, 0), bevel=0.02)
    k.box((2.3, 2.3, 6.4), (1.2, 0, 6.2), ORANGE, bevel=0.2, rough=0.8)
    for z in (8.3, 9.0):
        k.box((2.42, 2.42, 0.34), (1.2, 0, z), WHITE, bevel=0.06, rough=0.8)
    k.box((2.2, 2.2, 3.4), (1.2, 0, 11.0), "#f5cdb0", bevel=0.2, rough=0.7)
    k.box((3.0, 3.0, 24.6), (1.2, 0, 24.8), NAVY, bevel=0.25, rough=0.8)


def team_shoe(k):
    """A lost sneaker, 7.4 long, toe toward -x. Hollow: people stand at x -0.4 .. 2.8."""
    R, D = "#ef4444", "#7f1d1d"
    k.box((7.6, 3.2, 0.7), (0, 0, 0.35), WHITE, bevel=0.25)
    k.box((7.64, 3.24, 0.14), (0, 0, 0.42), "#93c5fd", bevel=0.02)
    k.box((2.9, 3.0, 1.35), (-2.2, 0, 1.25), R, bevel=0.5)
    k.sphere(1.5, (-3.1, 0, 0.85), WHITE, scale=(0.55, 0.98, 0.75))
    k.box((4.6, 0.36, 2.3), (1.35, 1.36, 1.7), R, bevel=0.14)
    k.box((4.6, 0.36, 2.3), (1.35, -1.36, 1.7), R, bevel=0.14)
    k.box((0.42, 3.0, 2.9), (3.55, 0, 2.0), R, bevel=0.16)
    k.box((4.2, 2.4, 0.1), (1.3, 0, 0.75), D, bevel=0)
    k.box((0.8, 2.2, 1.7), (-1.0, 0, 2.2), "#ffd9d9", rot=(0, -28, 0), bevel=0.2)
    for sy in (-1, 1):
        k.box((3.0, 0.1, 0.5), (1.5, sy * 1.55, 1.7), WHITE, rot=(0, 16, 0), bevel=0.05)
    for i in range(3):
        k.box((0.2, 2.6, 0.16), (-1.4 - i * 0.55, 0, 2.0 - i * 0.07), WHITE, bevel=0.05)


# ------------------------------------------------------------------ props: numbers

LOW = ((1, "GIANTS"), (2, "BIG BOOTS"), (3, "TALL TOWN"), (18, "WOBBLERS"), (19, "SLEEPY FC"), (20, "US"))
TOP = ((1, "US"), (2, "GIANTS"), (3, "BIG BOOTS"), (4, "TALL TOWN"), (19, "WOBBLERS"), (20, "SLEEPY FC"))


def _league(k, rows, snow=False):
    """A wooden league table, 9 wide, 11.6 tall; the lowest row is at z 1.9, the highest at z 8.4."""
    for sx in (-1, 1):
        k.box((0.5, 0.5, 11.0), (sx * 4.2, -0.3, 5.5), "#8a5a34", bevel=0.08, rough=0.8)
    k.box((9.0, 0.5, 10.4), (0, 0, 6.2), "#c98a4b", bevel=0.15, rough=0.8)
    k.box((8.6, 0.3, 1.9), (0, 0.2, 10.1), INK, bevel=0.12)
    _txt(k, "LEAGUE", (0, 0.42, 10.08), 1.5, YEL, 0.5)
    for i, (n, name) in enumerate(rows):
        z, us = 8.4 - i * 1.3, name == "US"
        k.box((8.3, 0.24, 1.14), (0, 0.24 + 0.1 * us, z), PURPLE if us else ("#fff7e6" if i % 2 else "#ffe9c2"), bevel=0.06, emit=0.25 if us else 0)
        c = WHITE if us else "#3a2416"
        k.cyl(0.5, 0.1, (3.45, 0.42 + 0.1 * us, z), GOLD if us else "#e7c48c", rot=(90, 0, 0), bevel=0.02)
        _txt(k, str(n), (3.45, 0.52 + 0.1 * us, z), 0.72, INK)
        o = _txt(k, name, (-0.55, 0.42 + 0.1 * us, z), 1.12 if us else 0.86, YEL if us else c)
    if snow:
        k.box((9.6, 1.1, 0.5), (0, 0, 11.6), WHITE, bevel=0.22, rough=0.9)
        for x, w in ((-3.4, 1.6), (0.4, 2.4), (3.4, 1.4)):
            k.sphere(0.8, (x, 0.1, 11.85), WHITE, scale=(w, 0.7, 0.5), rough=0.9)


def league_low(k):
    _league(k, LOW, snow=True)


def league_top(k):
    _league(k, TOP)
    for x, z in ((-4.3, 11.4), (4.3, 11.4)):
        for i in range(5):
            a = 2 * math.pi * i / 5
            k.sphere(0.3, (x + 0.42 * math.cos(a), 0.3, z + 0.42 * math.sin(a)), "#ff9dcf", rough=0.8)
        k.sphere(0.26, (x, 0.5, z), YEL)


def odds_board(k):
    """The big board: 5000-1. 15 wide, 9 tall, the legs go 5 below z 0, so it can be lifted."""
    for sx in (-1, 1):
        k.box((0.8, 0.8, 9.0), (sx * 5.5, -0.2, -0.9), "#64748b", bevel=0.1)
    k.box((15.8, 0.9, 8.4), (0, -0.2, 7.0), YEL, bevel=0.4, rough=0.5)
    k.box((15.0, 1.1, 7.6), (0, 0, 7.0), "#11141c", bevel=0.35, rough=0.4)
    _txt(k, "CHANCE OF WINNING", (0, 0.62, 9.65), 1.15, WHITE, 0.8)
    _txt(k, "5000-1", (0, 0.62, 6.5), 4.3, "#ff9a1f", 1.6)
    for i in range(16):
        x = -7.0 + i * 14.0 / 15
        for z in (3.55, 10.45):
            k.sphere(0.16, (x, 0.6, z), "#fff3b0", emit=2.0)


def reveal_board(k):
    """The reveal: the club's name and the year in plain letters (no badge). 13.6 wide, 10 tall."""
    for sx in (-1, 1):
        k.box((0.8, 0.8, 10.0), (sx * 5.0, -0.2, -0.3), "#64748b", bevel=0.1)
    k.box((14.0, 0.8, 10.2), (0, -0.2, 8.0), GOLD, bevel=0.4, rough=0.35)
    k.box((13.2, 1.0, 9.4), (0, 0, 8.0), "#1b1240", bevel=0.35, rough=0.5)
    _txt(k, "LEICESTER", (0, 0.56, 11.0), 2.2, WHITE, 1.2)
    _txt(k, "CITY", (0, 0.56, 8.7), 2.2, WHITE, 1.2)
    _txt(k, "2016", (0, 0.56, 5.6), 3.3, YEL, 1.6)
    for i in range(14):
        x = -6.1 + i * 12.2 / 13
        for z in (3.75, 12.25):
            k.sphere(0.15, (x, 0.55, z), "#fff3b0", emit=2.0)


# ------------------------------------------------------------------ props: things

def big_pizza(k):
    k.cyl(3.0, 0.3, (0, 0, 0.18), "#e0a458", sides=40, rough=0.8)
    k.torus(3.0, 0.32, (0, 0, 0.32), "#c9863c", rough=0.8, seg=40)
    k.cyl(2.8, 0.1, (0, 0, 0.36), "#d6402b", sides=40, bevel=0)
    k.cyl(2.65, 0.1, (0, 0, 0.42), "#ffd25e", sides=40, bevel=0.02, rough=0.6)
    for (x, y) in ((0.2, 0.1), (1.6, 0.6), (-1.5, 0.8), (0.4, 1.9), (-0.7, -1.4), (1.3, -1.3), (-2.0, -0.7), (-0.6, 0.95)):
        k.cyl(0.42, 0.1, (x, y, 0.5), "#c0392b", sides=20, bevel=0.03)
    for i in range(10):
        a = i * 2.4
        r = 0.7 + 0.18 * i
        k.box((0.42, 0.22, 0.08), (r * math.cos(a), r * math.sin(a), 0.5), "#3f9b3a", rot=(0, 0, i * 47), bevel=0.03)


def xmas_tree(k):
    k.cyl(0.5, 1.4, (0, 0, 0.7), "#7a4a24", sides=10)
    for i, (r, z) in enumerate(((3.2, 2.2), (2.6, 4.0), (1.9, 5.7), (1.2, 7.2))):
        k.cyl(r, 2.3, (0, 0, z), "#1f8a4c", r2=r * 0.35, sides=9, rough=0.9)
        k.cyl(r * 0.52, 0.35, (0, 0, z + 0.92), WHITE, r2=r * 0.38, sides=9, rough=0.9)
        for j in range(6):
            a = 2 * math.pi * (j + 0.5 * i) / 6
            k.sphere(0.26, (r * 0.86 * math.cos(a), r * 0.86 * math.sin(a), z - 0.75), ("#ef4444", YEL, "#38bdf8")[(i + j) % 3], emit=0.7)
    for a in range(5):
        k.box((0.34, 0.22, 1.5), (0, 0, 8.9), GOLD, rot=(0, a * 36, 0), emit=0.9, bevel=0.03)


def snowfall(k):
    """Snowflakes in a block 34 wide, 24 deep, 46 high: let the path carry it down."""
    rng, B, m = random.Random(4), Batch("lei_flakes"), mat("lei_flake", WHITE, 0.9, 0.5)
    for _ in range(520):
        s = rng.uniform(0.12, 0.26)
        B.box((rng.uniform(-17, 17), rng.uniform(-20, 4), rng.uniform(0, 46)), (s, s, s), m, rng.uniform(0, 90))
    for o in B.build(shadows=False) or []:
        o.parent = k.root


def trophy(k):
    """A made-up golden cup, 5 tall."""
    k.cyl(1.25, 0.7, (0, 0, 0.35), "#3b2a63", sides=28, bevel=0.08)
    k.cyl(0.95, 0.4, (0, 0, 0.9), GOLD, r2=0.5, sides=28, rough=0.2, emit=0.25)
    k.cyl(0.32, 1.0, (0, 0, 1.5), GOLD, sides=20, rough=0.2, emit=0.25)
    k.sphere(0.5, (0, 0, 1.6), GOLD, scale=(1, 1, 0.6), rough=0.2)
    k.cyl(0.55, 2.2, (0, 0, 3.0), GOLD, r2=1.55, sides=32, rough=0.2, emit=0.25)
    k.torus(1.55, 0.14, (0, 0, 4.1), "#ffe27a", rough=0.2)
    k.cyl(1.42, 0.06, (0, 0, 4.06), "#a86f00", sides=32, bevel=0)
    for sx in (-1, 1):
        k.torus(0.72, 0.15, (sx * 1.65, 0, 3.15), GOLD, rot=(90, 0, 0), rough=0.2, emit=0.25)
    _txt(k, "1", (0, 1.32, 3.1), 1.5, "#7a4a00")


def gold_medal(k):
    """A giant gold medal on its ribbon, 4.4 wide; the middle of the medal is at z 2.2."""
    for sx in (-1, 1):
        k.box((0.9, 0.12, 4.6), (sx * 1.0, -0.05, 6.0), ("#ef4444", "#2563eb")[sx > 0], rot=(0, sx * 24, 0), bevel=0.03)
    k.cyl(2.2, 0.4, (0, 0, 2.2), GOLD, rot=(90, 0, 0), sides=40, rough=0.2, emit=0.15)
    k.torus(2.0, 0.2, (0, 0.18, 2.2), "#ffe27a", rot=(90, 0, 0), rough=0.2, seg=40)
    _txt(k, "1", (0, 0.24, 2.2), 2.6, "#8a5a00")


def _tv(k, big, small, joy=0):
    """A television on a low stand: 8.6 wide, 7.2 tall. The screen's middle is at z 4.3."""
    k.box((9.0, 2.0, 1.4), (0, -0.2, 0.7), "#8a5a34", bevel=0.1, rough=0.7)
    k.box((8.6, 0.4, 5.4), (0, 0, 4.3), "#0f1116", bevel=0.12, rough=0.3)
    k.box((8.0, 0.1, 4.8), (0, 0.2, 4.3), "#3fae3a", bevel=0, emit=0.75)
    k.box((8.0, 0.12, 1.25), (0, 0.21, 6.05), "#7dd3fc", bevel=0, emit=0.6)
    k.box((8.0, 0.13, 0.08), (0, 0.22, 3.3), WHITE, bevel=0, emit=0.8)
    for i, x in enumerate((3.2, 2.0, -2.0, -3.2)):                                 # little players
        c, up = ("#94a3b8", "#94a3b8", "#14b8a6", "#14b8a6")[i], (joy > 0 and i < 2) or (joy < 0 and i > 1)
        k.box((0.5, 0.14, 0.7), (x, 0.24, 2.95 + 0.2 * up), c, bevel=0.03, emit=0.6)
        k.box((0.34, 0.14, 0.34), (x, 0.24, 3.5 + 0.2 * up), "#ffd9b8", bevel=0.03, emit=0.6)
        k.box((0.4, 0.14, 0.5), (x, 0.24, 2.35 + 0.2 * up), INK, bevel=0.02)
        for sx in (-1, 1):
            k.box((0.16, 0.14, 0.6), (x + sx * 0.36, 0.24, (3.45 if up else 2.95) + 0.2 * up), c, bevel=0.02, emit=0.6)
    k.box((4.6, 0.16, 1.9), (0, 0.24, 4.75), "#11141c", bevel=0.1, emit=0.2)
    _txt(k, big, (0, 0.36, 4.72), 1.75 if len(big) < 7 else 1.05, YEL, 1.8)
    k.box((7.2, 0.16, 0.85), (0, 0.24, 6.2), PURPLE, bevel=0.08, emit=0.4)
    _txt(k, small, (0, 0.36, 6.18), 0.62, WHITE, 1.6)


def tv_00(k):
    _tv(k, "0 - 0", "2ND PLACE v THE OTHERS")


def tv_20(k):
    _tv(k, "2 - 0", "2ND PLACE v THE OTHERS", 1)


def tv_21(k):
    _tv(k, "2 - 1", "2ND PLACE v THE OTHERS", -1)


def tv_22(k):
    _tv(k, "2 - 2", "2ND PLACE v THE OTHERS", -1)


def tv_end(k):
    _tv(k, "2 - 2", "FULL TIME", -1)


HOUSE, ROOF = "#ffe6bd", "#e2493b"


def team_house(k):
    """The teammate's house without its roof, hollow: 21 wide, 13 deep, walls 7.4 high, windows lit by the television."""
    for (sz, loc) in (((21, 0.6, 7.4), (0, 6.2, 3.7)), ((21, 0.6, 7.4), (0, -6.2, 3.7)), ((0.6, 13, 7.4), (10.2, 0, 3.7)), ((0.6, 13, 7.4), (-10.2, 0, 3.7))):
        k.box(sz, loc, HOUSE, bevel=0.06, rough=0.8)
    k.box((21.4, 13.4, 0.5), (0, 0, 0.25), "#b9a58a", bevel=0.1, rough=0.9)
    k.box((3.5, 0.3, 5.6), (0, 6.5, 2.9), WHITE, bevel=0.05)
    k.box((2.8, 0.34, 5.1), (0, 6.56, 2.7), "#2f7df6", bevel=0.05)
    k.sphere(0.18, (0.95, 6.85, 2.7), GOLD)
    k.box((4.6, 2.4, 0.4), (0, 7.4, 0.2), "#cfc6b4", bevel=0.08)
    for sx in (-1, 1):
        k.box((5.2, 0.3, 3.6), (sx * 6.0, 6.5, 4.3), WHITE, bevel=0.05)
        k.box((4.6, 0.34, 3.0), (sx * 6.0, 6.54, 4.3), "#8fd8ff", bevel=0.02, emit=1.5)
        k.box((0.18, 0.4, 3.0), (sx * 6.0, 6.58, 4.3), WHITE, bevel=0)
        k.box((5.4, 0.9, 0.7), (sx * 6.0, 6.8, 2.2), "#8a5a34", bevel=0.06)
        for i in range(7):
            k.sphere(0.4, (sx * 6.0 - 2.1 + i * 0.7, 6.95, 2.75), ("#ff5d8f", YEL, "#b388ff")[i % 3], rough=0.8)


def team_house_roof(k):
    """Its roof: put it at z 7.4 to close the house."""
    n = 6
    for i in range(n):
        k.box((23.0 - i * 3.4, 15.0 - i * 2.2, 0.92), (0, 0, 0.45 + i * 0.9), ROOF if i % 2 == 0 else "#cf3d31", bevel=0.08, rough=0.8)
    k.box((2.0, 2.0, 4.4), (5.6, -1.5, 4.6), "#b0604a", bevel=0.08)
    k.box((2.4, 2.4, 0.5), (5.6, -1.5, 6.8), "#8f4a38", bevel=0.08)


PROPS = {f.__name__: f for f in (giant_leg, team_shoe, league_low, league_top, odds_board, reveal_board, big_pizza, xmas_tree, snowfall, trophy, gold_medal, tv_00, tv_20, tv_21,
                                 tv_22, tv_end, team_house, team_house_roof)}


# ------------------------------------------------------------------ sets

def _quiet_clock(fn):
    """The football pitch without the never-ending clock of the series "Sent Off"."""
    old, F._clock = F._clock, lambda *a: None
    try:
        return fn()
    finally:
        F._clock = old


def pitch(rng, snow=False):
    _quiet_clock(lambda: F.pitch(rng))
    if not snow:
        return
    plane("lei_snow", -64, -26, 64, 70, 0.02, S._noise_mat("lei_snowm", "#ffffff", "#e6f0ff", scale=3.0, rough=0.95, bump=0.15, detail=3))
    plane("lei_snow2", -400, 70, 400, 400, 0.02, mat("lei_snowf", "#f4f8ff", 0.95))
    B, w = Batch("lei_drifts"), mat("lei_drift", WHITE, 0.95)
    for i in range(34):
        x, y = rng.uniform(-30, 30), rng.uniform(-24.5, -9)
        if abs(x) > 9:
            r = rng.uniform(0.8, 2.2)
            B.cone((x, y, 0), r, r * 0.45, r * 0.5, w, 9, rng.uniform(0, 90))
    B.box((0, -20, 7.15), (13.4, 0.7, 0.35), w)
    B.box((18, -23.6, 7.4), (12.6, 3.2, 0.5), w)
    B.build()


def lounge(rng, lk):
    X0, X1, Y0, Y1, H = -16.0, 14.0, -10.0, 13.0, 12.0
    plane("ll_floor", X0 - 30, Y0 - 30, X1 + 30, Y1 + 30, 0.0, S._noise_mat("ll_planks", "#b9804a", "#a56d3b", scale=6.0, rough=0.5, bump=0.1, detail=2))
    wall, wain, trim = mat("ll_wall", "#5fb3a8", 0.85), mat("ll_wain", "#3d8a80", 0.7), mat("ll_trim", "#fff8ec", 0.5)

    def group(name, c, size, p, n, extra=None):
        B = Batch(name)
        B.box((c[0], c[1], 1.6), (size[0], size[1], 3.2), wain)
        B.box((c[0], c[1], 3.2 + (H - 3.2) / 2), (size[0], size[1], H - 3.2), wall)
        if extra:
            extra(B)
        cutaway(B.build(), p, n)

    def back(B):
        B.box((-1.5, Y0 + 0.3, 7.6), (6.6, 0.2, 5.0), trim)                          # a window with the moon
        B.box((-1.5, Y0 + 0.42, 7.6), (6.0, 0.1, 4.4), emit_mat("ll_night", "#24377f", 0.9))
        B.box((-0.2, Y0 + 0.5, 8.4), (1.3, 0.06, 1.3), emit_mat("ll_moon", "#fff6d0", 2.5))
        for (x, z) in ((-3.6, 8.9), (-2.4, 6.9), (0.9, 6.6), (-3.3, 7.3)):
            B.box((x, Y0 + 0.5, z), (0.16, 0.06, 0.16), emit_mat("ll_star", "#ffffff", 2.0))
        B.box((-1.5, Y0 + 0.56, 7.6), (0.2, 0.1, 4.4), trim)
        flags(0, Y0 + 0.4, True)(B)
        for (x, c) in ((6.4, "#ffd21f"), (9.8, "#ff7a90"), (-8.6, "#7c3aed")):        # pictures: a ball, a boot, a star
            B.box((x, Y0 + 0.3, 7.6), (2.6, 0.2, 3.0), trim)
            B.box((x, Y0 + 0.42, 7.6), (2.1, 0.1, 2.5), mat("ll_pic" + c, c, 0.6))
            B.box((x, Y0 + 0.5, 7.6), (1.0, 0.1, 1.0), mat("ll_picw", "#ffffff", 0.6), 0)

    def flags(x, y, along):                                                             # a string of party flags
        def f(B):
            for i in range(14):
                q = -13 + i * 2.0
                B.box((q if along else x, y if along else q + 1.0, 10.3 - 0.35 * abs(math.sin(i * 0.9))), (1.1, 0.12, 1.1) if along else (0.12, 1.1, 1.1), mat("ll_flag%d" % (i % 4), (PURPLE, YEL, "#ff5fa8", WHITE)[i % 4], 0.8))
        return f

    def side(B):
        flags(X0 + 0.4, 0, False)(B)
        for (y, c) in ((-6.0, "#ff7a90"), (-1.6, "#ffd21f"), (3.0, "#38bdf8")):
            B.box((X0 + 0.3, y, 7.0), (0.2, 3.0, 3.0), trim)
            B.box((X0 + 0.42, y, 7.0), (0.1, 2.5, 2.5), mat("ll_pics" + c, c, 0.6))

    group("ll_back", ((X0 + X1) / 2, Y0 - 0.25), (X1 - X0, 0.5), (0, Y0, 0), (0, 1, 0), back)
    group("ll_front", ((X0 + X1) / 2, Y1 + 0.25), (X1 - X0, 0.5), (0, Y1, 0), (0, -1, 0))
    group("ll_left", (X0 - 0.25, (Y0 + Y1) / 2), (0.5, Y1 - Y0), (X0, 0, 0), (1, 0, 0), side)
    group("ll_right", (X1 + 0.25, (Y0 + Y1) / 2), (0.5, Y1 - Y0), (X1, 0, 0), (-1, 0, 0))
    B, sofa, cush = Batch("ll_sofa"), mat("ll_sofam", "#ff7a59", 0.95), mat("ll_cush", "#ff9478", 0.95)
    B.box((0, -5.6, 0.75), (13.4, 3.6, 1.1), sofa)
    B.box((0, -7.2, 2.6), (13.4, 1.1, 4.4), sofa)
    for sx in (-1, 1):
        B.box((sx * 6.9, -5.6, 1.5), (1.2, 3.8, 2.8), sofa)
    for x in (-4.0, 0.0, 4.0):
        B.box((x, -5.3, 1.35), (3.8, 3.2, 0.42), cush)
        B.box((x, -6.55, 3.1), (3.7, 0.5, 2.6), cush)
    for x in (-6.0, 6.0):
        for y in (-7.0, -4.2):
            B.box((x, y, 0.12), (0.4, 0.4, 0.24), mat("ll_leg", "#5a3820", 0.6))
    B.build()
    R = Batch("ll_rug")
    R.cone((-0.5, -0.4, 0.0), 6.6, 6.6, 0.05, mat("ll_rug1", "#7c3aed", 0.95), 40)
    R.cone((-0.5, -0.4, 0.02), 5.5, 5.5, 0.05, mat("ll_rug2", "#ffe9a8", 0.95), 40)
    R.cone((-0.5, -0.4, 0.04), 3.2, 3.2, 0.05, mat("ll_rug3", "#7c3aed", 0.95), 40)
    R.box((11.0, -7.6, 1.1), (2.4, 2.4, 2.2), mat("ll_side", "#8a5a34", 0.7))             # side table and lamp
    R.cone((11.0, -7.6, 2.2), 0.5, 0.25, 1.6, mat("ll_lampb", "#38bdf8", 0.4), 16)
    R.cone((11.0, -7.6, 3.7), 1.3, 0.85, 1.6, emit_mat("ll_shade", "#ffd58a", 2.6), 20)
    R.cone((-13.2, -7.4, 0.0), 0.9, 1.2, 1.7, mat("ll_pot", "#ef4444", 0.7), 16)           # a plant
    for i in range(9):
        a = i * 0.7
        R.cone((-13.2 + 0.7 * math.cos(a), -7.4 + 0.7 * math.sin(a), 1.6 + 0.25 * (i % 4)), 0.75, 0.05, 2.6, mat("ll_leaf%d" % (i % 2), ("#2f9e44", "#51cf66")[i % 2], 0.8), 6, a)
    R.build()
    C = Batch("ll_ceiling")
    C.box((0, 0, H + 0.2), (X1 - X0 + 60, Y1 - Y0 + 60, 0.4), emit_mat("ll_ceil", "#f7d9b0", 0.62))
    cutaway(C.build(shadows=False), (0, 0, H), (0, 0, -1))
    K.area_light((0, 0.0, H - 0.4), (9.0, 9.0), 1150.0, "#ffe2bd", shadow=True, square=True)
    K.area_light((0, 9.0, 8.0), (16.0, 6.0), 520.0, "#cfe3ff", shadow=False, rot=(math.radians(-60), 0, 0))
    S.point((-10.5, -5.5, 8.5), "#ffdcb0", 700.0, 1.2)
    S.point((11.0, -6.6, 5.2), "#ffcf8a", 420.0, 1.0)


def rink(rng, lk):
    plane("lr_ground", -400, -400, 400, 400, -0.02, mat("lr_ground", "#c7d2e6", 0.9))
    plane("lr_ice", -90, -12, 90, 26, 0.0, S._noise_mat("lr_icem", "#e9f6ff", "#cfe9fb", scale=1.2, rough=0.16, bump=0.02, detail=3))
    B = Batch("lr_marks")
    for (y, c) in ((-7.5, "#2563eb"), (7.5, "#2563eb")):
        B.box((0, y, 0.02), (180, 0.35, 0.03), mat("lr_line" + c, c, 0.5))
    for i in range(20):                                                              # scratches of the skates
        B.box((rng.uniform(-40, 40), rng.uniform(-7, 7), 0.012), (rng.uniform(4, 12), 0.07, 0.02), mat("lr_scr", "#ffffff", 0.6), rng.uniform(-9, 9))
    for i in range(2):                                                               # the finish line
        for j in range(16):
            B.box((-9.5 + i * 0.9, -7.0 + j * 0.93, 0.03), (0.9, 0.93, 0.03), mat("lr_chk%d" % ((i + j) % 2), ("#111827", "#ffffff")[(i + j) % 2], 0.5))
    B.build()
    W = Batch("lr_boards")
    cols = ("#ef4444", "#2563eb", "#ffd21f", "#7c3aed", "#0f9d6b", "#ff7a1a")
    for i in range(16):
        W.box((-72 + i * 9.6, -12.3, 1.5), (9.4, 0.6, 3.0), mat("lr_pad" + cols[i % 6], cols[i % 6], 0.6))
        W.box((-72 + i * 9.6, -12.3, 3.1), (9.6, 0.8, 0.3), mat("lr_rail", "#ffffff", 0.4))
    W.build()
    F._stand(rng, rows=9, half=62, y0=-15.0, clock=False)


def build(name, rng, lk):
    if name in ("lei_pitch", "lei_snow"):
        pitch(rng, name == "lei_snow")
    else:
        dict(lei_lounge=lounge, lei_rink=rink)[name](rng, lk)
