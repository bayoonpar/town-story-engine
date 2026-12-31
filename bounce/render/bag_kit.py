"""Things for the true golf story of 1913 (examples/ouimet): the old golf bag, giant legs, the rule board, the score board, cups, the calendar."""
import math

import golf_kit as G

WOOD, DARK, CREAM, GOLD, RED = "#8a5a34", "#6b4226", "#fff3d6", "#ffc928", "#e0202e"


def _bag(k, ox=0.0, oy=0.0, oz=0.0, tilt=0.0):
    """A canvas bag with seven old wooden clubs, 7.4 high; tilt leans it to one side (degrees about y)."""
    s, c = math.sin(math.radians(tilt)), math.cos(math.radians(tilt))
    at = lambda x, y, z: (ox + x * c + z * s, oy + y, oz - x * s + z * c)  # noqa: E731
    r = (0, tilt, 0)
    k.cyl(0.78, 4.4, at(0, 0, 2.3), "#d9a45b", rot=r, sides=28, rough=0.9)
    for z, h, col in ((0.25, 0.5, DARK), (2.4, 0.3, DARK), (4.4, 0.45, DARK)):
        k.cyl(0.86, h, at(0, 0, z), col, rot=r, sides=28, rough=0.6)
    k.box((0.9, 0.5, 1.5), at(0, 0.85, 1.4), "#c18a42", rot=r, bevel=0.15, rough=0.9)
    k.box((0.96, 0.56, 0.4), at(0, 0.87, 2.05), DARK, rot=r, bevel=0.12)
    for i in range(7):
        a = 2 * math.pi * i / 7
        x, y, top = 0.45 * math.cos(a), 0.45 * math.sin(a), 6.2 + 0.35 * (i % 3)
        k.cyl(0.07, top - 3.6, at(x, y, (top + 3.6) / 2), "#a8743e", rot=r, sides=10, bevel=0.0)
        if i % 2:
            k.box((0.85, 0.34, 0.42), at(x + 0.22, y, top), DARK, rot=r, bevel=0.14, rough=0.35)
        else:
            k.box((0.16, 0.5, 0.75), at(x, y, top), "#dfe5ec", rot=r, bevel=0.05, rough=0.25)


def golf_bag(k):
    _bag(k)


def bag_back(k):                                             # worn: the origin is the ground under the caddie, the bag hangs behind him
    _bag(k, -0.9, -1.35, 0.6, 14)
    k.box((0.26, 0.12, 3.1), (0.15, 0.62, 2.9), DARK, rot=(0, 34, 0), bevel=0.04)


def _leg(k, cloth, line, shoe, sole):
    """A giant golfer's shoe and trouser leg, 30 high; the toe points at the camera."""
    k.box((3.7, 7.0, 0.55), (0, 0.9, 0.28), sole, bevel=0.2, rough=0.8)
    k.box((3.5, 4.4, 1.9), (0, -0.4, 1.4), shoe, bevel=0.5, rough=0.35)
    k.box((3.4, 3.4, 1.35), (0, 2.6, 1.05), shoe, bevel=0.55, rough=0.35)
    for i in range(4):
        k.box((1.7, 0.2, 0.2), (0, 1.75 + 0.42 * i, 2.28 - 0.17 * i), "#fff6e6", rot=(-18, 0, 0), bevel=0.06)
    k.box((4.3, 4.6, 0.9), (0, -0.7, 2.9), line, bevel=0.2, rough=0.9)
    k.box((3.9, 4.2, 27), (0, -0.7, 16.8), cloth, bevel=0.25, rough=0.95)
    for x in (-1.1, 1.1):
        k.box((0.18, 4.26, 27), (x, -0.7, 16.8), line, bevel=0.0, rough=0.95)
    for i in range(9):
        k.box((3.96, 4.26, 0.18), (0, -0.7, 5.0 + 2.8 * i), line, bevel=0.0, rough=0.95)


def leg_harry(k):
    _leg(k, "#b9834c", "#8a5a30", "#5b3419", "#2b1a10")


def leg_ted(k):
    _leg(k, "#33477c", "#22315c", "#20242f", "#0f1118")


def _board(k, w, h, z0, face="#fff3d6"):
    for x in (-w / 2 + 0.7, w / 2 - 0.7):
        k.box((0.6, 0.5, z0 + h), (x, -0.35, (z0 + h) / 2), DARK, bevel=0.08)
    k.box((w, 0.5, h), (0, 0, z0 + h / 2), WOOD, bevel=0.15)
    k.box((w - 0.7, 0.2, h - 0.7), (0, 0.22, z0 + h / 2), face, bevel=0.08, rough=0.8)


