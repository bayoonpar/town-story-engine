"""Kit for the true story of Abebe Bikila, Rome 1960 (examples/true3).  Sets (camera on +y, people near the origin) and props: bounce/parts/rome.md"""
import math
import random

import football_kit as FK
import golf_kit as G
import sets as S
import sets_school as K
import swim_kit as W
from sets import Batch, emit_mat, mat

BLUE, NAVY, GOLD, WHITE, INK, RED, GREEN, WOOD = "#1d6bff", "#12265e", "#ffc21a", "#ffffff", "#141021", "#e23a3a", "#12a150", "#8a4b22"
STONE, STONE2, STONE3 = "#f0dcb4", "#dcc294", "#c9ab78"


def _write(k, body, loc, size, color, emit=0.0):
    t = K.text(body, (0, 0, 0), size, color, emit=emit)
    t.parent, t.location = k.root, loc
    return t


def _arch(B, x, y, w, h, d, m, n=12):
    """Fills the corners of a round-topped opening (middle x, width w, top at height h, thickness d)."""
    r = w / 2
    for i in range(n):
        u = -r + w * (i + 0.5) / n
        z = h - r + math.sqrt(max(0.0, r * r - u * u))
        B.box((x + u, y, (z + h + 0.02) / 2), (w / n + 0.01, d, h - z + 0.02), m)


def _stones(size=2.2):
    return W.tiles("rm_stone", "#b9a78c", "#a8967c", "#7c6c57", size)


def _ground(x=7.5, grass="#8fae4a"):
    S.plane("rm_grass", -900, -900, 900, 900, 0.0, G._turf("rough", grass, 0.62))
    S.plane("rm_verge", -x - 3, -900, x + 3, 200, 0.02, S._noise_mat("rm_verge", "#d9bb88", "#cda873", scale=18.0, rough=1.0, bump=0.1))
    S.plane("rm_road", -x, -900, x, 200, 0.035, _stones())


def _pine(B, x, y, h, r):
    """The umbrella pines of Rome: a long bare trunk and a flat green roof."""
    trunk, l1, l2 = mat("rm_trunk", "#8d5f3c", 0.95), mat("rm_pine", "#2f7d3a", 0.95), mat("rm_pine2", "#3c9147", 0.95)
    for i in range(5):
        B.box((x + 0.12 * i, y, h * (i + 0.5) / 5), (1.3 - 0.1 * i, 1.3 - 0.1 * i, h / 5 + 0.1), trunk, 10 * (i % 2))
    for j, (q, z) in enumerate(((1.0, 0.0), (0.86, 1.3), (0.55, 2.4))):
        for a in range(3):
            B.box((x + 0.5, y, h + z), (2 * r * q * 0.93, 2 * r * q * 0.6, 1.4), (l1, l2)[j % 2], 60 * a)


def _torch_man(B, x, y, side, rng):
    """A soldier far away with a burning torch."""
    u, sk, ink = mat("rm_uni", "#6d7a45", 0.9), mat("rm_sk", rng.choice(("#eab892", "#d9a07a", "#f5cdb0")), 0.8), mat("rm_ink", "#16181f", 0.6)
    B.box((x, y, 0.95), (1.5, 0.8, 1.9), mat("rm_uni2", "#56613a", 0.9))
    B.box((x, y, 2.9), (1.6, 0.85, 2.0), u)
    B.box((x, y, 4.5), (1.1, 1.0, 1.1), sk)
    B.box((x, y, 5.15), (1.35, 1.3, 0.5), mat("rm_helm", "#4c5733", 0.5))
    for q in (-1, 1):
        B.box((x + 0.24 * q, y + 0.52, 4.6), (0.13, 0.05, 0.26), ink)
    B.box((x - side * 1.05, y, 2.9), (0.55, 0.6, 1.9), u)
    B.box((x + side * 1.05, y + 0.6, 3.9), (0.55, 1.5, 0.6), u)
    _flame(B, x + side * 1.05, y + 1.3, 3.2)


