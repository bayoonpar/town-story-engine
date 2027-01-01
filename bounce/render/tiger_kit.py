"""Places and things of the true story of Tiger Woods (examples/tiger1 to tiger4). Normal sizes, no magic. Camera on +y.
No real logos, badges or course signs: every place is a made-up one of the right kind.

Sets (people stand round the origin, feet at z 0):
  tw_green    a big tournament green: fans on a grass bank behind a rope, pink bushes, tall pines. No hole: put the prop hole_cup where you need it
  tw_tee      the start of a hole at the same place: stripes of fairway run to screen right (-x), fans behind the rope
  tw_sea      a green on a cliff by the ocean: fans left and right, the sea in the middle
  tw_links    a course in Britain: dunes, dry grass, old stone houses, fans
  tw_water    the short hole over water: the tee is at the origin, the stream from x -26 to -13, its green at (-20, -11) with a flag
  tw_studio   a TV studio of 1978: orange curtain, wooden floor
  tw_quiet    the hole of tw_tee with nobody there      tw_clinic   a tall bright clinic room
  tw_awards   a dark blue hall with spotlights, for cups
Things: see PROPS at the bottom; sizes in parts/tiger.json.
"""
import math

import bag_kit as BK
import football_kit as FK
import golf_kit as G
import sets as S
import sets_school as K
from flight_kit import _label, _room, _screen
from sets import Batch, mat, plane

GOLD, WHITE, RED, GREEN, NAVY, INK = "#ffc928", "#ffffff", "#ef2b3d", "#3ee06a", "#13255c", "#16181f"
CLOTH = ("#ef4444", "#3b82f6", "#ffd23f", "#ffffff", "#22c1c3", "#ff8c2b", "#f472b6", "#a3e635", "#e2e8f0", "#9b5cf6")


# ------------------------------------------------------------------ places

def _fans(rng, spots, name="tw_fans"):
    """People in bright clothes at (x, y, z), looking at the camera side."""
    B, was = Batch(name), FK.CLOTH
    FK.CLOTH = CLOTH
    try:
        for (x, y, z) in spots:
            FK._fan(B, x + rng.uniform(-0.22, 0.22), y + rng.uniform(-0.15, 0.15), z, rng, face=True, scarf=0.0)
    finally:
        FK.CLOTH = was
    B.build(shadows=False)


def _bank(rng, y0, rows, half, gap=0.0, x0=0.0, rope=True, tint="#4fae2c"):
    """A grass bank full of fans from x -half to half (gap: nobody at |x| < gap), moved sideways by x0."""
    g, spots = [G._turf("tw_bank%d" % i, c, 0.72) for i, c in enumerate((tint, "#459c27"))], []
    xs = [-half + 1.2 + i * 2.45 for i in range(int(2 * half / 2.45))]
    parts = [(-half, half)] if not gap else [(-half, -gap), (gap, half)]
    B = Batch("tw_bank")
    for r in range(rows):
        y, z = y0 - r * 2.3, 0.15 + r * 1.35
        for (a, b) in parts:
            B.box((x0 + (a + b) / 2, y, z / 2), (b - a, 2.3, z), g[r % 2])
        spots += [(x0 + x + (r % 2) * 1.1, y, z) for x in xs if abs(x) >= gap + 1.0 and rng.random() < 0.95]
    if rope:
        post, line = mat("tw_post", "#f4f7fb", 0.5), mat("tw_rope", "#ffffff", 0.6)
        for (a, b) in parts:
            n = max(1, int((b - a) / 6))
            for i in range(n + 1):
                B.box((x0 + a + (b - a) * i / n, y0 + 1.7, 1.15), (0.2, 0.2, 2.3), post)
            B.box((x0 + (a + b) / 2, y0 + 1.7, 2.1), (b - a, 0.14, 0.16), line)
    B.build()
    _fans(rng, spots)


def _pines(rng, spots):
    B = Batch("tw_pines")
    leaf, trunk = [mat("tw_pine%d" % i, c, 0.85) for i, c in enumerate(("#2f7a48", "#3a8f52", "#276b3e"))], mat("tree_trunk", "#7a4a2c", 0.9)
    for (x, y, s) in spots:
        B.cone((x, y, 0), 0.9 * s, 0.6 * s, 9 * s, trunk, 8)
        for i in range(4):
            B.cone((x, y, (6.5 + i * 3.1) * s), (5.0 - i * 1.05) * s, 0.5 * s, 4.6 * s, leaf[(i + int(x)) % 3], 9, rng.uniform(0, 1))
    B.build()


def _bushes(rng, spots):
    """Round bushes full of pink and white flowers."""
    B = Batch("tw_bushes")
    leaf = mat("tw_bush", "#2f8f4a", 0.9)
    cols = [mat("tw_fl%d" % i, c, 0.8) for i, c in enumerate(("#ff5fa8", "#ff8cc4", "#ffffff", "#e8368f"))]
    for (x, y, s) in spots:
        B.cone((x, y, 0), 1.7 * s, 1.9 * s, 0.9 * s, leaf, 12)
        B.cone((x, y, 0.9 * s), 1.9 * s, 0.9 * s, 1.1 * s, leaf, 12)
        for _ in range(26):
            a, h = rng.uniform(0, 2 * math.pi), rng.uniform(0.15, 1.0)
            r = (1.95 - 0.95 * max(0.0, h - 0.45) / 0.55) * s
            B.box((x + r * math.cos(a), y + r * math.sin(a), 2.0 * h * s), (0.5 * s,) * 3, rng.choice(cols), rng.uniform(0, 90))
    B.build()


