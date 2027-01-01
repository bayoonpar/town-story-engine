"""Kit for the true story "One Dart" (examples/littler): the darts show, the toy board, the kebab shop.

Set (actors round the origin, camera on +y):
  dart_hall    a dark hall full of fans at night: glossy stage, light beams, two big screens. Put `dart_wall` at (-9, -3), yaw -62.
Props: dart_wall (the big board on its stage wall; the bull is at BULL, radius R), dart (a flying dart: the tip is at its origin and points to -y),
dart_held (hand), toy_board (hand, magnetic board with a £1 sticker), toy_stand / home_board (the small board / a real one at home),
score_00 score_42 score_47 score_10 score_20 score_30 score_40 score_73 (sets in the final), dart_arch (the walk-on), flames, fans_180, school_banner, pound_shop, kebab_shop,
kebab (hand), kebab_big, luke_board (the reveal), home_suitcase (hand), home_ticket.
spot(score, ring) gives a place on a board: spot(20, "treble") -> (x, z) from the bull, for a board of radius 1.
"""
import math
import random

import bpy

import box_kit as X
import football_kit as F
import sets as S
import sets_school as K
from sets import Batch, emit_mat, mat, plane

PURPLE, YEL, NIGHT, INK, WHITE, GOLD = "#7a2bf0", "#ffe11f", "#2a1160", "#14151d", "#ffffff", "#ffc21a"
ORDER = (20, 1, 18, 4, 13, 6, 10, 15, 2, 17, 3, 19, 7, 16, 8, 11, 14, 9, 12, 5)
RINGS = dict(bull=0.0, outer=0.09, small=0.34, treble=0.60, big=0.775, double=0.955, miss=1.055)
R, BULL = 2.35, (0.0, 0.62, 6.1)                                           # the big board: radius and middle


def spot(score, ring):
    a = 2 * math.pi * ORDER.index(score) / 20
    return -math.sin(a) * RINGS[ring], math.cos(a) * RINGS[ring]


def _txt(k, body, loc, size, color, emit=0.0):
    o = K.text(body, loc, size, color, emit=emit)
    o.parent = k.root
    return o


# ------------------------------------------------------------------ the dartboard

def _board(k, r, c):
    """A real dartboard facing +y: twenty numbers in the real order, doubles, trebles and the bull. c = its middle (front face)."""
    cols = dict(black="#17181c", cream="#f1dfb4", red="#e02032", green="#0c9a50")
    m = {n: mat("dart_" + n, v, 0.8, 0.12) for n, v in cols.items()}
    k.cyl(r * 1.36, 0.42, (c[0], c[1] - 0.24, c[2]), "#0d0e12", rot=(90, 0, 0), sides=60, bevel=0.05)
    V, Fc, M, names = [], [], [], list(cols)

    def ring(r0, r1, two):
        for i in range(20):
            for j in range(4):
                a0, a1 = (2 * math.pi * (i - 0.5 + (j + q) / 4) / 20 for q in (0, 1))
                b = len(V)
                for (rr, a) in ((r0, a0), (r1, a0), (r1, a1), (r0, a1)):
                    V.append((c[0] - rr * r * math.sin(a), c[1], c[2] + rr * r * math.cos(a)))
                Fc.append((b, b + 1, b + 2, b + 3))
                M.append(names.index(two[i % 2]))
    ring(0.135, 0.56, ("black", "cream"))
    ring(0.56, 0.64, ("red", "green"))
    ring(0.64, 0.91, ("black", "cream"))
    ring(0.91, 1.0, ("red", "green"))
    ring(0.055, 0.135, ("green", "green"))
    ring(0.0, 0.055, ("red", "red"))
    me = bpy.data.meshes.new("dartboard")
    me.from_pydata(V, [], Fc)
    for n in names:
        me.materials.append(m[n])
    for p, i in zip(me.polygons, M):
        p.material_index = i
    me.update()
    o = bpy.data.objects.new("dartboard", me)
    bpy.context.scene.collection.objects.link(o)
    o.parent = k.root
    for rr in (0.055, 0.135, 0.56, 0.64, 0.91, 1.0):
        k.torus(rr * r, 0.008 * r, (c[0], c[1] + 0.01, c[2]), "#dfe4ea", rot=(90, 0, 0), seg=60, ring=5, rough=0.3)
    for i in range(20):                                                       # wires between the numbers
        a = 2 * math.pi * (i + 0.5) / 20
        k.box((0.011 * r, 0.012 * r, 0.865 * r), (c[0] - math.sin(a) * 0.5675 * r, c[1] + 0.01, c[2] + math.cos(a) * 0.5675 * r), "#dfe4ea", rot=(0, -math.degrees(a), 0), bevel=0, rough=0.3)
    for i, n in enumerate(ORDER):
        a = 2 * math.pi * i / 20
        _txt(k, str(n), (c[0] - math.sin(a) * 1.18 * r, c[1] + 0.02, c[2] + math.cos(a) * 1.18 * r), 0.2 * r, WHITE, 0.6)


