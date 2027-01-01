"""Kit for the plain true stories (no magic). First one: examples/true2, Eric Moussambani at Sydney 2000.

Sets (camera on +y):
  true_olympic  a huge indoor Olympic pool: x -24..24, y -104..-4, 7 lanes (middles 0, 6, 12, 18 and the same at -x), starting blocks at the far end
                (stand on them at y -105.6, z 2.2), crowd on three sides. Needs the prop oly_water at z -0.3, the roof is the prop oly_roof, the name over
                the far stand is the prop sydney_sign at (0, -111.5, 21): true_stage2.B adds all three.
  true_hotel    a little hotel pool under palm trees: x -6..6, y -16..-4. Needs the prop hotel_water at z -0.3.
Props: africa_map + map_pin (Equatorial Guinea is at PIN on the map), swim_trunks, swim_goggles, time_board (1:52.72), then_now (2000 and 2004),
eric_board (the name at the end), run_shoes.
"""
import math

import bpy

import football_kit as FK
import golf_kit as G
import sets as S
import sets_school as K
import swim_kit as W
from sets import Batch, mat

BLUE, NAVY, GOLD, WHITE, INK, RED, GREEN, WOOD = "#1d6bff", "#12265e", "#ffc21a", "#ffffff", "#141021", "#ff2d3d", "#12a150", "#8a4b22"
OX, OY0, OY1, DEEP = 24.0, -104.0, -4.0, -9.0
HX, HY0, HY1 = 6.0, -16.0, -4.0


def _write(k, body, loc, size, color, emit=0.0):
    t = K.text(body, (0, 0, 0), size, color, emit=emit)
    t.parent, t.location = k.root, loc
    return t


def _hole(name, x, y0, y1, deck, floor, depth, big=90):
    """Ground at z 0 with a tiled hole x -x..x, y y0..y1."""
    B = Batch(name)
    B.box((0, (y1 + big) / 2, -depth / 2), (2 * big, big - y1, depth), deck)
    B.box((0, (y0 - big - 60) / 2, -depth / 2), (2 * big, big + 60 + y0, depth), deck)
    for sx in (-1, 1):
        B.box((sx * (x + big) / 2, (y0 + y1) / 2, -depth / 2), (big - x, y1 - y0, depth), deck)
    e = mat(name + "_edge", WHITE, 0.4)
    for c, s in (((0, y1 + 0.5, 0.1), (2 * x + 2, 1.0, 0.3)), ((0, y0 - 0.5, 0.1), (2 * x + 2, 1.0, 0.3)), ((x + 0.5, (y0 + y1) / 2, 0.1), (1.0, y1 - y0, 0.3)), ((-x - 0.5, (y0 + y1) / 2, 0.1), (1.0, y1 - y0, 0.3))):
        B.box(c, s, e)
    B.build()
    S.plane(name + "_floor", -x, y0, x, y1, -depth + 0.02, floor)
    L = Batch(name + "_walls")
    wx, wy = W.tiles(name + "_wx", "#8fe3ff", "#7bd8fb", "#d8f6ff", 1.5, "xz"), W.tiles(name + "_wy", "#8fe3ff", "#7bd8fb", "#d8f6ff", 1.5, "yz")
    L.box((0, y0 + 0.1, -depth / 2), (2 * x, 0.2, depth), wx)
    for sx in (-1, 1):
        L.box((sx * (x - 0.1), (y0 + y1) / 2, -depth / 2), (0.2, y1 - y0, depth), wy)
    return L