def _ground(a="#74cf38", b="#5fbd2e", rough="#4fae2c", y0=-10.0):
    S.plane("rough", -900, -900, 900, 900, 0.0, G._turf("rough", rough, 0.62))
    for i in range(-9, 10):
        S.plane("tw_stripe", i * 12 - 6, y0 - 60, i * 12 + 6, y0, 0.012, G._turf("tw_fw%d" % (i % 2), a if i % 2 else b))


def _putting(seed=1.0, c="#93e64a", rx=24, ry=8.6):
    G._blob("collar", 0, 0, rx + 3, ry + 1.6, 0.02, G._turf("collar", "#6cc936"), wob=0.04, seed=seed)
    G._blob("green", 0, 0, rx, ry, 0.035, G._turf("green", c, 0.84), wob=0.04, seed=seed)


def green(rng, lk):
    _ground()
    _putting()
    G._blob("tw_sand", 15, -11.2, 5.5, 2.2, 0.045, S._noise_mat("tw_sandm", "#fffaf0", "#eee6d4", scale=26.0, rough=0.95, bump=0.2), wob=0.13, seed=0.6, rim=0.4,
            rim_mat=G._turf("tw_lip", "#62c033"))
    _bank(rng, -15.5, 5, 46)
    _bushes(rng, [(-9, -11.6, 0.75), (-11.8, -12.0, 0.9), (-14.8, -11.7, 0.8), (22, -11.5, 0.9), (-24, -11.4, 1.0), (-27, -11.9, 0.9), (5.0, -12.3, 0.7), (7.4, -12.2, 0.62)])
    _pines(rng, [(x, y, rng.uniform(1.0, 1.5)) for x, y in ((-46, -36), (-35, -33), (-25, -37), (-15, -34), (-6, -38), (4, -34), (13, -38), (23, -33), (33, -37), (44, -34), (-40, -52), (-20, -54), (0, -55), (18, -53), (38, -54))])
    G._trees(rng, lambda x, y: abs(x) < 52 and y > -58, n=40, r0=50, r1=110)


def tee(rng, lk, fans=True):
    S.plane("rough", -900, -900, 900, 900, 0.0, G._turf("rough", "#4fae2c", 0.62))
    for i in range(-4, 16):
        S.plane("tw_stripe", -i * 8 - 8, -9.0, -i * 8, 9, 0.012, G._turf("tw_fw%d" % (i % 2), "#74cf38" if i % 2 else "#5fbd2e"))
    G._blob("teebox", 0, 0, 9, 5.2, 0.03, G._turf("green", "#93e64a", 0.84), wob=0.03)
    if fans:
        _bank(rng, -12.5, 4, 52)
    _bushes(rng, [(16, -9.8, 0.8), (19, -10.1, 0.95), (-15, -9.9, 0.85), (-31, -9.8, 1.0), (-34, -10.2, 0.85)])
    _pines(rng, [(x, y, rng.uniform(1.0, 1.5)) for x, y in ((-52, -28), (-41, -31), (-31, -27), (-21, -32), (-11, -28), (-2, -32), (8, -28), (17, -32), (27, -28), (38, -31), (-46, -46), (-26, -47), (-6, -48), (14, -47), (34, -48))])
    G._trees(rng, lambda x, y: abs(x) < 56 and y > -52, n=30, r0=52, r1=110)


def sea(rng, lk):
    """The course ends at y -11: a low cliff, then the ocean."""
    Z = -5.0
    S.plane("tw_sea", -900, -900, 900, 900, Z, S._noise_mat("tw_seam", "#2496e6", "#1a7ccb", scale=0.22, rough=0.25, bump=0.2))
    t, rock = G._turf("rough", "#4fae2c", 0.62), [mat("tw_rock%d" % i, c, 0.95) for i, c in enumerate(("#b08a63", "#9a7550", "#c29c74"))]
    S.plane("tw_land", -300, -11.5, 300, 300, 0.0, t)
    G._blob("tw_lawn", 0, 2, 40, 11, 0.012, G._turf("tw_fw1", "#74cf38"), wob=0.03)
    _putting(2.0, rx=19, ry=8.0)
    B = Batch("tw_cliff")
    for i in range(70):
        x = -105 + i * 3
        B.box((x, -12.0 + 0.5 * math.sin(i * 1.7), Z / 2 - 0.1), (3.3, 2.4 + (i % 3) * 0.5, -Z), rock[i % 3], yaw=8 * math.sin(i * 2.3))
    grass = G._turf("tw_capgrass", "#5fbd2e", 0.8)
    for (x0, y0, n, d, h0) in ((17, -78, 12, 1, 9), (-38, -128, 10, -1, 12)):                       # headlands left and right, with trees
        for i in range(n):
            x, y, r, h = x0 + d * i * 9, y0 - (i % 3) * 5, 11 + min(i, 4), h0 + 3 * math.sin(i * 1.3) + i * 1.2
            B.cone((x, y, Z), r, r * 0.8, h, rock[i % 3], 9, i)
            B.cone((x, y, Z + h), r * 0.82, r * 0.6, 1.2, grass, 9, i)
    B.build()
    P = Batch("tw_farpines")
    for i in range(9):
        x, y = 32 + i * 8, -80 - (i % 3) * 5
        P.cone((x, y, 4), 1.0, 0.7, 9, mat("tree_trunk", "#7a4a2c", 0.9), 6)
        for k in range(3):
            P.cone((x, y, 9 + k * 2.6), 4.6 - k * 1.2, 0.4, 4.0, mat("tw_pine0", "#2f7a48", 0.85), 8, i)
    P.build()
    W, foam = Batch("tw_waves"), mat("tw_foam", "#e6f7ff", 0.7)
    for _ in range(190):
        y = -rng.uniform(22, 190)
        W.box((rng.uniform(-1, 1) * (20 - y * 0.6), y, Z + 0.1), (rng.uniform(2.0, 4) - y * 0.03, 0.5, 0.12), foam)
    for (x, y, c, s) in ((-7, -62, "#ffffff", 1.0), (-15, -100, "#ffd23f", 1.1), (3.5, -92, "#ff8c8c", 0.9)):                 # sailing boats
        W.box((x, y, Z + 0.8), (6.0 * s, 1.8, 1.7), mat("tw_hull", "#8a5a34", 0.6))
        W.box((x, y, Z + 5.5), (0.25, 0.25, 9 * s), mat("tw_mast", "#f4f7fb", 0.6))
        W.cone((x - 0.2, y, Z + 2.2), 2.7 * s, 0.0, 8.0 * s, mat("tw_sail" + c, c, 0.7), 3, 0.5)
    W.build()
    _bank(rng, -8.9, 1, 42, gap=2.9)
    _fans(rng, [(s * (7.5 + i * 2.45 + (r % 2)), -11.0 - r * 1.2, 1.4 + r * 1.25) for s in (-1, 1) for r in range(2) for i in range(12)], "tw_fans2")
    M = Batch("tw_stand")
    for s in (-1, 1):
        for r in range(2):
            M.box((s * 21, -11.0 - r * 1.2, 0.7 + r * 0.62), (29, 1.3, 1.4 + r * 1.25), t)
    M.build()