def dart_wall(k):
    """The board on its stage wall: 12 wide, 15 high, lights round the edge."""
    k.box((12.0, 0.8, 15.0), (0, -0.4, 7.5), NIGHT, bevel=0.15, rough=0.5)
    for sx in (-1, 1):
        k.box((0.22, 0.2, 14.4), (sx * 5.7, 0.08, 7.4), YEL, emit=3.2, bevel=0.03)
        for i in range(5):
            k.box((0.16, 0.12, 2.4), (sx * (4.95 - 0.12 * (i % 2)), 0.06, 1.7 + 2.7 * i), PURPLE, rot=(0, sx * 18, 0), emit=2.2, bevel=0.02)
    k.box((11.6, 0.2, 0.22), (0, 0.08, 14.6), YEL, emit=3.2, bevel=0.03)
    k.box((9.6, 0.3, 2.6), (0, 0.1, 12.2), INK, bevel=0.12)
    _txt(k, "WORLD", (0, 0.32, 12.75), 1.25, WHITE, 1.4)
    _txt(k, "DARTS", (0, 0.32, 11.55), 1.25, YEL, 1.8)
    k.torus(R * 1.46, 0.2, (BULL[0], 0.3, BULL[2]), "#fff7d8", rot=(90, 0, 0), seg=48, emit=2.6)
    _board(k, R, BULL)


def _dart(k, s=1.0, flip=1):
    """1.9 long, the tip at the origin, the flight toward +y (flip -1: toward -y)."""
    q = lambda y: (0, flip * y * s, 0)  # noqa: E731
    rot = (90, 0, 0) if flip > 0 else (-90, 0, 0)
    k.cyl(0.035 * s, 0.5 * s, q(0.25), "#e5e7eb", rot=rot, r2=0.005 * s, sides=12, rough=0.2, bevel=0)
    k.cyl(0.095 * s, 0.62 * s, q(0.78), "#aeb6c4", rot=rot, sides=16, rough=0.25)
    for i in range(4):
        k.cyl(0.112 * s, 0.04 * s, q(0.58 + 0.13 * i), YEL, rot=rot, sides=16, bevel=0)
    k.cyl(0.05 * s, 0.46 * s, q(1.3), PURPLE, rot=rot, sides=12, bevel=0)
    for i in range(4):
        a = 90 * i + 45
        dx, dz = math.cos(math.radians(a)), math.sin(math.radians(a))
        k.box((0.36 * s, 0.5 * s, 0.022 * s), (dx * 0.19 * s, flip * 1.66 * s, dz * 0.19 * s), (YEL, PURPLE)[i % 2], rot=(0, -a, 0), bevel=0, emit=0.35)


def dart(k):
    _dart(k)


def dart_held(k):
    """In the hand: the tip points away from the arm."""
    _dart(k, 1.15, -1)


# ------------------------------------------------------------------ at home

def _pound(k, loc, s=1.0):
    for a in range(0, 90, 30):
        k.box((1.2 * s, 0.1, 1.2 * s), loc, "#ff2d55", rot=(0, a, 0), bevel=0.02, emit=0.3)
    _txt(k, "£1", (loc[0], loc[1] + 0.08, loc[2]), 0.85 * s, WHITE, 0.8)


def toy_board(k):
    """The toy board as he carries it out of the shop: 3 wide, facing +y, its lower edge at z 0."""
    k.box((3.1, 0.2, 3.1), (0, 0, 1.55), "#38bdf8", bevel=0.08)
    _board(k, 0.98, (0, 0.34, 1.62))
    _pound(k, (1.2, 0.5, 2.75), 0.85)