def olympic(rng):
    L = _hole("to", OX, OY0, OY1, W.tiles("to_deck", "#eef4fb", "#e3ecf6", "#c5d3e4", 3.0), W.tiles("to_fl", "#7fdcff", "#6dd0f8", "#c9f1ff", 2.0), -DEEP)
    line = mat("to_line", "#12387f", 0.4)
    for i in range(-3, 4):
        L.box((6 * i, (OY0 + OY1) / 2, DEEP + 0.06), (0.9, OY1 - OY0 - 6, 0.06), line)
    L.build()
    B = Batch("to_things")
    wh = mat("to_white", WHITE, 0.4, 0.05)
    for i in range(-3, 4):                                                            # starting blocks: the top is z 2.2
        B.box((6 * i, OY0 - 1.7, 0.95), (2.0, 1.9, 1.9), wh)
        B.box((6 * i, OY0 - 1.6, 2.05), (2.7, 2.6, 0.3), mat("to_blk", BLUE, 0.5))
    for sx in (-1, 1):                                                                # stands down both long sides
        for r in range(6):
            x, z = 35 + 2.2 * r, 1.4 + 1.35 * r
            B.box((sx * x, -56, z / 2), (2.2, 116, z), mat("to_st%d" % (r % 2), ("#aab4c8", "#98a3ba")[r % 2], 0.9))
        B.box((sx * 33.6, -56, 1.3), (0.5, 116, 2.6), mat("to_wall", BLUE, 0.6))
        B.box((sx * 49, -56, 15), (0.6, 116, 30), mat("to_wall2", "#cfe0f5", 0.8))
    B.box((0, -139, 15), (100, 0.6, 30), mat("to_wall2", "#cfe0f5", 0.8))
    B.build()
    F = Batch("to_fans")
    for sx in (-1, 1):
        for r in range(6):
            for i in range(38):
                if rng.random() < 0.9:
                    FK._fan(F, sx * (35 + 2.2 * r) + rng.uniform(-0.2, 0.2), -112 + 2.95 * i + rng.uniform(-0.3, 0.3), 1.3 + 1.35 * r, rng, face=i > 12)
    F.build(shadows=False)
    FK._stand(rng, rows=9, half=33, y0=-114.0, crowd=True, clock=False)


def hotel(rng):
    L = _hole("th", HX, HY0, HY1, W.tiles("th_deck", "#f0b990", "#e8ab7e", "#cf8f63", 2.4), W.tiles("th_fl", "#8fe3ff", "#7bd8fb", "#d8f6ff", 1.5), 5.0, 26)
    L.build()
    g = G._turf("rough", "#4fb53a", 0.62)
    for a, b, c, d in ((-900, -900, 900, -86), (-900, 26, 900, 900), (-900, -86, -26, 26), (26, -86, 900, 26)):
        S.plane("th_grass", a, b, c, d, -0.02, g)
    B = Batch("th_house")
    wall, trim, glass, rail = mat("th_wall", "#fff1cf", 0.8), mat("th_trim", "#e8743b", 0.7), mat("th_glass", "#7cc7ee", 0.2), mat("th_rail", WHITE, 0.5)
    B.box((0, -32, 9), (40, 10, 18), wall)
    B.box((0, -32, 18.5), (42, 12, 1.0), trim)
    for fl in range(2):
        z = 5.0 + 8.0 * fl
        for i in range(5):
            x = -15 + 7.5 * i
            if fl == 0 and i == 2:
                B.box((x, -26.9, 3.4), (4.6, 0.4, 6.8), mat("th_door", "#7c4a24", 0.6))
                continue
            B.box((x, -26.9, z), (4.0, 0.4, 4.4), glass)
            B.box((x, -26.8, z + 2.5), (4.8, 0.6, 0.5), trim)
            B.box((x, -26.8, z - 2.4), (4.8, 0.8, 0.4), rail)
    B.box((0, -26.4, 9.0), (11.6, 0.7, 2.7), mat("th_navy", "#0f6b63", 0.5))
    pal = ("#ff4d6d", "#ffd21f")
    for i, (x, y) in enumerate(((12.5, -13), (-12.5, -13))):                         # parasols and loungers
        c = mat("th_par%d" % i, pal[i], 0.6)
        B.box((x, y, 3.4), (0.25, 0.25, 6.8), rail)
        for j in range(3):
            B.box((x, y, 6.8 + 0.42 * j), (6.0 - 1.9 * j, 6.0 - 1.9 * j, 0.46), c if j % 2 == 0 else rail)
        B.box((x + (1.8 if x > 0 else -1.8), y + 1.0, 0.9), (2.2, 5.6, 0.35), c)
        B.box((x + (1.8 if x > 0 else -1.8), y - 2.0, 1.8), (2.2, 0.4, 2.2), c)
    trunk, leaf = mat("th_trunk", "#9a6a3c", 0.9), (mat("th_leaf", "#2f9e44", 0.8), mat("th_leaf2", "#38b24f", 0.8))
    for (x, y, h) in ((19, -20, 15), (-19.5, -21, 17), (24, -9, 12), (-25, -8, 13), (30, -34, 19), (-31, -36, 18), (44, -50, 20), (-46, -48, 21), (14, -44, 26), (-12, -46, 27)):
        for i in range(int(h / 1.5)):
            B.box((x + 0.06 * i * (1 if x > 0 else -1), y, 0.75 + 1.5 * i), (1.0 - 0.02 * i, 1.0 - 0.02 * i, 1.52), trunk, 12 * (i % 2))
        tx = x + 0.06 * int(h / 1.5) * (1 if x > 0 else -1)
        for a in range(8):
            q = math.radians(45 * a + 10)
            for j in range(4):
                d = 1.0 + 1.5 * j
                B.box((tx + d * math.cos(q), y + d * math.sin(q), h + 0.7 - 0.16 * j * j * 1.4), (1.8, 1.3 - 0.2 * j, 0.26), leaf[a % 2], 45 * a + 10)
        for a in range(3):
            B.box((tx + 0.5 * math.cos(2.1 * a), y + 0.5 * math.sin(2.1 * a), h - 0.2), (0.7, 0.7, 0.7), mat("th_nut", "#6b4524", 0.9))
    B.build()
    t = K.text("HOTEL", (0, -26.0, 9.0), 2.1, WHITE, emit=0.6)
    t.name = "th_name"
    k = __import__("proplib").Kit("th_hills")
    for (x, y, a, b, h, c) in ((-120, -300, 120, 40, 44, "#4f9e48"), (110, -320, 140, 40, 60, "#3f8f45"), (-10, -400, 150, 40, 50, "#5fae4a")):
        k.sphere(1.0, (x, y, -3), c, scale=(a, b, h), rough=1.0)