def links(rng, lk):
    """Britain: pale dry grass, humps, a row of old stone houses with chimneys."""
    _ground("#b9cf62", "#a9c154", "#9fb45a")
    _putting(3.0, "#a8d95a")
    hump = [G._turf("tw_dune%d" % i, c, 0.7) for i, c in enumerate(("#a9b85a", "#c2c46c"))]
    B = Batch("tw_dunes")
    for i in range(26):
        B.cone((-62 + i * 5, -31 - (i * 7) % 9, 0), 7.5, 2.5, 2.4 + (i * 5) % 3, hump[i % 2], 14)
    for i in range(9):
        B.cone((-44 + i * 11, -10.6 - (i % 2), 0), 2.6, 1.0, 0.8, hump[i % 2], 12)
    B.build()
    H = Batch("tw_houses")
    st = [mat("tw_stone%d" % i, c, 0.9) for i, c in enumerate(("#c9b798", "#b8a78b", "#d6c8ac", "#a99b86"))]
    slate, win, ch = mat("tw_slate", "#59647a", 0.8), mat("tw_win", "#dff1ff", 0.3), mat("tw_chim", "#9a6a4c", 0.9)
    x = -66.0
    for i in range(14):
        w, h = 8.5 + (i * 3) % 4, 10 + (i * 5) % 6
        H.box((x + w / 2, -48, h / 2), (w - 0.3, 9, h), st[i % 4])
        for k in range(5):
            H.box((x + w / 2, -48, h + 0.5 + k * 1.0), (w + 0.6 - k * 0.2, 10 - k * 2.0, 1.0), slate)
        H.box((x + 1.6, -48, h + 4.6), (1.5, 2.0, 4.0), ch)
        for zz in (3.4, 7.4):
            for dx in (0.28, 0.72):
                H.box((x + w * dx, -43.4, zz), (1.7, 0.3, 2.4), win)
        x += w
    H.box((9, -50, 15), (7.5, 7.5, 30), st[1])                                                    # an old church tower
    H.cone((9, -50, 30), 5.0, 0.0, 12, slate, 4, math.pi / 4)
    H.build()
    _bank(rng, -15.5, 4, 46, tint="#a9b85a")


def water(rng, lk):
    """The short hole over water. Tee at the origin; on screen right a stream, a small green and its flag."""
    S.plane("rough", -900, -900, 900, 900, 0.0, G._turf("rough", "#4fae2c", 0.62))
    G._blob("teebox", 0, 0, 8, 4.6, 0.03, G._turf("green", "#93e64a", 0.84), wob=0.03)
    G._blob("tw_stream", -21, 0.5, 12.5, 5.2, 0.05, mat("pond", "#2fa4ec", 0.06), wob=0.06, seed=2.0, rim=0.4, rim_mat=mat("pond_rim", "#d9cfb6", 0.9))
    B, foam = Batch("tw_ripples"), mat("tw_ripple", "#bfe6ff", 0.5)
    for _ in range(26):
        B.box((rng.uniform(-30, -12), rng.uniform(-2.8, 3.6), 0.07), (rng.uniform(0.8, 2.2), 0.14, 0.03), foam)
    bank = [G._turf("tw_wb%d" % i, c, 0.8) for i, c in enumerate(("#62c033", "#7fd944"))]
    B.box((-21, -7.6, 0.55), (34, 3.0, 1.1), bank[0])                                              # the bank the ball rolls back from
    B.box((-21, -11.6, 0.9), (34, 6.0, 1.8), bank[1])
    B.build()
    G._blob("tw_hole12", -20.5, -11.4, 8.5, 2.3, 1.83, G._turf("green", "#93e64a", 0.84), wob=0.03)
    for (x, r) in ((-28.5, 2.6), (-13.5, 2.4)):
        G._blob("tw_sand", x, -9.9, r, 1.0, 1.84, S._noise_mat("tw_sandm", "#fffaf0", "#eee6d4", scale=26.0, rough=0.95, bump=0.2), wob=0.1, seed=x)
    f = __import__("proplib").build("golf_flag")
    f.location = (-20.5, -11.4, 1.84)
    _bushes(rng, [(-34 + i * 3.1, -15.4, 0.7) for i in range(9)] + [(-5, -10.5, 0.9), (3, -10.8, 0.8), (6, -10.4, 0.9), (13, -10.5, 1.0)])
    _bank(rng, -18.0, 5, 36, x0=-16.0)
    _pines(rng, [(x, y, rng.uniform(1.0, 1.4)) for x, y in ((-46, -24), (-38, -28), (-30, -24), (-23, -30), (-15, -26), (-7, -31), (2, -28), (11, -32), (20, -28), (30, -31), (-40, -42), (-22, -44), (-4, -45), (14, -44))])
    G._trees(rng, lambda x, y: abs(x) < 52 and y > -48, n=30, r0=50, r1=110)