def toy_stand(k):
    """The toy board on a low cupboard; the bull is at z 3.4, radius 1.15."""
    k.box((3.4, 1.8, 1.7), (0, -0.4, 0.85), "#c98a4b", bevel=0.1, rough=0.7)
    for sx in (-1, 1):
        k.box((1.5, 0.1, 1.3), (sx * 0.8, 0.52, 0.85), "#dca566", bevel=0.05, rough=0.7)
        k.sphere(0.09, (sx * 0.2, 0.62, 0.9), GOLD)
    k.box((3.5, 0.24, 3.5), (0, -0.2, 3.4), "#38bdf8", bevel=0.1)
    _board(k, 1.15, (0, 0.22, 3.4))


def home_board(k):
    """A real board hung low on a wooden stand; the bull is at z 4.4, radius 1.75."""
    for sx in (-1, 1):
        k.box((0.4, 0.5, 7.6), (sx * 2.5, -0.5, 3.8), "#8a5a34", bevel=0.06, rough=0.8)
        k.box((0.5, 3.0, 0.4), (sx * 2.5, -0.5, 0.2), "#8a5a34", bevel=0.06, rough=0.8)
    k.box((5.6, 0.3, 6.0), (0, -0.4, 4.6), "#b9814e", bevel=0.08, rough=0.85)
    _board(k, 1.75, (0, 0.2, 4.4))


# ------------------------------------------------------------------ the show

def _score(k, a, b):
    """The score of the final in sets: 10 wide, 7.4 high on two legs."""
    for sx in (-1, 1):
        k.box((0.5, 0.5, 6.0), (sx * 3.6, -0.3, 2.0), "#4b5568", bevel=0.06)
    k.box((10.0, 0.7, 7.4), (0, -0.2, 7.6), YEL, bevel=0.3, rough=0.4, emit=0.4)
    k.box((9.4, 0.9, 6.8), (0, 0, 7.6), INK, bevel=0.25, rough=0.4)
    k.box((9.0, 0.96, 1.5), (0, 0, 10.0), PURPLE, bevel=0.15, emit=0.5)
    _txt(k, "THE FINAL", (0, 0.55, 9.98), 1.15, WHITE, 1.2)
    for sx, n, w, c in ((1, a, "THE KID", YEL), (-1, b, "RIVAL", WHITE)):
        _txt(k, str(n), (sx * 2.4, 0.55, 7.15), 3.5, c, 1.7)
        _txt(k, w, (sx * 2.4, 0.55, 4.95), 0.72, c, 1.0)
    _txt(k, "-", (0, 0.55, 7.2), 2.4, "#9aa3b5", 1.0)


def _mk_score(a, b):
    def f(k):
        _score(k, a, b)
    f.__name__ = "score_%d%d" % (a, b)
    return f


SCORES = [_mk_score(a, b) for a, b in ((0, 0), (4, 2), (4, 7), (1, 0), (2, 0), (3, 0), (4, 0), (7, 3))]


def dart_arch(k):
    """The walk-on: a glowing doorway 15 wide and 15 high with steps."""
    for sx in (-1, 1):
        k.box((3.0, 1.6, 12.4), (sx * 6.2, -0.4, 6.2), NIGHT, bevel=0.15)
        for i in range(6):
            k.box((2.2, 0.16, 0.34), (sx * 6.2, 0.46, 1.4 + 1.95 * i), (YEL, PURPLE)[i % 2], rot=(0, sx * 24, 0), emit=3.0, bevel=0.03)
        k.box((0.24, 0.24, 12.0), (sx * 4.75, 0.46, 6.0), "#fff7d8", emit=4.0, bevel=0.03)
    k.box((15.6, 1.8, 3.6), (0, -0.4, 13.6), INK, bevel=0.2)
    _txt(k, "WORLD DARTS", (0, 0.56, 13.55), 1.95, YEL, 2.0)
    k.box((9.6, 0.3, 11.8), (0, -1.2, 5.9), "#5a1fc8", bevel=0, emit=0.55)
    for i in range(5):
        k.box((0.3, 0.1, 11.4), (-3.6 + 1.8 * i, -1.0, 5.8), "#b07bff", bevel=0, emit=1.6)
    for i in range(3):
        k.box((9.4 + 1.4 * i, 1.4, 0.34 * (3 - i)), (0, 0.7 + 1.3 * i, 0.17 * (3 - i)), ("#4c1d95", "#5b21b6", "#6d28d9")[i], bevel=0.05)
        k.box((9.4 + 1.4 * i, 0.1, 0.1), (0, 1.42 + 1.3 * i, 0.34 * (3 - i)), YEL, emit=3.0, bevel=0)