# ------------------------------------------------------------------ water and signs

def oly_water(k):
    W._sheet(k, -OX - 0.6, OY0 - 0.6, OX + 0.6, OY1 + 0.6, W.water_mat("to_water", "#18a2ec", alpha=0.72, scale=0.26), step=2.2)
    B = Batch("to_ropes")
    for x in (-21, -15, -9, -3, 3, 9, 15, 21):
        for i in range(100):
            c = (RED, WHITE, WHITE)[i // 2 % 3] if abs(x) == 3 else (GOLD, WHITE, WHITE)[i // 2 % 3] if abs(x) == 9 else (BLUE, WHITE, WHITE)[i // 2 % 3]
            B.box((x, OY0 + 0.5 + i, 0.1), (0.46, 0.84, 0.46), mat("to_rp" + c, c, 0.4))
    for o in B.build() or []:
        o.parent = k.root


def hotel_water(k):
    W._sheet(k, -HX - 0.6, HY0 - 0.6, HX + 0.6, HY1 + 0.6, W.water_mat("th_water", alpha=0.72, scale=0.4), step=1.2, amp=0.08)


def oly_roof(k):
    """The roof of true_olympic: leave it out when the camera looks down from high up."""
    R = Batch("to_roof")                                           # it glows softly by itself, or it would be black from below
    for i in range(6):
        R.box((0, -128 + 24 * i, 32.2), (100, 1.0, 0.9), S.emit_mat("to_beam", "#b4d2f2", 0.8))
        for x in (-30, -10, 10, 30):
            R.box((x, -116 + 24 * i, 32.4), (7.0, 2.4, 0.3), S.emit_mat("to_light", "#ffffff", 1.6))
    R.box((0, -62, 33), (110, 160, 0.6), S.emit_mat("to_ceiling", "#7fb0e4", 0.62))
    for o in R.build(shadows=False) or []:
        o.parent = k.root


def sydney_sign(k):
    """Origin = the middle, faces +y, 44 wide."""
    k.box((44, 0.7, 7.2), (0, -0.4, 0), NAVY, bevel=0.3)
    k.box((45, 0.5, 8.2), (0, -0.7, 0), GOLD, bevel=0.3)
    _write(k, "SYDNEY 2000", (0, 0.05, 0), 5.2, WHITE, 0.9)


# ------------------------------------------------------------------ the map

AFRICA = ((-17, 15), (-16, 20), (-13, 27), (-10, 30), (-6, 35.5), (0, 36), (10, 37), (11, 33.5), (15, 32), (20, 31), (25, 31.7), (32, 31), (34, 28), (36, 23), (37.5, 18.5), (40, 15), (43, 11.5), (51, 11.8),
          (48, 5), (43, 0), (39.5, -5), (40.5, -11), (40, -16), (35, -20), (35.5, -24), (32.5, -27), (30, -31), (25, -34), (20, -34.8), (18, -33), (15, -27), (12, -17), (13.5, -9), (9, -1), (9.5, 4), (5, 6), (0, 5.5), (-7.5, 4.5), (-13, 8.5), (-17, 13))
MADAGASCAR = ((49, -12), (50, -16), (47, -25), (44, -24), (44, -17))
SC, MZ = 0.142, 8.6
PIN = (-(10 - 17) * SC, 0.62, MZ + (1.6 - 1) * SC)                       # Equatorial Guinea, on the board


def _land(k, pts, color, y):
    P = [(-(a - 17) * SC, MZ + (b - 1) * SC) for a, b in pts]
    n, y0 = len(P), y - 0.22
    me = bpy.data.meshes.new("land")
    me.from_pydata([(x, y, z) for x, z in P] + [(x, y0, z) for x, z in P], [], [tuple(range(n))] + [(i, (i + 1) % n, (i + 1) % n + n, i + n) for i in range(n)])
    me.materials.append(mat("tm_" + color, color, 0.7))
    o = S._link(bpy.data.objects.new("land", me))
    o.parent = k.root
    me.validate()
    bm = __import__("bmesh").new()
    bm.from_mesh(me)
    __import__("bmesh").ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(me)
    bm.free()


def africa_map(k):
    """A big map on two legs, 13 wide, 14.6 high. The pin goes at PIN (add the board's own place)."""
    for sx in (-1, 1):
        k.box((0.6, 0.6, 9.0), (sx * 5.4, -0.5, 4.5), WOOD, bevel=0.08)
    k.box((13.0, 0.7, 12.0), (0, -0.2, MZ), GOLD, bevel=0.3, rough=0.25)
    k.box((12.2, 0.7, 11.2), (0, 0.0, MZ), "#2aa3ee", bevel=0.15)
    for i in range(1, 6):
        k.box((12.0, 0.04, 0.05), (0, 0.36, MZ - 5.6 + 1.87 * i), "#8fd4ff", bevel=0)
        k.box((0.05, 0.04, 11.0), (-6.1 + 2.03 * i, 0.36, MZ), "#8fd4ff", bevel=0)
    _land(k, AFRICA, "#ffd66b", 0.58)
    _land(k, MADAGASCAR, "#ffd66b", 0.58)
    _write(k, "AFRICA", (-1.0, 0.64, MZ + 2.7), 1.35, "#b06a12")


def map_pin(k):
    """The point is the origin."""
    k.cyl(0.03, 0.9, (0, 0.35, 0.45), "#e2e8f0", rot=(-38, 0, 0), r2=0.09, sides=12, bevel=0.0)
    k.sphere(0.52, (0, 0.66, 1.1), RED, rough=0.2, emit=0.25)
    k.sphere(0.14, (0.18, 1.08, 1.32), WHITE, emit=0.9)
    k.cyl(0.24, 0.05, (0, 0.03, 0), RED, rot=(90, 0, 0), sides=24, bevel=0.0, emit=0.5)


# ------------------------------------------------------------------ things

def swim_trunks(k):
    """Real racing trunks, 2.2 wide."""
    k.box((2.2, 0.7, 1.0), (0, 0, 0.9), GREEN, bevel=0.2, rough=0.8)
    for sx in (-1, 1):
        k.box((1.0, 0.72, 0.7), (sx * 0.58, 0, 0.35), GREEN, bevel=0.16, rough=0.8)
        k.box((0.18, 0.76, 1.4), (sx * 1.02, 0, 0.7), GOLD, bevel=0.05, rough=0.8)
    k.box((2.24, 0.76, 0.22), (0, 0, 1.4), WHITE, bevel=0.06, rough=0.8)


def swim_goggles(k):
    for sx in (-1, 1):
        k.sphere(0.42, (sx * 0.55, 0.1, 0.4), "#38bdf8", scale=(1.15, 0.5, 0.85), rough=0.1, emit=0.15)
        k.torus(0.44, 0.09, (sx * 0.55, 0.12, 0.4), INK, rot=(90, 0, 0), seg=26)
        k.box((0.9, 0.12, 0.2), (sx * 1.35, -0.1, 0.42), INK, rot=(0, 0, sx * -14), bevel=0.04)
    k.box((0.34, 0.14, 0.14), (0, 0.14, 0.44), INK, bevel=0.03)


def run_shoes(k):
    """A pair of running shoes, toes to +y."""
    for sx in (-1, 1):
        x = sx * 0.75
        k.box((1.1, 2.4, 0.35), (x, 0, 0.18), WHITE, bevel=0.14)
        k.box((1.0, 2.2, 0.55), (x, 0, 0.6), RED, bevel=0.22, rough=0.7)
        k.box((0.96, 1.1, 0.6), (x, -0.5, 1.05), RED, bevel=0.2, rough=0.7)
        k.box((0.6, 0.6, 0.1), (x, -0.55, 1.36), INK, bevel=0.03)
        for i in range(3):
            k.box((0.7, 0.12, 0.08), (x, 0.1 + 0.27 * i, 0.93 - 0.03 * i), WHITE, bevel=0.02)


def _board(k, w, h, z, legs=True):
    if legs:
        for sx in (-1, 1):
            k.box((0.6, 0.6, z), (sx * (w / 2 - 1.1), -0.3, z / 2), WOOD, bevel=0.08)
    k.box((w + 0.8, 0.7, h + 0.8), (0, -0.2, z), GOLD, bevel=0.3, rough=0.25)
    k.box((w, 0.7, h), (0, 0.0, z), NAVY, bevel=0.15)


def time_board(k):
    """The scoreboard: 1:52.72."""
    _board(k, 12.4, 6.4, 9.0)
    _write(k, "100 METRES", (0, 0.42, 10.9), 1.25, "#bfe3ff", 0.8)
    _write(k, "1:52.72", (0, 0.42, 8.2), 3.3, "#ffe27a", 1.0)


def then_now(k):
    """2000 = 1:52, 2004 = 0:56."""
    _board(k, 12.4, 7.0, 9.4)
    for z, y, t, c in ((11.0, "2000", "1:52", WHITE), (7.8, "2004", "0:56", "#ffe27a")):
        _write(k, y, (3.4, 0.42, z), 1.7, "#bfe3ff", 0.8)
        _write(k, t, (-2.2, 0.42, z), 2.7, c, 1.0)
    k.box((11.2, 0.05, 0.1), (0, 0.38, 9.4), "#5f7bc4", bevel=0)


def eric_board(k):
    """The name and the year, golden frame, 13.4 wide."""
    _board(k, 12.6, 7.4, 9.4)
    _write(k, "ERIC", (0, 0.42, 11.7), 1.7, "#ffe27a", 0.9)
    _write(k, "MOUSSAMBANI", (0, 0.42, 9.7), 1.55, "#ffe27a", 0.9)
    _write(k, "SYDNEY 2000", (0, 0.42, 7.2), 1.45, WHITE, 0.9)


PROPS = {f.__name__: f for f in (oly_water, oly_roof, hotel_water, sydney_sign, africa_map, map_pin, swim_trunks, swim_goggles, run_shoes, time_board, then_now, eric_board)}