def rule_board(k):                                           # the town's rule: 9.6 wide, 11.4 high (a small kid fits under it)
    _board(k, 9.6, 7.6, 3.8)
    for body, z, s, c in (("CARRY", 10.35, 1.45, "#2b2f3a"), ("THE BAGS?", 8.75, 1.3, "#2b2f3a"), ("YOU NEVER", 6.95, 1.25, RED), ("GET TO PLAY", 5.35, 1.12, RED)):
        G._label(k, body, (0, 0.36, z), s, c)


def score_board(k):                                          # three names; the numbers come as separate signs at x -2.6
    _board(k, 9.8, 9.0, 4.0, "#145c39")
    k.box((9.1, 0.3, 1.7), (0, 0.2, 11.7), GOLD, bevel=0.08)
    G._label(k, "SCORES", (0, 0.4, 11.7), 1.2, "#3a2416")
    for body, z in (("HARRY", 9.7), ("TED", 7.55), ("FRANCIS", 5.4)):
        o = G._label(k, body, (4.2, 0.36, z), 0.98, "#ffffff")
        o.data.align_x = "LEFT"


def low_board(k):
    _board(k, 9.6, 5.0, 3.4, "#145c39")
    G._label(k, "LOWEST", (0, 0.36, 7.0), 1.5, "#ffffff")
    G._label(k, "SCORE WINS", (0, 0.36, 5.1), 1.15, "#ffe14d")


def _cup(k, c, c2):
    k.cyl(1.0, 0.45, (0, 0, 0.22), "#3a2416", sides=32)
    k.cyl(0.85, 0.3, (0, 0, 0.6), c2, r2=0.45, sides=32, rough=0.2)
    k.cyl(0.24, 0.8, (0, 0, 1.1), c, sides=20, rough=0.2)
    k.cyl(0.4, 0.7, (0, 0, 1.75), c, r2=1.1, sides=32, rough=0.2)
    k.cyl(1.1, 1.3, (0, 0, 2.7), c, r2=1.0, sides=32, rough=0.2)
    k.cyl(1.0, 0.25, (0, 0, 3.4), c2, r2=1.2, sides=32, rough=0.2)
    for x in (-1, 1):
        k.torus(0.55, 0.13, (x * 1.35, 0, 2.7), c2, rot=(90, 0, 0), rough=0.25)


def gold_cup(k):
    _cup(k, GOLD, "#ffdf70")


def silver_cup(k):
    _cup(k, "#e3e9f1", "#ffffff")


def _calendar(k, month, c):
    k.box((9.4, 0.5, 10.0), (0, 0, 5.4), "#ffffff", bevel=0.12, rough=0.8)
    k.box((9.4, 0.6, 3.4), (0, 0.05, 8.8), c, bevel=0.12)
    for x in (-2.6, 2.6):
        k.torus(0.5, 0.16, (x, 0, 10.5), "#9aa3b2", rot=(0, 90, 0), rough=0.3)
    G._label(k, month, (0, 0.42, 8.7), 2.1, "#ffffff")
    for i in range(5):
        for j in range(4):
            k.box((1.25, 0.1, 1.0), (-3.4 + 1.7 * i, 0.27, 1.5 + 1.45 * j), "#e4e9f2" if (i + j) % 3 else "#d3dbe8", bevel=0.02)


def calendar_june(k):
    _calendar(k, "JUNE", RED)


def calendar_sept(k):
    _calendar(k, "SEPT", "#f08a1c")


def green_slab(k):                                           # a piece of golf course pulled out of the ground, with its flag
    G._clod(k, 11.0, 6.0)
    k.cyl(2.0, 0.12, (-2.6, 0.6, 1.62), "#f3dfae", sides=30, bevel=0.0, rough=1.0)
    k.cyl(0.42, 0.06, (2.4, 0.2, 1.64), "#14321f", sides=20, bevel=0.0)
    k.cyl(0.1, 7.0, (2.4, 0.0, 5.1), "#ffffff", sides=12)
    k.box((3.0, 0.12, 1.7), (0.95, 0.0, 7.7), RED, bevel=0.04)
    G._label(k, "OPEN", (0.95, 0.1, 7.7), 0.85, "#ffffff")


def rope(k):                                                 # a taut rope along x, from 0 to 6
    k.cyl(0.11, 6.0, (3.0, 0, 0), "#d8b06a", rot=(0, 90, 0), sides=10, bevel=0.0, rough=1.0)


PROPS = {f.__name__: f for f in (golf_bag, bag_back, leg_harry, leg_ted, rule_board, score_board, low_board, gold_cup, silver_cup, calendar_june, calendar_sept, green_slab, rope)}