def flames(k):
    """A jet of stage fire, 6 high: let the path's scale flicker."""
    k.cyl(0.5, 0.5, (0, 0, 0.25), "#2b2f3a")
    for r, h, c, e in ((0.85, 6.0, "#ff6a00", 3.0), (0.55, 4.6, "#ffb000", 4.0), (0.28, 3.0, "#fff3b0", 6.0)):
        k.cyl(r * 0.45, h * 0.4, (0, 0, 0.4 + h * 0.2), c, r2=r, sides=12, emit=e, bevel=0)
        k.cyl(r, h * 0.6, (0, 0, 0.4 + h * 0.7), c, r2=0.02, sides=12, emit=e, bevel=0)


def fans_180(k):
    """Two rows of singing fans, some hold a "180" card."""
    F._fans(k, 41, cols=5, rows=2)
    for x, z, a in ((-3.7, 5.9, -6), (1.2, 6.0, 5), (4.9, 7.2, -4)):
        k.box((2.1, 0.1, 1.35), (x, 0.55, z), YEL, rot=(0, a, 0), bevel=0.03, emit=0.4)
        _txt(k, "180", (x, 0.62, z), 0.95, "#d61f3a", 0.3)


def school_banner(k):
    """What the crowd sang to him: a banner on two poles, 13 wide, its middle at z 8.6."""
    for sx in (-1, 1):
        k.cyl(0.14, 10.4, (sx * 6.3, -0.1, 5.2), "#e7c48c", sides=12)
    k.box((12.6, 0.12, 3.8), (0, 0, 8.6), "#fff3c4", bevel=0.04, rough=0.95)
    _txt(k, "SCHOOL IN", (0, 0.1, 9.45), 1.5, "#c4122f")
    _txt(k, "THE MORNING!", (0, 0.1, 7.75), 1.35, "#4a16b8")


# ------------------------------------------------------------------ shops

def _shop(k, sign, col, dark, light, sign_col=WHITE):
    k.box((17.0, 5.0, 11.0), (0, -2.6, 5.5), col, bevel=0.1, rough=0.8)
    k.box((17.8, 5.8, 0.6), (0, -2.6, 11.2), dark, bevel=0.1)
    k.box((16.4, 0.5, 2.7), (0, 0.2, 9.0), dark, bevel=0.12)
    _txt(k, sign, (0, 0.5, 8.95), 1.9, sign_col, 1.3)
    for i in range(9):
        k.box((1.82, 2.2, 0.16), (-7.3 + 1.825 * i, 1.1, 7.15), (WHITE, dark)[i % 2], rot=(-22, 0, 0), bevel=0.02, rough=0.8)
    for sx in (-1, 1):
        k.box((5.6, 0.2, 4.9), (sx * 5.0, 0.02, 3.9), WHITE, bevel=0.04)
        k.box((5.1, 0.24, 4.4), (sx * 5.0, 0.04, 3.9), light, bevel=0, emit=1.0)
        k.box((5.8, 0.6, 1.2), (sx * 5.0, 0.2, 0.75), dark, bevel=0.06)
    k.box((3.4, 0.2, 6.3), (0, 0.02, 3.15), WHITE, bevel=0.04)
    k.box((2.9, 0.24, 5.9), (0, 0.04, 2.95), dark, bevel=0.03)
    k.box((2.2, 0.28, 3.0), (0, 0.05, 4.0), light, bevel=0.02, emit=1.0)
    k.box((19.0, 6.0, 0.12), (0, 3.0, 0.06), "#d7dbe4", bevel=0.02, rough=0.9)