def studio(rng, lk):
    """A TV studio of 1978."""
    def back(B, y):
        c = [mat("st_c%d" % i, v, 0.9) for i, v in enumerate(("#ff9a3c", "#e8702a", "#ffb45a", "#c9551d"))]
        for i in range(34):
            B.box((-16.5 + i, y + 0.4 + 0.25 * (i % 2), 17), (0.98, 0.5, 34), c[(i // 2) % 2 if i % 2 else 2 + (i // 2) % 2])
        for (r, col) in ((6.2, "#7a3513"), (5.2, "#ffd27a"), (4.2, "#e8702a"), (3.2, "#fff0cf")):           # the big sun on the wall
            for k in range(28):
                a = math.pi * (k + 0.5) / 28
                B.box((r * math.cos(a), y + 1.0 + (6.5 - r) * 0.1, 7.4 + r * math.sin(a)), (1.0, 0.3, 1.0), mat("st_s" + col, col, 0.8))
        B.box((0, y + 2.6, 0.4), (30, 5.0, 0.8), mat("st_step", "#7a3f1c", 0.5))
    _room("st", "#e8702a", "#7a3513", K.checker_mat("st_floorm", "#b06a34", "#a05e2c", 2.2, rough=0.3), back)
    B = Batch("st_lamps")
    for x in (-9, -3, 3, 9):
        B.box((x, -9.0, 17.0), (0.3, 0.3, 3.0), mat("st_rod", "#39302b", 0.6))
        B.box((x, -8.8, 15.2), (2.4, 1.6, 2.0), mat("st_box", "#2b2522", 0.6))
        B.box((x, -7.9, 15.1), (1.9, 0.2, 1.5), S.emit_mat("st_lit", "#fff3c4", 2.2))
    B.build()


def awards(rng, lk):
    def back(B, y):
        for i in range(34):
            B.box((-16.5 + i, y + 0.4 + 0.25 * (i % 2), 19), (0.98, 0.5, 38), mat("aw_c%d" % (i % 2), ("#2a55c8", "#2148ad")[i % 2], 0.9))
        for x in (-12, -6, 0, 6, 12):
            B.box((x, y + 1.1, 15.5), (1.6, 0.6, 1.6), S.emit_mat("aw_lit", "#fff3c4", 2.0))
        B.box((0, y + 2.4, 0.5), (32, 4.0, 1.0), mat("aw_step", "#0f235c", 0.5))
        B.box((0, y + 4.45, 0.86), (32, 0.15, 0.25), S.emit_mat("aw_line", "#ffd23f", 1.3))
    _room("aw", "#1d3f9e", "#0f235c", K.checker_mat("aw_floorm", "#2b56c4", "#244bb0", 3.0, rough=0.18), back)


def quiet(rng, lk):
    """The same kind of hole with nobody there (early in the morning: use the look "dusk")."""
    tee(rng, lk, fans=False)
    G._trees(rng, lambda x, y: y > -16 or y < -30, n=40, r0=18, r1=40)


def clinic(rng, lk):
    """A tall bright clinic room: window, cupboard, clean floor. The prop exam_bed fits at the back."""
    def back(B, y):
        wh, sky = mat("cl_white", "#ffffff", 0.5), S.emit_mat("cl_sky", "#bfe6ff", 1.1)
        for x in (-10.5, 10.5):
            B.box((x, y + 0.1, 9.0), (6.0, 0.2, 7.0), wh)
            B.box((x, y + 0.2, 9.0), (5.4, 0.12, 6.4), sky)
            B.box((x, y + 0.3, 9.0), (0.2, 0.1, 6.4), wh)
        B.box((0, y + 0.9, 2.0), (12, 1.8, 4.0), mat("cl_cup", "#f4f8fb", 0.5))
        B.box((0, y + 1.0, 4.1), (12.4, 2.1, 0.25), mat("cl_top", "#9fb3c8", 0.3))
        for x in (-3, 0, 3):
            B.box((x, y + 1.85, 2.0), (0.14, 0.1, 3.6), mat("cl_line", "#c5d3df", 0.5))
        B.box((0, y - 0.25, 32), (34, 0.5, 16.2), mat("cl_wall", "#cfeee6", 0.85))                   # higher than the other rooms: tall pictures
        B.box((0, y + 0.15, 13.6), (1.1, 0.2, 3.4), mat("cl_red", "#ef4444", 0.5))
        B.box((0, y + 0.15, 13.6), (3.4, 0.2, 1.1), mat("cl_red", "#ef4444", 0.5))
    _room("cl", "#cfeee6", "#6fc3ba", K.checker_mat("cl_floorm", "#e9f3f4", "#d5e6e9", 2.6, rough=0.2), back)


SETS = dict(tw_quiet=quiet, tw_clinic=clinic, tw_green=green, tw_tee=tee, tw_sea=sea, tw_links=links, tw_water=water, tw_studio=studio, tw_awards=awards)


def build(name, rng, lk):
    SETS[name](rng, lk)


# ------------------------------------------------------------------ things

def hole_cup(k):                                             # the hole, a bit bigger than life so a phone shows it
    k.cyl(0.82, 0.03, (0, 0, 0.055), "#ffffff", sides=40, bevel=0, emit=0.2)
    k.cyl(0.70, 0.04, (0, 0, 0.06), "#0b0f0c", sides=40, bevel=0, rough=1.0)


def long_grass(k):                                           # the rough beside a green: 7 wide, tufts up to 1.5 high
    import random
    rng, B = random.Random(4), Batch(k.name)
    g = [mat("tw_tuft%d" % i, c, 0.95) for i, c in enumerate(("#3f9a2b", "#57b336", "#2f8424", "#6cc43e"))]
    for _ in range(170):
        x, y = rng.uniform(-3.4, 3.4), rng.uniform(-1.3, 1.3)
        B.cone((x, y, 0), 0.26, 0.0, rng.uniform(0.7, 1.5), rng.choice(g), 4, rng.uniform(0, 3))
    for o in B.build():
        o.parent = k.root


def _tour(k, title, rows, w=11.4, z0=5.6, rh=2.15, c="#0b3a2a"):
    """A leader board on two posts: title on gold, then rows (left, right, colour of the right part)."""
    h = 1.9 + rh * len(rows) + 0.5
    for x in (-w / 2 + 0.8, w / 2 - 0.8):
        k.box((0.5, 0.5, z0 + h), (x, -0.4, (z0 + h) / 2), "#e6ebf2", bevel=0.08)
    k.box((w, 0.5, h), (0, 0, z0 + h / 2), "#f4f7fb", bevel=0.15)
    k.box((w - 0.5, 0.2, h - 0.5), (0, 0.24, z0 + h / 2), c, bevel=0.08, rough=0.7)
    top = z0 + h - 0.25
    k.box((w - 0.5, 0.3, 1.7), (0, 0.24, top - 0.85), GOLD, bevel=0.06)
    _label(k, title, (0, 0.44, top - 0.85), 1.15, INK)
    for i, (a, b, col) in enumerate(rows):
        z = top - 1.7 - rh * (i + 0.5) - 0.05
        if i:
            k.box((w - 1.2, 0.08, 0.07), (0, 0.36, z + rh / 2), "#ffffff", bevel=0)
        o = _label(k, a, (w / 2 - 0.9 if b else 0, 0.4, z), 1.25, WHITE, 0.6)
        if b:
            o.data.align_x = "LEFT"
            p = _label(k, b, (-w / 2 + 0.9, 0.4, z), 1.9 if len(b) < 4 else 1.35, {WHITE: WHITE, GREEN: "#4dff6e", GOLD: "#ffd84a"}.get(col, "#ff5a5a"), 1.3)
            p.data.align_x = "RIGHT"


BOARDS = {                                                   # prop: (title, rows). Part 1 keeps his name back: THE KID
    "tour_nine": ("HOLES 1 TO 9", (("SHOTS", "40", "#ff6b6b"),)),
    "tour_nine2": ("HOLES 1 TO 9", (("SHOTS", "40", "#ff6b6b"), ("TOO MANY", "4", "#ff6b6b"))),
    "tour_day3": ("DAY 3, 1997", (("THE KID", "-15", GREEN), ("SECOND", "-6", WHITE))),
    "tour_97": ("FINAL, 1997", (("THE KID", "-18", GREEN), ("SECOND", "-6", WHITE))),
    "tour_us": ("US OPEN 2000", (("TIGER", "-12", GREEN),)),
    "tour_us2": ("US OPEN 2000", (("TIGER", "-12", GREEN), ("SECOND", "+3", "#ff6b6b"))),
    "tour_pga": ("1 HOLE LEFT", (("TIGER", "-17", WHITE), ("BOB MAY", "-17", WHITE))),
    "tour_tied": ("US OPEN 2008", (("ROCCO", "-1", WHITE), ("TIGER", "-1", WHITE))),
    "tour_behind": ("US OPEN 2008", (("ROCCO", "1ST", GREEN), ("TIGER", "1 BEHIND", "#ff6b6b"))),
    "tour_two": ("MASTERS 2019", (("MOLINARI", "1ST", GREEN), ("TIGER", "2 BEHIND", "#ff6b6b"))),
    "tour_level": ("MASTERS 2019", (("MOLINARI", "LEVEL", GOLD), ("TIGER", "LEVEL", GOLD))),
    "tour_low": ("GOLF", (("FEWEST SHOTS", "", GREEN), ("WINS", "", GREEN))),
    "tour_zero": ("MAJORS WON", (("IN FRONT", "14", GREEN), ("FROM BEHIND", "0", "#ff6b6b"))),
}


def _board(name):
    def fn(k):
        t, rows = BOARDS[name]
        _tour(k, t, rows, w=13.0 if name in ("tour_two", "tour_level", "tour_zero") else 11.4)
    fn.__name__ = name
    return fn


def rank_screen(k):                                          # a big screen; the number comes as signs at z 7.6
    _screen(k, 11.4, 6.6, 4.6)
    _label(k, "WORLD RANKING", (0, 0.56, 9.85), 1.08, GOLD, 0.8)


def champ_block(k):                                          # the number one step: 5 x 4, 8 high (it can sink into the ground)
    k.box((5.0, 4.0, 8.0), (0, 0, 4.0), "#f4f7fb", bevel=0.15, rough=0.5)
    k.box((5.3, 4.3, 0.5), (0, 0, 7.8), GOLD, bevel=0.12, rough=0.35)
    _label(k, "1", (0, 2.06, 5.3), 3.4, "#e0a91f")


LADDER = ("1", "50", "200", "500", "900", "1,199")


def rank_tower(k):                                           # the world ranking as a tall tower, 9 wide: a number every 8 studs, "1" on top with its middle at z 44
    h = 8.0
    for i, n in enumerate(LADDER):
        z = 44 - i * h
        k.box((9.0, 1.0, h - 0.25), (0, 0, z), ("#1d3f9e", "#2f62c9")[i % 2], bevel=0.12, rough=0.6)
        k.box((9.3, 1.2, 0.3), (0, 0, z + h / 2), "#ffffff", bevel=0.06)
        _label(k, n, (0, 0.62, z + 1.2), 3.6 if len(n) < 4 else 2.9, GOLD if n == "1" else ("#ff6b6b" if n == "1,199" else WHITE), 0.5)


def _plinth(k, h=3.0):
    k.box((2.9, 2.4, h), (0, 0, h / 2), "#f4f7fb", bevel=0.12, rough=0.5)
    k.box((3.2, 2.7, 0.3), (0, 0, h - 0.15), GOLD, bevel=0.08, rough=0.35)


def plinth(k):
    _plinth(k)


SILV, SILV2 = "#dbe3ee", "#f6f9fd"


def us_cup(k):                                               # a tall silver cup with two handles and a lid, 4.4 high
    k.cyl(0.95, 0.4, (0, 0, 0.2), "#3a2416", sides=32)
    k.cyl(0.7, 0.35, (0, 0, 0.55), SILV, r2=0.35, sides=32, rough=0.2)
    k.cyl(0.2, 0.7, (0, 0, 1.0), SILV2, sides=20, rough=0.2)
    k.cyl(0.35, 0.6, (0, 0, 1.55), SILV, r2=0.85, sides=32, rough=0.2)
    k.cyl(0.85, 1.4, (0, 0, 2.55), SILV2, r2=0.95, sides=32, rough=0.2)
    k.cyl(1.02, 0.18, (0, 0, 3.3), SILV, sides=32, rough=0.2)
    k.cyl(0.95, 0.5, (0, 0, 3.6), SILV2, r2=0.2, sides=32, rough=0.2)
    k.sphere(0.24, (0, 0, 4.05), GOLD, rough=0.25)
    for x in (-1, 1):
        k.torus(0.62, 0.12, (x * 1.12, 0, 2.65), SILV, rot=(90, 0, 0), rough=0.25)


def open_jug(k):                                             # a silver jug with a handle and a spout, 4.2 high
    k.cyl(0.9, 0.4, (0, 0, 0.2), "#3a2416", sides=32)
    k.cyl(0.7, 0.3, (0, 0, 0.55), SILV, r2=0.4, sides=32, rough=0.2)
    k.cyl(0.45, 0.6, (0, 0, 0.95), SILV, r2=0.95, sides=32, rough=0.2)
    k.cyl(0.95, 1.0, (0, 0, 1.75), SILV2, r2=0.75, sides=32, rough=0.2)
    k.cyl(0.75, 1.3, (0, 0, 2.85), SILV, r2=0.42, sides=32, rough=0.2)
    k.cyl(0.42, 0.5, (0, 0, 3.7), SILV2, r2=0.6, sides=32, rough=0.2)
    k.box((0.7, 0.4, 0.28), (-0.62, 0, 3.8), SILV2, rot=(0, 24, 0), bevel=0.1, rough=0.2)
    k.torus(0.8, 0.13, (0.78, 0, 2.7), SILV, rot=(90, 0, 0), rough=0.25)


def pga_cup(k):                                              # a huge round silver bowl with handles, 4.0 high
    k.cyl(1.05, 0.45, (0, 0, 0.22), "#3a2416", sides=32)
    k.cyl(0.8, 0.35, (0, 0, 0.6), SILV, r2=0.4, sides=32, rough=0.2)
    k.cyl(0.28, 0.5, (0, 0, 1.0), SILV2, sides=20, rough=0.2)
    k.cyl(0.5, 0.9, (0, 0, 1.65), SILV, r2=1.25, sides=36, rough=0.2)
    k.cyl(1.25, 0.9, (0, 0, 2.5), SILV2, r2=1.3, sides=36, rough=0.2)
    k.cyl(1.38, 0.18, (0, 0, 3.0), SILV, sides=36, rough=0.2)
    k.cyl(1.2, 0.55, (0, 0, 3.35), SILV2, r2=0.25, sides=36, rough=0.2)
    k.sphere(0.25, (0, 0, 3.8), GOLD, rough=0.25)
    for x in (-1, 1):
        k.torus(0.55, 0.13, (x * 1.5, 0, 2.45), SILV, rot=(90, 0, 0), rough=0.25)


def green_coat(k):                                           # a plain green jacket on a stand, 4.3 high, no badge
    k.cyl(0.8, 0.2, (0, 0, 0.1), "#3a2416", sides=28)
    k.cyl(0.1, 1.4, (0, 0, 0.8), "#8a5a34", sides=12)
    g, d = "#12804a", "#0b5c34"
    k.box((1.9, 0.9, 2.5), (0, 0, 2.6), g, bevel=0.18, rough=0.9)
    k.box((0.62, 0.72, 2.3), (1.24, 0, 2.55), g, rot=(0, -9, 0), bevel=0.16, rough=0.9)
    k.box((0.62, 0.72, 2.3), (-1.24, 0, 2.55), g, rot=(0, 9, 0), bevel=0.16, rough=0.9)
    for s in (-1, 1):
        k.box((0.42, 0.14, 1.3), (s * 0.3, 0.46, 3.2), d, rot=(0, s * 20, 0), bevel=0.05, rough=0.9)
    k.box((0.5, 0.1, 0.9), (0, 0.44, 3.45), WHITE, bevel=0.04)
    for z in (2.3, 1.8):
        k.cyl(0.1, 0.08, (0, 0.5, z), GOLD, rot=(90, 0, 0), sides=14)
    k.cyl(0.08, 0.5, (0, 0, 4.05), "#9aa3b2", sides=10)


def tv_cam(k):                                               # an old studio camera on wheels, looking along +y; 3 wide, 6.2 high
    k.cyl(1.3, 0.25, (0, 0, 0.45), "#39302b", sides=6)
    for i in range(3):
        a = 2 * math.pi * i / 3
        k.sphere(0.25, (1.1 * math.cos(a), 1.1 * math.sin(a), 0.25), "#16181f")
    k.cyl(0.28, 3.2, (0, 0, 2.1), "#8b93a7", sides=16)
    k.box((1.9, 3.0, 1.9), (0, 0, 4.7), "#4a5568", bevel=0.18)
    k.box((1.96, 0.5, 1.96), (0, -0.9, 4.7), "#ff8a1f", bevel=0.1)
    k.cyl(0.62, 1.1, (0, 1.9, 4.7), INK, rot=(90, 0, 0), sides=24)
    k.cyl(0.5, 0.1, (0, 2.46, 4.7), "#6fb7e8", rot=(90, 0, 0), sides=24, rough=0.1)
    k.box((0.5, 0.5, 0.4), (0.5, 0.9, 5.85), "#ff1f2e", bevel=0.08, emit=2.0)
    for s in (-1, 1):
        k.cyl(0.55, 0.35, (0, s * 0.62 - 0.2, 6.1), "#2b2522", rot=(0, 90, 0), sides=20)


def on_air(k):                                               # a red lamp sign, 6 x 2
    k.box((6.0, 0.6, 2.2), (0, 0, 1.1), "#2b0d10", bevel=0.2)
    k.box((5.5, 0.3, 1.7), (0, 0.25, 1.1), "#ff1f2e", bevel=0.1, emit=1.1)
    _label(k, "ON AIR", (0, 0.44, 1.1), 1.15, WHITE, 1.2)


def putt_mat(k):                                             # the strip of green carpet in the studio, 9 x 4, with a hole at x -3.4
    k.box((9.6, 4.4, 0.12), (0, 0, 0.06), "#5a2c10", bevel=0.04)
    k.box((9.2, 4.0, 0.16), (0, 0, 0.08), "#4fbf45", bevel=0.04, rough=1.0)


def old_tv(k):                                               # a giant wooden TV of 1978, 9.4 wide and 9.6 high; the open screen is 6.4 x 6 with its floor at z 1.9
    w, d = "#8a4f24", "#5f3416"
    for (sz, c) in (((9.4, 3.4, 1.5), (0, 0, 1.15)), ((9.4, 3.4, 1.3), (0, 0, 8.55)), ((0.9, 3.4, 9.2), (4.25, 0, 4.6)), ((2.1, 3.4, 9.2), (-3.65, 0, 4.6))):
        k.box(sz, c, w, bevel=0.18, rough=0.55)
    k.box((6.6, 0.3, 6.4), (0.55, -1.6, 4.9), "#ffb45a", bevel=0, emit=0.5)
    for (r, c) in ((2.5, "#e8702a"), (1.7, "#ffe2a0")):
        k.cyl(r, 0.1, (0.55, -1.4 + (2.5 - r) * 0.05, 4.9), c, rot=(90, 0, 0), sides=36, emit=0.4, bevel=0)
    for z in (7.2, 5.4):
        k.cyl(0.62, 0.4, (-3.65, 1.75, z), "#e6d3a8", rot=(90, 0, 0), sides=24)
        k.box((0.14, 0.2, 0.9), (-3.65, 2.0, z), d, rot=(0, 30, 0), bevel=0.02)
    for i in range(6):
        k.box((1.3, 0.12, 0.14), (-3.65, 1.74, 3.9 - i * 0.34), d, bevel=0.02)
    for s in (-1, 1):
        k.cyl(0.07, 4.4, (s * 1.3, 0, 11.0), "#c7ced9", rot=(0, s * 32, 0), sides=8)
        k.sphere(0.2, (s * 2.45, 0, 12.85), "#c7ced9")
        k.cyl(0.22, 0.6, (s * 3.9, 0, 0.3), d, sides=12)


def _scan(k, w=9.0, h=11.0):
    k.box((w + 0.7, 0.5, h + 0.7), (0, 0, h / 2 + 0.35), "#dfe5ee", bevel=0.2)
    k.box((w, 0.2, h), (0, 0.24, h / 2 + 0.35), "#0c2340", bevel=0.05, emit=0.35)


BONE, BONE2 = "#e9f4ff", "#a9cdf0"


def _leg(k, ring=False, cracks=True):
    _scan(k)
    k.cyl(0.75, 3.4, (0, 0.5, 9.6), BONE, sides=20, emit=0.5)                          # thigh bone, knee, shin
    for s in (-1, 1):
        k.sphere(0.95, (s * 0.72, 0.5, 7.7), BONE, scale=(1, 0.5, 0.85), emit=0.5)
        k.sphere(0.9, (s * 0.66, 0.5, 6.1), BONE, scale=(1, 0.5, 0.7), emit=0.5)
    k.sphere(0.62, (0, 0.9, 7.3), BONE2, scale=(1, 0.5, 1.1), emit=0.4)
    k.cyl(0.78, 4.9, (0.1, 0.5, 3.5), BONE, r2=0.95, sides=20, emit=0.5)
    k.cyl(0.3, 4.9, (-1.35, 0.45, 3.5), BONE2, sides=14, emit=0.4)
    k.sphere(1.0, (0, 0.5, 1.1), BONE, scale=(1.1, 0.5, 0.6), emit=0.5)
    if cracks:
        for z in (4.6, 2.9):                                                                # the two cracks
            for i, (dx, dz, r) in enumerate(((-0.62, 0.16, 28), (-0.2, -0.05, -34), (0.22, 0.14, 30), (0.66, -0.08, -28))):
                k.box((0.56, 0.5, 0.2), (0.1 + dx, 1.15, z + dz), "#ff1f2e", rot=(0, r, 0), bevel=0.02, emit=1.6)
    if ring:
        k.torus(2.1, 0.2, (0, 1.2, 6.9), "#ff1f2e", rot=(90, 0, 0), emit=1.4)


def leg_scan(k):
    _leg(k)


def knee_scan(k):
    _leg(k, True)


def _spine(k, fixed):
    _scan(k, 7.6, 11.0)
    for i in range(7):
        x, z = 0.28 * math.sin(i * 0.9), 10.3 - i * 1.18
        hot = i >= 4 and i < 6
        k.box((2.0 + 0.1 * i, 0.5, 0.78), (x, 0.55, z), ("#3ee06a" if fixed else "#ff5b5b") if hot else BONE, bevel=0.16, emit=0.8 if hot else 0.5)
        for s in (-1, 1):
            k.box((0.9, 0.3, 0.3), (x + s * (1.35 + 0.05 * i), 0.5, z), BONE2, rot=(0, s * 16, 0), bevel=0.08, emit=0.4)
    k.box((4.6, 0.5, 1.1), (0, 0.5, 1.9), BONE2, bevel=0.3, emit=0.4)                      # hips
    if fixed:
        x = 0.28 * math.sin(4.5 * 0.9)
        for s in (-1, 1):
            k.box((0.34, 0.4, 2.3), (x + s * 0.72, 1.0, 10.3 - 4.5 * 1.18), "#ffc928", bevel=0.08, emit=0.6)
            for dz in (-0.59, 0.59):
                k.cyl(0.24, 0.3, (x + s * 0.72, 1.3, 10.3 - 4.5 * 1.18 + dz), "#fff3c4", rot=(90, 0, 0), sides=6, emit=0.5)


def spine_scan(k):
    _spine(k, False)


def spine_fixed(k):
    _spine(k, True)


def crutches(k):                                             # two crutches side by side, 4.6 high
    for s in (-1, 1):
        for d in (-0.2, 0.2):
            k.cyl(0.08, 3.4, (s * 0.5 + d * (1 if True else 0), 0, 2.7), "#d9a45b", sides=10)
        k.cyl(0.1, 1.3, (s * 0.5, 0, 0.62), "#d9a45b", sides=10)
        k.box((0.8, 0.34, 0.3), (s * 0.5, 0, 4.45), "#3b4252", bevel=0.1)
        k.box((0.5, 0.2, 0.16), (s * 0.5, 0, 2.9), "#3b4252", bevel=0.05)
        k.cyl(0.14, 0.2, (s * 0.5, 0, 0.1), "#16181f", sides=10)


def news_leg(k):                                             # the news on a big screen: 11 x 8.6 on posts
    _screen(k, 11.4, 8.0, 5.2)
    k.box((10.9, 0.3, 1.9), (0, 0.44, 12.0), RED, bevel=0.05, emit=0.4)
    _label(k, "NEWS", (0, 0.66, 12.0), 1.5, WHITE, 0.9)
    _label(k, "2 CRACKS", (0, 0.58, 9.6), 1.6, WHITE, 0.9)
    _label(k, "AND A TORN", (0, 0.58, 7.9), 1.2, GOLD, 0.9)
    _label(k, "KNEE", (0, 0.58, 6.3), 1.3, GOLD, 0.9)


def tall_tee(k):                                             # a wooden tee with a ball, big, for close-ups
    k.cyl(0.05, 0.4, (0, 0, 0.2), "#ffd23f", r2=0.14, sides=14, bevel=0)


PROPS = {f.__name__: f for f in (hole_cup, long_grass, rank_screen, champ_block, rank_tower, plinth, us_cup, open_jug, pga_cup, green_coat, tv_cam, on_air, putt_mat, old_tv,
                                 leg_scan, knee_scan, spine_scan, spine_fixed, crutches, news_leg, tall_tee)}
PROPS.update({n: _board(n) for n in BOARDS})
_ = BK