def _flame(B, x, y, z, s=1.0):
    B.box((x, y, z + 1.1 * s), (0.28 * s, 0.28 * s, 2.4 * s), mat("rm_stick", "#6b4524", 0.9))
    for (w, h, c, e, dz) in ((1.15, 1.3, "#ff7a1a", 3.0, 2.8), (0.8, 1.1, "#ffb52e", 4.0, 3.5), (0.42, 0.9, "#ffe680", 5.0, 4.2)):
        B.box((x, y, z + dz * s), (w * s, w * s, h * s), emit_mat("rm_fl" + c, c, e), 45)


def _ruins(B, rng, xs, ys):
    c = [mat("rm_col%d" % i, q, 0.9) for i, q in enumerate((STONE, STONE2, STONE3))]
    for i, y in enumerate(ys):
        for sx in (-1, 1):
            if rng.random() < 0.3:
                continue
            x, h = sx * (xs + rng.uniform(0, 3)), rng.choice((4.0, 7.0, 10.0, 10.0))
            B.box((x, y, 0.5), (3.0, 3.0, 1.0), c[1])
            for j in range(int(h / 2)):
                B.box((x, y, 2.0 + 2 * j), (1.9 - 0.05 * j, 1.9 - 0.05 * j, 1.94), c[j % 2])
            if h > 9:
                B.box((x, y, h + 1.3), (3.0, 3.0, 0.9), c[1])
            if rng.random() < 0.5:
                B.box((x + sx * 5, y - 4, 1.1), (5.0, 3.0, 2.2), c[2], rng.uniform(-20, 20))


def _aqueduct(B, y, x0=-130, n=17):
    a, b = mat("rm_aq", "#e2b98a", 0.9), mat("rm_aq2", "#cf9f6f", 0.9)
    for i in range(n):
        x = x0 + 16 * i
        B.box((x, y, 13), (4.0, 5, 26), a)
        B.box((x + 8, y, 27.5), (16.1, 5, 7), a)
        _arch(B, x + 8, y, 12, 24.2, 4.6, b)
        B.box((x + 8, y, 31.6), (16.1, 6.4, 1.2), b)


def road(rng, lk):
    """The old stone road out of Rome. At night soldiers with torches stand all along it."""
    night = bool(lk.get("night"))
    _ground()
    B = Batch("rm_things")
    for sx in (-1, 1):                                                                # a low stone edge
        for i in range(70):
            B.box((sx * 8.0, 14 - 3.0 * i, 0.3), (0.9, 2.8, 0.6), mat("rm_kerb%d" % (i % 2), (STONE2, STONE3)[i % 2], 0.9))
    _ruins(B, rng, 15.5, [-12 - 13 * i for i in range(11)])
    _aqueduct(B, -235)
    _colosseum(B, -58, -128, 26)
    for (x, y, h, r) in ((-21, -22, 19, 8), (22, -38, 22, 9), (-25, -62, 24, 9), (25, -84, 20, 8), (-22, -104, 23, 9), (28, -128, 25, 10), (-29, -142, 22, 9), (38, -12, 21, 8), (-40, -8, 20, 8)):
        _pine(B, x, y, h, r)
    if night:
        for i in range(18):
            for sx in (-1, 1):
                _torch_man(B, sx * 10.2, -12 - 8.5 * i - (4 if sx > 0 else 0), -sx, rng)
        for y in (-4, -34, -70, -110):
            for sx in (-1, 1):
                S.point((sx * 8.5, y, 7.5), "#ff9a3c", 900.0, 0.8)
    B.build()
    _hills()


def _hills(c=("#6f9a4a", "#5f8d46", "#7fa854")):
    k = __import__("proplib").Kit("rm_hills")
    for i, (x, y, a, b, h) in enumerate(((-130, -340, 120, 40, 32), (120, -360, 140, 40, 40), (-10, -430, 150, 40, 30), (260, -300, 110, 40, 34), (-280, -290, 110, 40, 36))):
        k.sphere(1.0, (x, y, -3), c[i % 3], scale=(a, b, h), rough=1.0)