def pound_shop(k):
    _shop(k, "POUND SHOP", "#ffd9e8", "#d6246e", "#fff2c8", "#fff200")
    rng = random.Random(3)
    for sx in (-1, 1):
        for r in range(2):
            for c in range(4):
                x, z = sx * 5.0 - 1.8 + 1.2 * c, 2.5 + 1.95 * r
                kind, col = (r + c + (sx > 0)) % 3, rng.choice(("#ef4444", "#2563eb", "#22c55e", "#ff9f1c", "#a855f7", "#06b6d4"))
                if kind == 0:
                    k.sphere(0.48, (x, 0.35, z), col)
                elif kind == 1:
                    k.box((0.85, 0.5, 0.95), (x, 0.35, z), col, bevel=0.08)
                    k.box((0.2, 0.54, 0.98), (x, 0.35, z), WHITE, bevel=0.02)
                else:
                    k.cyl(0.46, 0.4, (x, 0.35, z), col, rot=(90, 0, 0))
                    k.cyl(0.22, 0.44, (x, 0.36, z), YEL, rot=(90, 0, 0))
            k.box((5.1, 0.7, 0.14), (sx * 5.0, 0.3, 1.86 + 1.95 * r), WHITE, bevel=0.02)
        _pound(k, (sx * 2.45, 0.35, 5.9), 0.95)


def kebab_shop(k):
    _shop(k, "KEBABS", "#8b1e2d", "#c2410c", "#ffd58a", "#fff200")
    for sx in (-1, 1):                                                      # the meat turns in the window
        for i in range(6):
            k.cyl(0.55 + 0.13 * i, 0.5, (sx * 5.0, 0.7, 2.5 + 0.45 * i), ("#a8551f", "#8a3f14")[i % 2], r2=0.62 + 0.13 * i, sides=20, rough=0.7, emit=0.15)
        k.cyl(0.08, 4.0, (sx * 5.0, 0.7, 3.8), "#cbd5e1")
        k.box((2.8, 1.4, 0.2), (sx * 5.0, 0.7, 1.95), "#cbd5e1", bevel=0.03, rough=0.3)


def _kebab(k, s):
    k.cyl(0.24 * s, 1.15 * s, (0, 0, 0.58 * s), "#f7f3ea", r2=0.52 * s, sides=20, rough=0.9)       # a paper cone
    for i in range(3):
        k.torus((0.34 + 0.07 * i) * s, 0.025 * s, (0, 0, (0.38 + 0.27 * i) * s), "#e0322f", rough=0.8)
    k.cyl(0.52 * s, 0.42 * s, (0, 0, 1.32 * s), "#e3b878", r2=0.72 * s, sides=22, rough=0.85)      # the bread, wide open
    rng = random.Random(8)
    for i in range(16):                                                     # a frill of lettuce round the edge
        a = 6.283 * i / 16
        k.sphere(0.17 * s, (0.6 * s * math.cos(a), 0.6 * s * math.sin(a), 1.58 * s), ("#55b04a", "#7bd06a")[i % 2], scale=(1, 1, 0.7))
    for i in range(40):                                                     # a heap of meat, tomato and onion
        a, r = rng.uniform(0, 6.28), rng.uniform(0, 0.55) * s
        c = ("#7a3d18", "#a55a28", "#8a4a20", "#e23b2e", "#a55a28", "#c77dd6")[i % 6]
        k.box((0.46 * s, 0.17 * s, 0.13 * s), (r * math.cos(a), r * math.sin(a), 1.55 * s + (0.62 * s - r) * rng.uniform(0.5, 1.15)), c, rot=(rng.uniform(-30, 30), rng.uniform(-30, 30), rng.uniform(0, 180)), bevel=0.02, rough=0.7)
    for i in range(5):                                                      # sauce
        k.sphere(0.12 * s, (0.3 * s * math.cos(1.26 * i), 0.3 * s * math.sin(1.26 * i), 2.02 * s), "#fffaf0", scale=(1.6, 1, 0.6))


def kebab(k):
    _kebab(k, 0.85)


def kebab_big(k):
    _kebab(k, 1.9)


# ------------------------------------------------------------------ the end