def arch(rng, lk):
    """The finish: a huge old arch across the road (the runners come through the middle, 10 wide), people on both sides."""
    night = bool(lk.get("night"))
    _ground(13, "#a9a06a")
    S.plane("rm_square", -60, -60, 60, 60, 0.03, _stones(2.6))
    B = Batch("rm_arch")
    a, b, c, dark = mat("rm_a", STONE, 0.85), mat("rm_b", STONE2, 0.85), mat("rm_c", STONE3, 0.85), mat("rm_d", "#9a7d52", 0.9)
    y, d = -24.0, 7.0
    for x, w in ((-16.5, 5.0), (-7.0, 4.0), (7.0, 4.0), (16.5, 5.0)):
        B.box((x, y, 10), (w, d, 20), a)
        B.box((x, y, 1.2), (w + 1.0, d + 1.4, 2.4), b)
    for x in (-11.5, 11.5):                                                           # the two small openings
        B.box((x, y, 15.6), (5.2, d, 9.0), a)
        _arch(B, x, y, 5.0, 11.4, d - 0.4, b, 8)
        for q in (-1.25, 1.25):
            B.box((x + q, y + d / 2 + 0.05, 15.2), (2.1, 0.3, 2.1), c, 0)
    _arch(B, 0, y, 10, 18.0, d - 0.4, b, 16)
    B.box((0, y, 19.1), (10.2, d, 2.3), a)
    B.box((0, y, 20.9), (40.5, d + 2.2, 1.6), b)
    B.box((0, y, 24.9), (37, d, 6.6), a)
    B.box((0, y, 28.8), (40, d + 2.0, 1.4), b)
    B.box((0, y + d / 2 + 0.1, 25.0), (17, 0.3, 4.6), c)
    for i in range(4):
        B.box((0, y + d / 2 + 0.3, 26.5 - 1.0 * i), (14.0 - (i % 2) * 2, 0.12, 0.42), dark)
    for x in (-18.0, -9.0, 9.0, 18.0):                                                # columns in front, statues on top
        for j in range(8):
            B.box((x, y + d / 2 + 1.1, 3.4 + 2 * j), (1.5, 1.5, 1.95), a)
        B.box((x, y + d / 2 + 1.1, 1.2), (2.4, 2.4, 2.4), b)
        B.box((x, y + d / 2 + 1.1, 19.4), (2.3, 2.3, 0.9), c)
        B.box((x, y + d / 2 + 0.9, 23.6), (1.5, 1.3, 3.8), c)
        B.box((x, y + d / 2 + 0.9, 26.1), (1.0, 1.0, 1.2), c)
    B.build()
    F = Batch("rm_fans")
    for sx in (-1, 1):
        for r in range(4):
            for i in range(9):
                FK._fan(F, sx * (9.5 + 2.4 * r) + rng.uniform(-0.2, 0.2), -17 + 2.7 * i + rng.uniform(-0.3, 0.3), 0.9 * r, rng, scarf=0.0)
            if r:
                F.box((sx * (9.5 + 2.4 * r), -6, 0.45 * r), (2.3, 26, 0.9 * r), mat("rm_step", "#8d8069", 0.9))
    F.build(shadows=False)
    T = Batch("rm_more")
    for (x, yy, h, r) in ((-30, -44, 20, 8), (-44, -70, 24, 9), (27, -46, 18, 7), (-24, -88, 22, 9)):
        _pine(T, x, yy, h, r)
    if night:
        for i in range(8):
            for sx in (-1, 1):
                _torch_man(T, sx * 5.8 if i > 2 else sx * 7.2, -33 - 8 * i if i > 2 else -19 + 6.5 * i, -sx, rng)
        for (x, yy, z) in ((-7, -6, 8), (7, -6, 8), (-10, -17, 12), (10, -17, 12), (0, -34, 9), (0, -60, 9)):
            S.point((x, yy, z), "#ff9a3c", 1100.0, 0.9)
    T.build()
    _hills()


def _colosseum(B, x, y, r=30):
    """An old round arena far away, one side higher than the other."""
    a, dk = mat("rm_cs", "#e6c896", 0.9), mat("rm_cs2", "#8a6a45", 0.9)
    for i in range(22):
        q = 2 * math.pi * i / 22
        px, py = x + r * math.cos(q), y + 0.7 * r * math.sin(q)
        yaw = math.degrees(math.atan2(0.7 * math.sin(q), math.cos(q))) + 90
        fl = 4 if 3 < i < 15 else 3
        for f in range(fl):
            B.box((px, py, 3.6 + 7.2 * f), (9.0, 3.0, 7.0), a, yaw)
            B.box((px + 0.2 * math.cos(q), py + 0.2 * math.sin(q), 3.2 + 7.2 * f), (3.8, 3.2, 4.8), dk, yaw)


def street(rng, lk):
    """A street in Rome with a shoe shop: the shop front at y -9, x -7..7."""
    S.plane("rm_far", -900, -900, 900, 900, 0.0, _stones(1.6))
    B = Batch("rm_houses")
    cols = ("#f2a65a", "#e98a5b", "#f7c873", "#e6b08a", "#f4d6a0")
    sh, glass, white = (mat("rm_sh1", "#2f7d5b", 0.7), mat("rm_sh2", "#3b6ea8", 0.7)), mat("rm_gl", "#8fd0f0", 0.2), mat("rm_wh", "#fff6e6", 0.7)
    roof = mat("rm_roof", "#c8553a", 0.9)
    for i, (x, w, h) in enumerate(((-33, 16, 23), (-16.5, 16, 19), (0, 16.5, 25), (16.5, 16, 20), (33, 16, 24))):
        m = mat("rm_h%d" % i, cols[i], 0.85)
        B.box((x, -14, h / 2), (w, 9, h), m)
        B.box((x, -14, h + 0.5), (w + 1.4, 10.6, 1.0), roof)
        B.box((x, -14, h + 1.6), (w - 2, 7, 1.4), roof)
        for f in range(1, int(h / 6.5)):
            for q in (-4.6, 0, 4.6):
                z = 5.6 + 6.0 * f
                if z + 2.6 > h:
                    continue
                B.box((x + q, -9.4, z), (2.0, 0.3, 3.4), glass)
                B.box((x + q, -9.3, z - 2.0), (2.8, 0.7, 0.4), white)
                for s_ in (-1, 1):
                    B.box((x + q + s_ * 1.5, -9.3, z), (0.9, 0.3, 3.6), sh[i % 2])
        if x:
            B.box((x, -9.35, 3.2), (3.4, 0.4, 6.4), mat("rm_door", "#7c4a24", 0.7))
            for q in (-4.8, 4.8):
                B.box((x + q, -9.4, 4.2), (3.0, 0.3, 3.8), glass)
    B.box((0, -9.3, 4.0), (14.6, 0.6, 8.0), mat("rm_shop", "#1f6f5c", 0.6))           # the shoe shop
    B.box((-3.1, -9.05, 4.1), (7.2, 0.4, 5.2), mat("rm_win", "#fff0c8", 0.4, 0.25))
    B.box((4.4, -9.0, 3.1), (3.4, 0.4, 6.2), mat("rm_door2", "#8a4b22", 0.6))
    B.box((4.4, -8.8, 4.4), (2.4, 0.2, 2.6), glass)
    for i in range(10):
        B.box((-6.6 + 1.47 * i, -7.5, 7.7), (1.47, 3.6, 0.3), mat("rm_aw%d" % (i % 2), (RED, WHITE)[i % 2], 0.8))
        B.box((-6.6 + 1.47 * i, -5.75, 7.3), (1.47, 0.2, 0.9), mat("rm_aw%d" % (i % 2), (RED, WHITE)[i % 2], 0.8))
    for r in range(2):
        z = 2.3 + 2.5 * r
        B.box((-3.1, -8.6, z), (6.8, 1.2, 0.2), mat("rm_shelf", WOOD, 0.8))
        for i in range(4):
            c = mat("rm_shoe%d" % ((i + 2 * r) % 5), ("#ff2d3d", "#1d6bff", "#141021", "#8a4b22", "#12a150")[(i + 2 * r) % 5], 0.6)
            for s_ in (-0.3, 0.3):
                X = -5.6 + 1.65 * i + s_
                B.box((X, -8.3, z + 0.2), (0.46, 1.1, 0.2), white)
                B.box((X, -8.3, z + 0.45), (0.44, 1.05, 0.34), c)
                B.box((X, -8.6, z + 0.78), (0.42, 0.5, 0.4), c)
    B.box((0, -8.8, 10.0), (10.4, 0.6, 3.0), mat('rm_board', GOLD, 0.4))
    B.box((0, -8.6, 10.0), (9.8, 0.4, 2.5), mat('rm_board2', NAVY, 0.5))
    for (x, y) in ((-11, -7), (10.5, -7)):                                            # flower pots
        B.box((x, y, 0.9), (1.8, 1.8, 1.8), mat("rm_pot", "#c8553a", 0.9))
        for i in range(7):
            B.box((x + rng.uniform(-0.7, 0.7), y + rng.uniform(-0.7, 0.7), 2.2 + rng.uniform(0, 0.8)), (0.7, 0.7, 0.7), mat("rm_flo%d" % (i % 3), ("#ff5d8f", "#2f9e44", "#ffd21f")[i % 3], 0.9), 30 * i)
    B.build()
    t = K.text("SHOES", (0, -8.35, 10.0), 2.3, WHITE, emit=0.9)
    t.name = "rm_shoes_sign"