def luke_board(k):
    """The reveal: his name and the year in plain letters. 14 wide, 10 tall, long legs."""
    for sx in (-1, 1):
        k.box((0.8, 0.8, 10.0), (sx * 5.0, -0.2, -0.3), "#64748b", bevel=0.1)
    k.box((14.0, 0.8, 10.2), (0, -0.2, 8.0), YEL, bevel=0.4, rough=0.35, emit=0.3)
    k.box((13.2, 1.0, 9.4), (0, 0, 8.0), "#3b0f9e", bevel=0.35, rough=0.5)
    _txt(k, "LUKE", (0, 0.56, 11.1), 2.3, WHITE, 1.2)
    _txt(k, "LITTLER", (0, 0.56, 8.75), 2.3, WHITE, 1.2)
    _txt(k, "2025", (0, 0.56, 5.6), 3.3, YEL, 1.6)
    for i in range(14):
        x = -6.1 + i * 12.2 / 13
        for z in (3.75, 12.25):
            k.sphere(0.15, (x, 0.55, z), "#fff3b0", emit=2.0)


def home_suitcase(k):
    """Stands on the ground: 2.6 wide, 3.4 high, handle up to 4.9."""
    k.box((2.6, 1.1, 3.2), (0, 0, 1.9), "#ff8a1f", bevel=0.25, rough=0.45)
    for i in range(4):
        k.box((0.12, 1.16, 2.9), (-0.9 + 0.6 * i, 0, 1.9), "#e06d08", bevel=0.03)
    for sx in (-1, 1):
        k.cyl(0.2, 0.2, (sx * 0.95, 0.2, 0.2), INK, rot=(0, 90, 0))
        k.box((0.1, 0.1, 1.5), (sx * 0.55, -0.3, 4.1), "#cbd5e1", bevel=0.01)
    k.box((1.3, 0.24, 0.24), (0, -0.3, 4.85), INK, bevel=0.06)
    k.box((1.0, 0.06, 0.6), (0.5, 0.6, 2.5), WHITE, bevel=0.02)
    _txt(k, "HOME", (0.5, 0.65, 2.5), 0.34, "#1e2a5a")


def home_ticket(k):
    """A big plane ticket: 9 wide, 4.4 high, its middle at z 0."""
    k.box((9.0, 0.16, 4.4), (0, 0, 0), WHITE, bevel=0.06, rough=0.5, emit=0.15)
    k.box((9.04, 0.2, 1.2), (0, 0, 1.6), "#1d6bff", bevel=0.05, emit=0.2)
    _txt(k, "PLANE TICKET", (0, 0.13, 1.58), 0.8, WHITE, 0.8)
    _txt(k, "HOME", (1.3, 0.13, -0.45), 2.1, "#1e2a5a")
    for size, loc, rot in (((2.3, 0.1, 0.42), (-2.8, 0.1, -0.45), 0), ((0.42, 0.1, 1.3), (-2.62, 0.12, 0.1), -32), ((0.42, 0.1, 1.3), (-2.62, 0.12, -1.0), 32),   # a small plane, flying to the right
                           ((0.28, 0.1, 0.6), (-1.75, 0.12, -0.2), -32), ((0.28, 0.1, 0.6), (-1.75, 0.12, -0.7), 32)):
        k.box(size, loc, "#1d6bff", rot=(0, rot, 0), bevel=0.05)
    for i in range(9):
        k.sphere(0.1, (-4.3, 0.1, -1.9 + 0.42 * i), "#c7d2e6")


PROPS = {f.__name__: f for f in (dart_wall, dart, dart_held, toy_board, toy_stand, home_board, dart_arch, flames, fans_180, school_banner, pound_shop, kebab_shop, kebab, kebab_big, luke_board,
                                 home_suitcase, home_ticket, *SCORES)}


# ------------------------------------------------------------------ the hall