def palace(rng, lk):
    """The emperor's palace in Ethiopia: steps, white columns, flags in green, yellow and red."""
    S.plane("ep_grass", -900, -900, 900, 900, 0.0, G._turf("rough", "#6fb544", 0.62))
    S.plane("ep_yard", -26, -60, 26, 30, 0.02, W.tiles("ep_t", "#f3dfba", "#ead2a6", "#cdb184", 3.0))
    S.plane("ep_carpet", -3.4, -18, 3.4, 30, 0.04, mat("ep_red", "#c3203a", 0.95))
    B = Batch("ep")
    w, tr, rf, gl, gd = mat("ep_w", "#fff6e0", 0.8), mat("ep_tr", "#e9c98d", 0.7), mat("ep_rf", "#2f8f6a", 0.7), mat("ep_gl", "#7cc7ee", 0.2), mat("ep_gd", GOLD, 0.3)
    for i in range(5):
        B.box((0, -19.5 - 1.3 * i, 0.35 + 0.35 * i), (26 - 1.2 * i, 2.6, 0.7 + 0.7 * i), (tr, w)[i % 2])
    B.box((0, -36, 11), (52, 16, 22), w)
    B.box((0, -36, 22.6), (55, 19, 1.6), tr)
    B.box((0, -36, 24.6), (46, 13, 2.8), rf)
    B.box((0, -36, 27.0), (30, 9, 2.4), rf)
    B.box((0, -36, 29.6), (7, 7, 4.0), w)
    for i in range(4):
        B.box((0, -36, 32.0 + 1.2 * i), (8 - 2 * i, 8 - 2 * i, 1.3), gd)
    for x in (-10.5, -6.3, 6.3, 10.5):
        for j in range(7):
            B.box((x, -26.4, 4.8 + 2.1 * j), (1.6, 1.6, 2.12), w)
        B.box((x, -26.4, 18.9), (2.4, 2.4, 0.8), tr)
    B.box((0, -26.6, 20.2), (25, 3.4, 2.0), tr)
    B.box((0, -27.8, 8.4), (6.0, 0.5, 11.0), mat("ep_door", "#7c4a24", 0.6))
    for s_ in (-1, 1):
        B.box((s_ * 0.5, -27.5, 8.4), (0.25, 0.2, 2.4), gd)
        for i in range(3):
            for z in (7.5, 15.5):
                B.box((s_ * (14.6 + 4.6 * i), -27.9, z), (2.6, 0.4, 4.6), gl)
                B.box((s_ * (14.6 + 4.6 * i), -27.8, z + 2.7), (3.2, 0.6, 0.6), tr)
        for i, (x, y) in enumerate(((7.0, -12), (14.5, -16))):                        # flags
            x *= s_
            B.box((x, y, 8), (0.3, 0.3, 16), mat("ep_pole", "#e5e7eb", 0.4))
            B.box((x, y, 16.2), (0.7, 0.7, 0.7), gd, 45)
            for j, c in enumerate((GREEN, "#ffd21f", RED)):
                for q in range(4):
                    B.box((x - 0.9 - 1.3 * q, y + 0.18 * math.sin(1.6 * q + i), 14.8 - 1.2 * j), (1.34, 0.14, 1.22), mat("ep_f%d" % j, c, 0.8))
    for (x, y) in ((-32, -24), (31, -22), (-40, -44), (41, -48), (-25, -62), (24, -66)):
        h = 9 + 5 * ((x * y) % 3) / 2
        B.box((x, y, h / 2), (1.2, 1.2, h), mat("ep_trunk", "#a9865c", 0.9))
        for j in range(5):
            B.box((x + rng.uniform(-2, 2), y + rng.uniform(-2, 2), h + rng.uniform(-1, 4)), (5.5, 5.5, 4.0), mat("ep_leaf%d" % (j % 2), ("#4f9a3e", "#3f8638")[j % 2], 0.95), rng.uniform(0, 80))
    B.build()
    _hills(("#7fa35a", "#6b9350", "#93ad62"))


def track(rng, lk):
    """A big stadium: a red running track along y (x -9..9), grass on both sides, full stands."""
    S.plane("tk_grass", -900, -900, 900, 900, 0.0, G._turf("fairway", "#4fb53a", 0.62))
    S.plane("tk_track", -9, -900, 9, 200, 0.03, S._noise_mat("tk_tr", "#c9553a", "#bd4b32", scale=30.0, rough=0.95, bump=0.05))
    B = Batch("tk")
    for i in range(7):
        B.box((-9 + 3 * i, -60, 0.05), (0.2, 300, 0.03), mat("tk_line", WHITE, 0.7))
    for sx in (-1, 1):
        for r in range(7):
            x, z = 36 + 2.2 * r, 1.4 + 1.35 * r
            B.box((sx * x, -40, z / 2), (2.2, 130, z), mat("tk_st%d" % (r % 2), ("#aab4c8", "#98a3ba")[r % 2], 0.9))
        B.box((sx * 34.6, -40, 1.3), (0.5, 130, 2.6), mat("tk_wall", "#e8ecf6", 0.6))
    B.build()
    F = Batch("tk_fans")
    for sx in (-1, 1):
        for r in range(7):
            for i in range(42):
                if rng.random() < 0.9:
                    FK._fan(F, sx * (36 + 2.2 * r) + rng.uniform(-0.2, 0.2), -104 + 2.95 * i, 1.3 + 1.35 * r, rng, face=i > 14)
    F.build(shadows=False)
    FK._stand(rng, rows=10, half=40, y0=-106.0, crowd=True, clock=False)


# ------------------------------------------------------------------ things

def rome_torch(k):
    """A burning torch, 3.6 high; held: the stick is in the fist."""
    k.cyl(0.13, 2.2, (0, 0, 1.1), "#6b4524", sides=12, r2=0.19)
    k.cyl(0.34, 0.5, (0, 0, 2.2), "#3b3f4a", sides=16, r2=0.42)
    k.sphere(0.52, (0, 0, 2.85), "#ff7a1a", scale=(1, 1, 1.25), emit=3.0)
    k.sphere(0.38, (0.05, 0.02, 3.2), "#ffb52e", scale=(1, 1, 1.4), emit=4.0)
    k.sphere(0.2, (-0.03, 0.04, 3.6), "#ffe680", scale=(1, 1, 1.6), emit=5.0)