def hall(rng, lk):
    plane("dh_ground", -300, -300, 300, 300, -0.03, mat("dh_ground", "#0d0a1d", 0.9))
    plane("dh_stage", -34, -12, 34, 60, 0.0, S._noise_mat("dh_floor", "#35207a", "#2c1a69", scale=9.0, rough=0.22, bump=0.02, detail=2))
    B = Batch("dh_edge")
    y_, p_ = emit_mat("dh_y", YEL, 3.0), emit_mat("dh_p", "#a865ff", 2.6)
    B.box((0, -11.9, 0.1), (68, 0.25, 0.2), y_)
    for i in range(9):                                                         # light strips in the floor
        B.box((-32 + 8 * i, 0, 0.012), (0.16, 22, 0.02), p_)
    B.box((0, -12.6, 1.0), (68, 0.6, 2.0), mat("dh_front", INK, 0.7))
    B.build()
    st, fans = Batch("dh_stand"), Batch("dh_fans")
    s1, s2 = mat("dh_s1", "#2a2350", 0.9), mat("dh_s2", "#231d45", 0.9)
    for r in range(11):
        y, z = -15.0 - r * 2.0, 1.0 + r * 1.35
        st.box((0, y, z / 2), (92, 2.0, z), s1 if r % 2 else s2)
        for c in range(34):
            if rng.random() < 0.95:
                F._fan(fans, -42.5 + 2.58 * c + rng.uniform(-0.2, 0.2), y + 0.1, z - 0.1, rng, face=r < 8, scarf=0.0)
    for sx in (-1, 1):
        for r in range(6):
            x, z = sx * (36 + 2.2 * r), 1.0 + 1.35 * r
            st.box((x, 4, z / 2), (2.2, 34, z), s1 if r % 2 else s2)
            for c in range(12):
                F._fan(fans, x, -11 + 2.7 * c, z - 0.1, rng, face=False, scarf=0.0)
    w = mat("dh_wall", "#150f33", 0.9)
    st.box((0, -38.5, 24), (150, 1.0, 48), w)
    for sx in (-1, 1):
        st.box((sx * 52, 0, 24), (1.0, 90, 48), w)
    st.box((0, 0, 48), (150, 120, 1.0), w)
    for z in (23.0, 36.0):                                                      # the lighting rig
        st.box((0, -25, z), (90, 0.5, 0.5), mat("dh_rig", "#4b5568", 0.5))
        for i in range(12):
            st.cone((-41 + 7.45 * i, -24.6, z - 1.3), 0.95, 0.6, 1.2, mat("dh_can", "#1b1e2b", 0.5), 12)
            st.box((-41 + 7.45 * i, -24.0, z - 0.8), (1.2, 0.2, 1.2), emit_mat("dh_l%d" % (i % 3), ("#ffe9a0", "#b57bff", "#7bb7ff")[i % 3], 7.0))
    st.build()
    fans.build(shadows=False)
    k = __import__("proplib").Kit("dh_things")
    for sx in (-1, 1):                                                          # two big screens over the crowd
        k.box((17.0, 0.6, 9.6), (sx * 15.0, -30.0, 29.4), YEL, bevel=0.2, emit=1.2)
        k.box((16.4, 0.8, 9.0), (sx * 15.0, -29.9, 29.4), "#4a16b8", bevel=0.1, emit=0.7)
        _txt(k, "180!" if sx > 0 else "DARTS!", (sx * 15.0, -29.4, 29.3), 4.4 if sx > 0 else 3.6, YEL, 1.8)
    for i in range(12):                                                         # cards in the crowd
        r = 1 + i % 5
        x, y, z = -36 + 6.5 * i + rng.uniform(-1, 1), -15.0 - r * 2.0 + 0.75, 1.0 + r * 1.35 + 4.9
        k.box((2.3, 0.1, 1.4), (x, y, z), (YEL, WHITE)[i % 2], rot=(0, rng.uniform(-8, 8), 0), bevel=0.02, emit=0.3)
        _txt(k, "180", (x, y + 0.08, z), 1.0, "#d61f3a", 0.2)
    for x, tilt, c in ((-24, 20, "#b57bff"), (-12, -12, "#ffe9a0"), (0, 6, "#b57bff"), (12, 14, "#ffe9a0"), (24, -20, "#b57bff")):   # beams of light
        o = k.cyl(2.6, 30.0, (x + math.sin(math.radians(tilt)) * -15, -22, 21.0), c, rot=(0, tilt, 0), r2=0.35, sides=24, bevel=0)
        o.data.materials.clear()
        o.data.materials.append(X._glow("dh_beam" + c, c, 0.55, 0.10))
        o.visible_shadow = False
    K.area_light((0, 9.0, 17.0), (22.0, 10.0), 5200.0, "#fff0dc", shadow=True, rot=(math.radians(-38), 0, 0))
    K.area_light((0, -14.0, 20.0), (40.0, 6.0), 3600.0, "#b48cff", shadow=False, rot=(math.radians(28), 0, 0))
    K.area_light((0, -8.0, 24.0), (70.0, 6.0), 9000.0, "#c9b2ff", shadow=False, rot=(math.radians(-55), 0, 0))


def build(name, rng, lk):
    hall(rng, lk)