def rome_bench(k):
    """A wooden bench, 5 wide, the seat is 1.55 high."""
    k.box((5.2, 1.7, 0.35), (0, 0, 1.4), WOOD, bevel=0.1)
    for sx in (-1, 1):
        k.box((0.5, 1.4, 1.25), (sx * 2.0, 0, 0.62), "#6b3f1f", bevel=0.08)


def sore_spots(k):
    """Blisters for one bare sole: red bumps facing +y, about 0.9 wide."""
    for (x, z, r) in ((0.0, 0.22, 0.2), (-0.24, -0.18, 0.15), (0.24, -0.1, 0.13)):
        k.sphere(r, (x, 0, z), "#ff3b3b", scale=(1, 0.6, 1), rough=0.2, emit=0.5)
        k.sphere(r * 0.35, (x + r * 0.3, r * 0.5, z + r * 0.3), WHITE, emit=0.8)


def hospital_bed(k):
    """A bed with the feet toward us: 6 wide, 9 long, pillow at the back. Somebody sits up in it at y -1.4."""
    for sx in (-1, 1):
        k.box((0.35, 8.8, 0.5), (sx * 2.9, 0, 1.2), "#dfe7f2", bevel=0.1)
        for y in (-4.1, 4.1):
            k.cyl(0.2, 1.1, (sx * 2.8, y, 0.55), "#9fb0c6", sides=14)
    k.box((6.0, 0.35, 5.2), (0, -4.4, 3.4), "#dfe7f2", bevel=0.2)
    k.box((6.0, 0.35, 0.9), (0, 4.4, 1.3), "#9fb0c6", bevel=0.2)
    k.box((5.5, 8.4, 1.0), (0, 0, 1.75), WHITE, bevel=0.25)
    k.box((4.0, 1.3, 2.6), (0, -3.5, 3.4), "#ffffff", rot=(-14, 0, 0), bevel=0.5)
    k.box((5.8, 5.7, 1.0), (0, 1.5, 2.3), "#5aa9e6", bevel=0.35)
    k.box((5.84, 1.0, 0.96), (0, -0.9, 2.34), WHITE, bevel=0.3)


def _board(k, w, h, z):
    for sx in (-1, 1):
        k.box((0.6, 0.6, z), (sx * (w / 2 - 1.1), -0.3, z / 2), WOOD, bevel=0.08)
    k.box((w + 0.8, 0.7, h + 0.8), (0, -0.2, z), GOLD, bevel=0.3, rough=0.25)
    k.box((w, 0.7, h), (0, 0.0, z), NAVY, bevel=0.15)


def record_board(k):
    """2:15:16, the fastest marathon ever run (then)."""
    _board(k, 12.6, 6.6, 9.2)
    _write(k, "MARATHON", (0, 0.42, 11.1), 1.3, "#bfe3ff", 0.8)
    _write(k, "2:15:16", (0, 0.42, 8.9), 3.0, "#ffe27a", 1.0)
    _write(k, "WORLD RECORD", (0, 0.42, 6.9), 1.1, WHITE, 0.9)


def abebe_board(k):
    _board(k, 12.6, 7.4, 9.4)
    _write(k, "ABEBE", (0, 0.42, 11.6), 2.1, "#ffe27a", 0.9)
    _write(k, "BIKILA", (0, 0.42, 9.4), 2.1, "#ffe27a", 0.9)
    _write(k, "ROME 1960", (0, 0.42, 7.0), 1.5, WHITE, 0.9)


def tokyo_sign(k):
    """Origin = the middle, faces +y, 45 wide."""
    k.box((45, 0.5, 8.2), (0, -0.7, 0), GOLD, bevel=0.3)
    k.box((44, 0.7, 7.2), (0, -0.4, 0), NAVY, bevel=0.3)
    _write(k, "TOKYO 1964", (0, 0.05, 0), 5.2, WHITE, 0.9)


PROPS = {f.__name__: f for f in (rome_torch, rome_bench, sore_spots, hospital_bed, record_board, abebe_board, tokyo_sign)}
