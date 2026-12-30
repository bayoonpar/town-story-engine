"""Golf kit: the course ("golf_green", "golf_tee", "golf_club" sets in render/setlib), golf props, birds, the Bogeyman.

Sets (actors around the origin, camera on +y):
  golf_green   the putting green: cup at (4, -1) with its flag, a big sand bunker behind (centre (-7, -15)), a pond.
  golf_tee     the tee box: tee markers, HOLE 3 sign, fairway stripes running to screen-right (-x), a big tree at (-20, -7).
  golf_club    the plaza in front of the clubhouse.
  golf_19      hole nineteen (abandoned minigolf): tee at the origin, windmill at (-9, -15), cup at (-5.5, 1.5) (add the prop golf_flag in cup shots only: it blocks the windmill), old sign at (8, -8).
  chip_roof    the top of Chip's roof, chimney at (8, -5).
  golf_sky     above the clouds; people stand on the prop chick_wing.
Creature styles (plan "turkeys"): "duck[:#cap][:teal][:triple]", "chick[:open][:shell][:mad][:full][:nowing]" (giant at scale 4-6), "condor[:open][:cry][:nice][:hug][:kid]", "triplebogey[:pose][:mad][:first|:second|:third (talks)][:cry][:sit][:nobag]", "bird:<body colour>:<cap colour>[:stache]", "eagle", "bogeyman[:reach][:mad]".
"""
import math

import bpy

import sets as S
import sets_school as K
from sets import Batch, mat, emit_mat

CUP = (4.0, -1.0)
BUNKER = (-7.0, -15.0)


# ------------------------------------------------------------------ course

def _turf(name, tint, mix=0.72):
    """Bright mown grass: the tint colour with a hint of the grass photo in it."""
    m = S.tex_mat(name, "grass", tile=9.0, tint=tint, tint_mix=mix, rough=0.95, normal=0.45)
    for nd in m.node_tree.nodes:
        if nd.type == "MIX":
            nd.blend_type = "MIX"
    return m


def _blob(name, cx, cy, rx, ry, z, material, n=44, wob=0.10, seed=0.0, rim=0.0, rim_mat=None):
    """Flat organic shape; rim > 0 adds a raised lip around it."""
    pts = []
    for k in range(n):
        a = 2 * math.pi * k / n
        w = 1 + wob * (math.sin(2 * a + seed) + 0.6 * math.sin(3 * a + 1.7 * seed + 1))
        pts.append((cx + rx * w * math.cos(a), cy + ry * w * math.sin(a), z))
    me = bpy.data.meshes.new(name)
    me.from_pydata(pts, [], [tuple(range(n))])
    me.materials.append(material)
    S._link(bpy.data.objects.new(name, me))
    if rim:
        v, f = [], []
        for (x, y, _z) in pts:
            dx, dy = x - cx, y - cy
            q = math.hypot(dx, dy) or 1
            for (o, h) in ((-0.1, 0.0), (0.35, rim), (0.9, rim * 0.8), (1.6, 0.0)):
                v.append((x + dx / q * o, y + dy / q * o, h))
        for k in range(n):
            for j in range(3):
                a, b = k * 4 + j, ((k + 1) % n) * 4 + j
                f.append((a, a + 1, b + 1, b))
        m2 = bpy.data.meshes.new(name + "_rim")
        m2.from_pydata(v, [], f)
        for p in m2.polygons:
            p.use_smooth = True
        m2.materials.append(rim_mat or material)
        S._link(bpy.data.objects.new(name + "_rim", m2))


def _trees(rng, keep, n=60, r0=26, r1=95):
    T = Batch("golf_trees")
    leaves = [mat("tree_leaf", "#3fa548", 0.8), mat("tree_leaf2", "#5cc24a", 0.8), mat("tree_leaf3", "#2f8f4a", 0.8)]
    pine, trunk = mat("pine", "#2f6b48", 0.85), mat("tree_trunk", "#7a4a2c", 0.9)
    for _ in range(n):
        a, r = rng.uniform(0, 2 * math.pi), rng.uniform(r0, r1)
        x, y = math.cos(a) * r, math.sin(a) * r
        if (y > 0 and abs(x) < 16 + 0.5 * y) or keep(x, y):
            continue
        if rng.random() < 0.7:
            K._round_tree(T, x, y, rng.uniform(1.1, 1.9), rng.choice(leaves), trunk, rng)
        else:
            S.lowpoly_pine(T, x, y, rng.uniform(1.4, 2.2), pine, trunk, rot=rng.uniform(0, 1))
    for _ in range(90):
        a, r = rng.uniform(0, 2 * math.pi), rng.uniform(100, 260)
        K._round_tree(T, math.cos(a) * r, math.sin(a) * r, rng.uniform(2.0, 3.4), rng.choice(leaves), trunk, rng)
    T.build()


def clubhouse(x, y, s=1.0, sign=True):
    B = Batch("clubhouse")
    wall, trim, roof = mat("ch_wall", "#fdf6e8", 0.7), mat("ch_trim", "#ffffff", 0.5), mat("ch_roof", "#1f7a4c", 0.7)
    glass, wood, stone = mat("ch_glass", "#8fd3f5", 0.12), mat("ch_wood", "#8a5a34", 0.6), mat("ch_stone", "#c9bfae", 0.9)
    b = lambda c, sz, m: B.box((x + c[0] * s, y + c[1] * s, c[2] * s), tuple(v * s for v in sz), m)
    b((0, -9, 6), (46, 18, 12), wall)
    b((0, -9, 0.6), (47, 19, 1.2), stone)
    for i in range(7):                                                 # stepped roof
        b((0, -9, 12.4 + i * 0.9), (50 - i * 5.5, 21 - i * 2.4, 0.95), roof)
    b((0, 1.5, 11.2), (22, 5, 0.9), roof)                              # porch
    b((0, 1.5, 0.25), (22, 5, 0.5), stone)
    for px in (-10, -5, 5, 10):
        b((px, 3.4, 5.7), (0.9, 0.9, 11), trim)
    b((0, 0.1, 4.2), (6.4, 0.3, 8.4), trim)
    b((-1.45, 0.25, 4.0), (2.7, 0.2, 7.6), wood)
    b((1.45, 0.25, 4.0), (2.7, 0.2, 7.6), wood)
    for wx in (-19, -14, 14, 19):
        b((wx, 0.1, 6), (3.8, 0.3, 5), trim)
        b((wx, 0.25, 6), (3.1, 0.15, 4.3), glass)
        b((wx, 0.35, 6), (0.2, 0.15, 4.3), trim)
    if sign:
        b((0, 4.1, 13.2), (22, 0.5, 3.2), roof)
        K.text("PAR TOWN GOLF CLUB", (x, y + 4.42 * s, 13.2 * s), 1.65 * s, "#ffe14d")
    B.build()


def _pond(cx, cy, r):
    _blob("pond", cx, cy, r * 1.3, r, 0.05, mat("pond", "#2fa4ec", 0.06), wob=0.12, seed=2.0, rim=0.35,
          rim_mat=mat("pond_rim", "#d9cfb6", 0.9))
    B = Batch("lily")
    for (dx, dy) in ((-0.5, 0.2), (0.3, -0.3), (0.55, 0.35)):
        B.cone((cx + dx * r, cy + dy * r, 0.06), 0.9, 0.9, 0.06, mat("lilypad", "#3fae4a", 0.6), 10)
    B.build()


def _bunker(cx, cy, rx, ry, seed=0.0):
    _blob("bunker", cx, cy, rx, ry, 0.045, S._noise_mat("sand", "#f0d9a0", "#e6c985", scale=26.0, rough=0.95, bump=0.25),
          wob=0.13, seed=seed, rim=0.55, rim_mat=_turf("bunker_lip", "#62c033"))


def _flowers(rng, spots):
    cols = [mat("bed%d" % i, c, 0.8) for i, c in enumerate(("#ff5d8f", "#ffd23f", "#b388ff", "#ff8c42", "#ffffff"))]
    B = Batch("flowers")
    for (x, y, w) in spots:
        B.box((x, y, 0.2), (w, 2.0, 0.4), mat("soil", "#6a3e2a", 0.95))
        for _ in range(int(w * 3)):
            B.cone((x + rng.uniform(-w / 2 + 0.3, w / 2 - 0.3), y + rng.uniform(-0.75, 0.75), 0.35), 0.38, 0.0, 0.6, rng.choice(cols), 6)
    B.build()


MILL = (-9.0, -15.0)                                      # hole nineteen: the windmill; its hub at (-9, -10.4, 11.5)
CUP19 = (-5.5, 1.5)


def _windmill(x, y):
    """A grumpy minigolf windmill: tapered tower, an arch at the bottom, a face, a red cap. The sails are the prop windmill_sails."""
    B = Batch("windmill")
    w, red, dark = mat("wm_wall", "#fff4dc", 0.8), mat("wm_red", "#e5383b", 0.6), mat("wm_dark", "#2b1a12", 0.95)
    for i in range(6):
        B.cone((x, y, i * 2.1), 4.3 - i * 0.3, 4.0 - i * 0.3, 2.12, w if i % 2 else mat("wm_wall2", "#f6dfb2", 0.8), 10)
    B.cone((x, y, 12.6), 3.4, 0.35, 3.6, red, 10)
    B.cone((x, y, 0), 4.7, 4.6, 0.5, mat("wm_stone", "#9aa3ad", 0.9), 10)
    B.box((x, y + 3.9, 1.35), (2.5, 0.9, 2.7), dark)
    for sx in (-1, 1):
        B.box((x + sx * 1.5, y + 4.05, 1.5), (0.55, 0.9, 3.0), red)
    B.box((x, y + 4.05, 3.15), (3.55, 0.9, 0.6), red)
    ey, pu = mat("wm_eye", "#ffffff", 0.3), mat("wm_pupil", "#111111", 0.3)
    for sx in (-1, 1):
        B.box((x + sx * 1.15, y + 3.55, 6.6), (1.35, 0.5, 1.5), ey)
        B.box((x + sx * 0.95, y + 3.75, 6.3), (0.55, 0.5, 0.7), pu)
    B.build()
    for sx in (-1, 1):
        k = __import__("proplib").Kit("wm_brow")
        k.box((1.9, 0.5, 0.5), (x + sx * 1.2, y + 3.85, 7.7), "#7a1f1f", rot=(0, sx * 20, 0), bevel=0.08)


def nineteen(rng):
    """Hole nineteen: an abandoned minigolf hole. Tee at the origin, the windmill at MILL, the cup at CUP19, the old sign at (8, -8)."""
    S.plane("rough", -900, -900, 900, 900, 0.0, _turf("rough19", "#4a9a35", 0.62))
    _blob("carpet_edge", -4, -5, 13.6, 10.6, 0.03, mat("rail19", "#c96f3a", 0.8), wob=0.02)
    _blob("carpet", -4, -5, 12.9, 9.9, 0.05, _turf("carpet19", "#5fd35a", 0.85), wob=0.02)
    _windmill(*MILL)
    B = Batch("sign19")
    post, wood, dk = mat("sg_post", "#8a5a34", 0.7), mat("sg19", "#a87845", 0.85), mat("sg19d", "#6b4423", 0.9)
    for x in (5.6, 10.4):
        B.box((x, -8.0, 2.2), (0.45, 0.45, 4.4), post)
    for i in range(4):
        B.box((8.0 + 0.12 * ((i * 3) % 4 - 1), -7.95, 3.1 + i * 1.0), (6.7 - 0.25 * (i % 2), 0.4, 0.92), wood if i % 2 else dk)
    for (x, y, h) in ((3.6, -6.8, 0.9), (12.0, -6.6, 1.1), (7.4, -6.4, 0.6), (-15.5, -8, 1.0), (2.4, -13, 1.2)):              # weeds
        for j in range(5):
            B.cone((x + 0.22 * (j - 2), y + 0.1 * (j % 2), 0), 0.13, 0.0, h * (0.7 + 0.12 * ((j * 3) % 4)), mat("weed", "#7ea82c", 0.9), 5)
    B.build()
    K.text("HOLE 19", (8.0, -7.5, 5.35), 1.3, "#ffffff")
    K.text("PAR 1", (8.0, -7.5, 3.75), 1.5, "#ffe14d")
    D = Batch("deadtrees")
    bark = mat("deadbark", "#5b4636", 0.95)
    for (x, y, s) in ((15, -17, 1.2), (-22, -13, 1.35), (4, -24, 1.5), (24, -26, 1.6), (-27, -30, 1.7)):
        D.cone((x, y, 0), 0.75 * s, 0.35 * s, 7 * s, bark, 7)
        for (dx, dz, w, h) in ((1.1, 4.6, 2.4, 0.4), (-1.2, 5.6, 2.6, 0.4), (2.2, 5.5, 0.4, 1.9), (-2.4, 6.6, 0.4, 2.2), (0.6, 7.4, 0.4, 1.8)):
            D.box((x + dx * s, y, dz * s), (w * s, 0.42 * s, h * s), bark)
    D.build()
    keep = lambda x, y: (abs(x) < 26 and -34 < y < 14) or abs(y) < 14
    _trees(rng, keep)


def roof(rng):
    """The top of Chip's roof: the flat ridge is the floor (z = 0), the town lies 14 studs below."""
    S.plane("town", -900, -900, 900, 900, -14.0, _turf("rough", "#4fae2c", 0.62))
    R = Batch("roof")
    tiles = [mat("rf%d" % i, c, 0.85) for i, c in enumerate(("#c4503f", "#b5453a", "#d05c46"))]
    for i in range(-9, 9):                                                    # tiles on the walkway on top
        for j in range(5):
            R.box((i * 2.0 + 1 + (j % 2), -6.0 + j * 2.0, -0.12), (1.94, 1.94, 0.24), tiles[(i * 5 + j * 3) % 3])
    for i in range(1, 8):                                                     # stepped slopes, front and back
        for (y, sg) in ((3.0, 1), (-7.0, -1)):
            R.box((0, y + sg * i * 1.3, -0.35 - i * 0.95), (38 + i * 0.4, 1.5, 1.0), tiles[i % 3])
    R.box((0, -2, -9), (35, 16, 8), mat("ch_wall", "#fdf6e8", 0.7))
    brick, cap = mat("rf_brick", "#8d5b4c", 0.9), mat("rf_cap", "#e8e2d8", 0.7)
    R.box((8.2, -5.0, 2.2), (2.6, 2.4, 5.0), brick)
    R.box((8.2, -5.0, 4.8), (3.1, 2.9, 0.5), cap)
    R.build()
    M = Batch("townhouses")
    cols = ("#ffd9a8", "#bfe3ff", "#ffc9d6", "#d8f3c4", "#fff0b8")
    rf = ("#3b6fb6", "#c4503f", "#5a8f3a", "#7a5aa0")
    for n, (x, y) in enumerate(((-24, -40), (0, -46), (25, -41), (-46, -60), (47, -62), (-13, -76), (14, -80), (-70, -90), (70, -95), (-36, -108), (38, -112), (0, -120))):
        M.box((x, y, -10.5), (14, 11, 8), mat("th%d" % (n % 5), cols[n % 5], 0.8))
        for i in range(5):
            M.box((x, y, -6.2 + i * 0.95), (15.4 - i * 3.0, 12.6 - i * 2.4, 1.0), mat("thr%d" % (n % 4), rf[n % 4], 0.8))
    M.build()
    T = Batch("rooftrees")
    for (x, y) in ((-12, -30), (12, -32), (-34, -34), (36, -36), (-24, -62), (26, -66), (2, -64), (-55, -44), (56, -48)):
        zt = -14.0
        T.cone((x, y, zt), 0.9, 0.7, 5, mat("tree_trunk", "#7a4a2c", 0.9), 7)
        for i in range(3):
            T.cone((x, y, zt + 3.6 + i * 2.6), 4.4 - i * 1.1, 1.6 - i * 0.6, 3.2, mat("tree_leaf", "#3fa548", 0.8), 8)
    T.build()


def course(rng, lk, variant):
    if variant == "nineteen":
        return nineteen(rng)
    if variant == "roof":
        return roof(rng)
    if variant == "sky":
        return sky(rng)
    if variant == "lot":
        return lot(rng)
    if variant == "peak":
        return peak(rng)
    S.plane("rough", -900, -900, 900, 900, 0.0, _turf("rough", "#4fae2c", 0.62))
    lib = __import__("proplib")

    def put(name, x, y, yaw=0, sc=1.0, occ=True):
        r = lib.build(name)
        r.location, r.rotation_euler, r.scale = (x, y, 0), (0, 0, math.radians(yaw)), (sc,) * 3
        if occ:
            S.occluder([r] + list(r.children_recursive))
    if variant == "green":
        for i in range(-9, 10):                                        # mown fairway stripes far behind
            S.plane("stripe", i * 12 - 6, -75, i * 12 + 6, -22, 0.012, _turf("fw%d" % (i % 2), "#74cf38" if i % 2 else "#5fbd2e"))
        _blob("collar", 0, 0, 24, 11.5, 0.02, _turf("collar", "#6cc936"), wob=0.05, seed=1.0)
        _blob("green", 0, 0, 21, 9.6, 0.035, _turf("green", "#93e64a", 0.84), wob=0.05, seed=1.0)
        _bunker(BUNKER[0], BUNKER[1], 9.5, 4.6, 0.6)
        _pond(19, -20, 7)
        clubhouse(6, -66, 1.0)
        put("golf_cart", 17.5, -9.5, 35)
        _flowers(rng, [(-22, -9, 5)])
        keep = lambda x, y: (abs(x - 6) < 34 and y < -48) or math.hypot(x - 19, y + 20) < 15 or (abs(x) < 24 and y > -28)
        _trees(rng, keep)
    elif variant in ("tee", "tee4", "tee18"):
        for i in range(16 if variant == "tee18" else 0):                # hole 18 runs straight away from the camera
            S.plane("stripe", -19, -20 - i * 9, 11, -11 - i * 9, 0.012, _turf("fw%d" % (i % 2), "#74cf38" if i % 2 else "#5fbd2e"))
        for i in range(-3, 14 if variant != "tee18" else -3):                                        # stripes run away to screen-right (-x)
            S.plane("stripe", -i * 9 - 9, -13, -i * 9, 7, 0.012, _turf("fw%d" % (i % 2), "#74cf38" if i % 2 else "#5fbd2e"))
        _blob("teebox", 0, 0, 9, 5.2, 0.03, _turf("green", "#93e64a", 0.84), wob=0.03)
        B = Batch("tee_markers")
        for y in (-3.4, 3.4):
            B.cone((-3.6, y * 1.3, 0), 0.36, 0.28, 0.45, mat("teemark", "#ef4444", 0.4), 12)
        T = Batch("hero_tree")
        K._round_tree(T, *((-20.0, -7.0) if variant == "tee" else (22.0, -16.0) if variant == "tee18" else (-9.0, -15.0)), 1.9, mat("tree_leaf", "#3fa548", 0.8), mat("tree_trunk", "#7a4a2c", 0.9), rng)
        T.build()
        sg = mat("sg_green", "#145c39", 0.5)                            # the hole sign, behind the tee
        for x in (4.6, 9.4):
            B.box((x, -7.0, 2.0), (0.4, 0.4, 4.0), mat("sg_post", "#8a5a34", 0.7))
        B.box((7.0, -7.0, 4.3), (6.4, 0.45, 3.7), mat("sg_wood", "#8a5a34", 0.7))
        B.box((7.0, -6.85, 4.3), (5.8, 0.4, 3.1), sg)
        B.build()
        K.text({"tee": "HOLE 3", "tee4": "HOLE 4", "tee18": "HOLE 18"}[variant], (7.0, -6.55, 4.95), 1.35 if variant != "tee18" else 1.2, "#ffffff")
        K.text({"tee": "PAR 3", "tee4": "PAR 4", "tee18": "PAR 5"}[variant], (7.0, -6.55, 3.55), 1.35, "#ffe14d")
        if variant == "tee":
            _bunker(-7, -19, 8, 4, 2.0)
        elif variant == "tee4":                                         # hole 4: a water trap in the ball's way
            _pond(-22, -6, 6.5)
        if variant == "tee18":                                          # far, far away: the mountain with the giant nest on top
            R = Batch("far_mesa")
            rock = [mat("mesa%d" % i, c, 0.95) for i, c in enumerate(("#a8714a", "#94603c", "#b98058"))]
            for i in range(5):
                R.cone((-4, -190, i * 9.0), 30 - 3.2 * i, 27.6 - 3.2 * i, 9.0, rock[i % 3], 16)
            R.cone((-4, -190, 45), 15.5, 15.5, 1.2, mat("mesa_top", "#6cc936", 0.9), 16)
            R.build()
            n = lib.build("big_nest")
            n.location, n.scale = (-7, -186, 46), (3.4,) * 3
            f = lib.build("golf_flag")
            f.location, f.scale = (5, -182, 46), (2.0,) * 3
        else:
            _pond(20, -24, 7)
            clubhouse(-6, -80, 1.0)
        _flowers(rng, [(13.5, -7, 5)])
        keep = lambda x, y: (abs(x + 6) < 34 and y < -60) or math.hypot(x - 20, y + 24) < 15 or (x < 10 and -28 < y < 12) or abs(y) < 14 or (variant == "tee18" and abs(x + 4) < 24)
        _trees(rng, keep)
    else:
        path = S._noise_mat("club_path", "#e6d6b8", "#efe2c6", scale=30.0, rough=0.9, speck="#b9a888", bump=0.1)
        S.plane("plaza", -60, -7, 60, 6, 0.03, path)
        S.plane("walk", -5, -24, 5, -7, 0.03, path)
        clubhouse(0, -24, 1.0)
        _flowers(rng, [(-13, -9.5, 9), (13, -9.5, 9), (-26, -9.5, 7), (26, -9.5, 7)])
        put("golf_cart", 16.5, -4.5, 70)
        put("golf_cart", -20, -4.8, -60)
        for x in (-9.0, 9.0):
            K.place("lamp", (x, -7.6, 0.05), yaw=180, scale=0.9, occ=True)
        keep = lambda x, y: (abs(x) < 34 and -52 < y < 12) or abs(y) < 9
        _trees(rng, keep)
    if variant not in ("club", "tee18"):
        put("golf_flag", CUP[0] if variant == "green" else -62, CUP[1] if variant == "green" else -4, 0, 1.0 if variant == "green" else 1.6)


# ------------------------------------------------------------------ props (Kit builders, registered in proplib)

def golf_ball(k):
    k.sphere(0.36, (0, 0, 0), "#ffffff", rough=0.25, emit=0.12)      # origin = the centre, so it can roll
    for i in range(26):
        th, ph = math.acos(1 - 2 * (i + 0.5) / 26), math.pi * (1 + 5 ** 0.5) * i
        d = (math.sin(th) * math.cos(ph), math.sin(th) * math.sin(ph), math.cos(th))
        k.sphere(0.05, tuple(0.335 * c for c in d), "#d5dbe6", rough=0.5)


def golf_tee_peg(k):
    k.cyl(0.05, 0.3, (0, 0, 0.15), "#ef4444", r2=0.12, sides=12, bevel=0)


def golf_club(k):                                 # held: z=0 at the grip, the head at the far end
    k.cyl(0.09, 1.1, (0, 0, 0.35), "#1f2937", sides=10)
    k.cyl(0.055, 2.6, (0, 0, 1.9), "#dfe5ec", sides=10, rough=0.2)
    k.box((0.3, 0.72, 0.3), (0, -0.24, 3.2), "#ef4444", bevel=0.12, rough=0.25)
    k.box((0.05, 0.5, 0.2), (-0.15, -0.24, 3.2), "#f8fafc", bevel=0.02)


def golf_club_wrong(k):                           # held by the wrong end (the grip points at the ground)
    k.box((0.3, 0.72, 0.3), (0, -0.24, 0.0), "#ef4444", bevel=0.12, rough=0.25)
    k.cyl(0.055, 2.4, (0, 0, 1.25), "#dfe5ec", sides=10, rough=0.2)
    k.cyl(0.1, 1.1, (0, 0, 2.9), "#1f2937", sides=10)


def golf_putter(k):
    k.cyl(0.09, 1.1, (0, 0, 0.35), "#1f2937", sides=10)
    k.cyl(0.055, 2.6, (0, 0, 1.9), "#dfe5ec", sides=10, rough=0.2)
    k.box((0.2, 0.8, 0.22), (0, -0.2, 3.25), "#facc15", bevel=0.05, rough=0.25)


def golf_rake(k):
    k.cyl(0.09, 3.4, (0, 0, 1.5), "#c08a4d", sides=10)
    k.box((1.9, 0.22, 0.22), (0, 0, 3.2), "#8a5a34", bevel=0.05)
    for i in range(7):
        k.box((0.1, 0.12, 0.45), (-0.84 + i * 0.28, -0.05, 3.45), "#dfe5ec", bevel=0.02)


def golf_flag(k):
    k.cyl(0.62, 0.03, (0, 0, 0.05), "#ffffff", sides=32, bevel=0)
    k.cyl(0.55, 0.04, (0, 0, 0.055), "#0b0f0c", sides=32, bevel=0, rough=1.0)
    k.cyl(0.075, 9.0, (0, 0, 4.5), "#f8fafc", sides=10)
    k.box((2.5, 0.09, 1.5), (-1.3, 0, 8.1), "#ef4444", bevel=0.03)
    k.box((0.7, 0.1, 0.7), (-1.3, 0, 8.1), "#ffffff", rot=(0, 45, 0), bevel=0.02)


def golf_cart(k):
    white, dark = "#f8fafc", "#1f2937"
    k.box((3.4, 6.4, 0.5), (0, 0, 1.0), white, bevel=0.15)
    k.box((3.4, 1.7, 1.2), (0, 2.5, 1.7), "#22c55e", bevel=0.3)
    k.box((3.2, 1.5, 0.9), (0, -0.6, 1.6), "#d9b98a", bevel=0.15)
    k.box((3.2, 0.4, 1.7), (0, -1.45, 2.7), "#d9b98a", bevel=0.12)
    k.box((3.4, 1.3, 1.3), (0, -2.6, 1.7), white, bevel=0.2)
    for sx in (-1, 1):
        for y in (2.1, -2.0):
            k.cyl(0.75, 0.55, (sx * 1.6, y, 0.75), dark, rot=(0, 90, 0), sides=20, bevel=0.08)
            k.cyl(0.35, 0.6, (sx * 1.6, y, 0.75), "#e5e7eb", rot=(0, 90, 0), sides=14, bevel=0.02)
        for y in (1.7, -2.2):
            k.box((0.16, 0.16, 3.7), (sx * 1.5, y, 4.0), "#e5e7eb", bevel=0.03)
        k.cyl(0.22, 0.1, (sx * 1.1, 3.37, 1.9), "#fff7c2", rot=(90, 0, 0), emit=1.5, bevel=0)
        k.cyl(0.3, 2.0, (sx * 0.7, -2.7, 3.2), ("#ef4444", "#3b82f6")[sx > 0], rot=(12, 0, 0), sides=14)
        for j in range(3):
            k.cyl(0.05, 1.4, (sx * 0.7 + (j - 1) * 0.16, -2.9, 4.7), "#dfe5ec", rot=(12, 0, 0), sides=8, bevel=0)
            k.box((0.18, 0.4, 0.22), (sx * 0.7 + (j - 1) * 0.16, -2.95, 5.4), dark, bevel=0.05)
    k.box((3.8, 5.2, 0.25), (0, -0.2, 5.95), white, bevel=0.1)
    k.torus(0.5, 0.07, (0.7, 1.25, 2.9), dark, rot=(55, 0, 0))


def frog(k):
    g, l = "#4ade4a", "#b8f59a"
    k.sphere(0.8, (0, 0, 0.65), g, scale=(1.05, 1.1, 0.75))
    k.sphere(0.62, (0, 0.35, 0.55), l, scale=(1.0, 0.9, 0.7))
    k.sphere(0.6, (0, 0.55, 1.15), g, scale=(1.2, 0.9, 0.75))
    for sx in (-1, 1):
        k.sphere(0.3, (sx * 0.42, 0.65, 1.65), g)
        k.sphere(0.23, (sx * 0.42, 0.82, 1.7), "#ffffff", rough=0.2)
        k.sphere(0.12, (sx * 0.42, 1.0, 1.72), "#111111", rough=0.2)
        k.sphere(0.42, (sx * 0.8, -0.3, 0.42), g, scale=(0.8, 1.4, 0.9))
        k.box((0.4, 0.7, 0.14), (sx * 0.95, 0.35, 0.07), "#37b53a", bevel=0.05)
        k.box((0.3, 0.5, 0.12), (sx * 0.45, 0.95, 0.06), "#37b53a", bevel=0.05)
    k.box((0.75, 0.06, 0.07), (0, 1.1, 1.05), "#14532d", bevel=0.02)


def scorecard(k):
    k.box((1.7, 0.05, 1.25), (0, 0, 0.62), "#fffdf3", bevel=0.01)
    k.box((1.7, 0.06, 0.26), (0, 0, 1.12), "#1f8a4c", bevel=0.0)
    for i in range(3):
        k.box((1.5, 0.06, 0.03), (0, 0, 0.2 + i * 0.27), "#9ca3af", bevel=0)
    for x in (-0.4, 0.0, 0.4):
        k.box((0.03, 0.06, 0.95), (x, 0, 0.5), "#9ca3af", bevel=0)
    k.torus(0.17, 0.03, (0.6, 0.035, 0.6), "#ef4444", rot=(90, 0, 0))


def sand_pile(k):
    for (x, y, r, h, c) in ((0, 0, 2.6, 1.5, "#ecd394"), (1.5, 0.6, 1.5, 0.9, "#e6c985"), (-1.6, 0.4, 1.6, 0.8, "#f0d9a0")):
        k.cyl(r, h, (x, y, h / 2), c, r2=r * 0.12, sides=18, rough=0.95, bevel=0)
    k.sphere(0.3, (0.7, 1.9, 0.9), "#ffffff", rough=0.3)                    # one golf-ball eye left over
    k.sphere(0.13, (0.75, 2.15, 0.95), "#111111", rough=0.3)


def bucket_sand(k):                                   # a beach bucket with one of the boys in it
    k.cyl(1.0, 1.7, (0, 0, 0.88), "#38bdf8", r2=1.3, sides=22, rough=0.35)
    k.torus(1.3, 0.1, (0, 0, 1.72), "#0284c7", rough=0.35)
    k.cyl(1.2, 0.75, (0, 0, 2.05), "#ecd394", r2=0.15, sides=18, rough=0.95, bevel=0)
    k.torus(1.25, 0.06, (0, 0.25, 1.75), "#f8fafc", rot=(62, 0, 0), rough=0.3)
    k.sphere(0.3, (0.3, 0.75, 2.02), "#ffffff", rough=0.3)
    k.sphere(0.13, (0.33, 1.02, 2.06), "#111111", rough=0.3)


def big_nest(k):                                      # an albatross-sized nest of sticks
    for i in range(46):
        a = i * 2.399
        R = 2.2 + 0.35 * ((i * 7) % 5) / 5
        k.cyl(0.11, 2.3, (R * math.cos(a), R * math.sin(a) * 0.8, 0.22 + 0.16 * (i % 6)), ("#8a5a34", "#a8743f", "#6b4423")[i % 3],
              rot=(84 + (i * 5) % 14, 0, math.degrees(math.atan2(math.cos(a), -math.sin(a) * 0.8)) + 90 + (i * 11) % 24 - 12), sides=6, bevel=0, rough=0.95)
    k.cyl(2.1, 0.35, (0, 0, 0.2), "#7a5230", sides=20, rough=0.95).scale = (1, 0.8, 1)


def big_egg(k, crack=False):
    k.sphere(1.5, (0, 0, 1.9), "#fff6e0", scale=(1.0, 1.0, 1.28), rough=0.35)
    for (x, z, q) in ((-0.7, 2.6, 0.2), (0.5, 3.3, 0.15), (0.85, 1.6, 0.22), (-0.95, 1.55, 0.17), (0.1, 1.0, 0.2), (-0.3, 3.2, 0.13)):
        y = 1.5 * math.sqrt(max(0.05, 1 - (x / 1.5) ** 2 - ((z - 1.9) / 1.92) ** 2))
        k.sphere(q, (x, y, z), "#37b6a5", scale=(1, 0.4, 1), rough=0.4)
    if crack:                                         # a jagged dark gap, two eyes peeking out, cracks running off it
        def at(x, z, q=1.0):
            return 1.5 * q * math.sqrt(max(0.03, 1 - (x / 1.5) ** 2 - ((z - 1.9) / 1.92) ** 2))
        for i in range(9):
            x = -1.12 + i * 0.28
            z = 2.45 + (0.1 if i % 2 else -0.1)
            q = 0.36 if i in (0, 8) else 0.58
            k.box((q, 0.12, q), (x, at(x, z), z), "#1c0f14", rot=(0, 45, -math.degrees(math.asin(x / 1.5))), bevel=0)
        for (x, z, L, r) in ((-1.0, 2.0, 0.6, 60), (0.1, 3.05, 0.7, 75), (0.9, 1.95, 0.6, 115), (-0.2, 1.85, 0.7, 80)):
            k.box((L, 0.1, 0.08), (x, at(x, z), z), "#4a3a34", rot=(0, r, -math.degrees(math.asin(x / 1.5))), bevel=0)
        for sx in (-1, 1):
            k.sphere(0.2, (sx * 0.36, at(0.36, 2.45) + 0.02, 2.45), "#ffd23f", scale=(1, 0.5, 1), emit=1.5, rough=0.2)
            k.box((0.08, 0.08, 0.27), (sx * 0.36, at(0.36, 2.45) + 0.13, 2.45), "#111111", bevel=0.02)


def sandwich(k):
    for z, c, w in ((0.14, "#d9a25f", 1.7), (0.34, "#ffd23f", 1.85), (0.46, "#ef4444", 1.6), (0.58, "#5ccf3a", 1.95), (0.8, "#e0ab68", 1.7)):
        k.box((w, w * 0.9, 0.26 if w == 1.7 else 0.12), (0, 0, z), c, bevel=0.08, rough=0.7)


def mayor_hat(k):
    k.cyl(1.15, 0.14, (0, 0, 0.08), "#14532d", sides=26, rough=0.5)
    k.cyl(0.74, 1.25, (0, 0, 0.75), "#166534", r2=0.82, sides=26, rough=0.5)
    k.cyl(0.79, 0.28, (0, 0, 0.32), "#ffd23f", sides=26, rough=0.3)


def windmill_sails(k):                                # turns about its local x: place it with yaw 90 and spin the path's pitch
    k.cyl(0.75, 0.9, (0.2, 0, 0), "#ffd23f", rot=(0, 90, 0), sides=18, rough=0.3)
    for i in range(4):
        piv = bpy.data.objects.new("sail", None)
        bpy.context.scene.collection.objects.link(piv)
        piv.parent = k.root
        piv.rotation_euler = (math.radians(90 * i), 0, 0)
        P = [k.box((0.3, 0.4, 7.4), (0.1, 0, 3.7), "#8a5a34", bevel=0.05, rough=0.8)]
        for j in range(5):
            P.append(k.box((0.14, 1.7, 0.98), (0.12, 1.0, 2.2 + j * 1.12), "#ff4d4d" if j % 2 else "#ffffff", bevel=0.05, rough=0.6))
        for o in P:
            o.parent = piv


def fish(k):
    c, d = "#ff8c42", "#e2652a"
    k.sphere(0.8, (0, 0, 0.55), c, scale=(1.5, 0.45, 0.72), rough=0.35)
    k.sphere(0.62, (0.05, 0.0, 0.42), "#ffe2c4", scale=(1.5, 0.5, 0.6), rough=0.35)
    for sz in (-1, 1):
        k.box((0.8, 0.14, 0.42), (-1.45, 0, 0.55 + sz * 0.24), d, rot=(0, sz * 32, 0), bevel=0.05)
    k.box((0.7, 0.12, 0.35), (0, 0, 1.15), d, rot=(0, 12, 0), bevel=0.05)
    k.box((0.42, 0.1, 0.24), (0.1, 0.38, 0.5), d, rot=(0, 30, 0), bevel=0.04)
    k.sphere(0.2, (0.75, 0.24, 0.72), "#ffffff", rough=0.2)
    k.sphere(0.1, (0.8, 0.4, 0.72), "#111111", rough=0.2)


def big_pencil(k):                                    # lies along x, the tip at +x
    k.cyl(0.3, 3.2, (0, 0, 0.3), "#ffc928", rot=(0, 90, 0), sides=6, bevel=0)
    k.cyl(0.3, 0.7, (1.95, 0, 0.3), "#f2d3a2", r2=0.09, rot=(0, 90, 0), sides=6, bevel=0)
    k.cyl(0.1, 0.24, (2.38, 0, 0.3), "#222222", r2=0.01, rot=(0, 90, 0), sides=6, bevel=0)
    k.cyl(0.32, 0.4, (-1.75, 0, 0.3), "#cfd6e2", rot=(0, 90, 0), sides=12, rough=0.25)
    k.cyl(0.31, 0.45, (-2.12, 0, 0.3), "#ff7d9c", rot=(0, 90, 0), sides=12)


def bus(k):
    K.school_bus((0, 0, 0), 0).parent = k.root


def splash(k):                                        # a crown of water; grow and shrink it with the path's scale value
    k.cyl(1.5, 2.6, (0, 0, 1.1), "#bfeaff", r2=0.5, sides=14, rough=0.1, emit=0.25, bevel=0)
    k.cyl(0.7, 4.6, (0, 0, 2.2), "#ffffff", r2=0.12, sides=12, rough=0.1, emit=0.25, bevel=0)
    for i in range(10):
        a = 2 * math.pi * i / 10
        r, h = 1.7 + 0.5 * (i % 2), 2.3 + 0.9 * (i % 3)
        k.cyl(0.32, 2.4, (math.cos(a) * r * 0.75, math.sin(a) * r * 0.75, 1.0), "#7fd0f7", r2=0.05,
              rot=(-math.sin(a) * 28, math.cos(a) * 28, 0), sides=8, rough=0.1, emit=0.15, bevel=0)
        k.sphere(0.2 + 0.07 * (i % 3), (math.cos(a) * r, math.sin(a) * r, h), "#e6f8ff", rough=0.1, emit=0.25)


# ------------------------------------------------------------------ creatures

def _shade(h, k):
    c = [int(h[i:i + 2], 16) for i in (1, 3, 5)]
    return "#%02x%02x%02x" % tuple(max(0, min(255, int(v * k))) for v in c)


def _feather_wings(k, x0, y, z, L, W, color, layers=3):
    for sx, nm in ((-1, "L"), (1, "R")):
        piv = bpy.data.objects.new("bugwing_" + nm, None)
        bpy.context.scene.collection.objects.link(piv)
        piv.parent = k.root
        piv.location = (sx * x0, y, z)
        piv["side"] = sx
        for j in range(layers):
            l = L * (1 - 0.13 * j)
            o = k.box((l, W * 0.45, 0.16), (0, 0, 0), _shade(color, 1.0 - 0.16 * j), bevel=0.06)
            o.parent = piv
            o.location = (sx * l / 2, -W * 0.36 * j + W * 0.2, -0.05 * j)
            o.rotation_euler = (0, 0, math.radians(-sx * 7 * j))


def bird(k, color="#facc15", cap=None, stache=False, eagle=False, wing=None, visor=None):
    from creatures import _eyes
    belly, dark = ("#ffffff", _shade(color, 0.72)) if eagle else (_shade(color, 1.25), _shade(color, 0.75))
    head = "#ffffff" if eagle else color
    k.sphere(1.25, (0, 0, 1.75), color, scale=(1.0, 1.12, 0.98), rough=0.6)
    k.sphere(1.05, (0, 0.38, 1.6), dark if eagle else belly, scale=(0.9, 0.98, 0.92), rough=0.6)
    k.sphere(0.92, (0, 0.55, 3.05), head, rough=0.6)
    _eyes(k, 0.4, 1.32, 3.22, r=0.3, angry=eagle)
    k.cyl(0.3 if not eagle else 0.36, 0.75, (0, 1.65, 2.9), "#ff9f1c", r2=0.03, rot=(-100, 0, 0), sides=12, bevel=0)
    if eagle:
        k.box((0.3, 0.28, 0.45), (0, 1.86, 2.68), "#ff9f1c", bevel=0.08)
    for sx in (-1, 1):
        k.box((0.18, 0.18, 0.7), (sx * 0.45, 0.1, 0.4), "#ff9f1c", bevel=0.04)
        for d in (-20, 0, 20):
            k.box((0.14, 0.6, 0.12), (sx * 0.45 + d * 0.009, 0.4, 0.06), "#ff9f1c", rot=(0, 0, -d), bevel=0.03)
    for d in (-22, 0, 22):
        k.box((0.5, 1.5, 0.14), (d * 0.028, -1.65, 1.75), "#ffffff" if eagle else dark, rot=(-18, 0, d), bevel=0.05)
    if wing:                                              # the albatross: huge dark wings
        _feather_wings(k, 0.95, 0.0, 2.35, 5.0, 1.7, wing)
    else:
        _feather_wings(k, 0.95, 0.0, 2.35, 3.6 if eagle else 2.0, 1.9 if eagle else 1.4, color if not eagle else dark)
    if visor:                                             # Penny's visor and long hair
        k.cyl(0.95, 0.3, (0, 0.52, 3.55), visor, sides=24, bevel=0.03)
        k.box((1.4, 0.8, 0.12), (0, 1.55, 3.5), visor, rot=(-4, 0, 0), bevel=0.05)
        for sx in (-1, 1):
            k.box((0.26, 0.4, 1.7), (sx * 0.9, 0.35, 2.7), "#4a2f22", rot=(0, sx * 7, 0), bevel=0.1)
        k.sphere(0.93, (0, 0.42, 3.32), "#4a2f22", scale=(1, 0.95, 0.85), rough=0.7)
    if cap:
        k.sphere(0.88, (0, 0.5, 3.45), cap, scale=(1.05, 1.05, 0.7), rough=0.5)
        k.box((1.2, 0.85, 0.12), (0, 1.5, 3.62), "#ef4444" if eagle else _shade(cap, 0.85), rot=(-6, 0, 0), bevel=0.05)
    if stache:
        for sx in (-1, 1):
            k.box((0.62, 0.16, 0.24), (sx * 0.3, 1.62, 2.62), "#2b1a10", rot=(0, sx * 16, 0), bevel=0.08)


def bogeyman(k, pose="down", mad=False):
    """Swamp-green sand monster with golf-ball eyes, a flagpole for a tooth pick and grass for hair. ~7.4 tall at scale 1."""
    g, g2, sand, lime = "#3f7d2c", "#569c3a", "#e6c985", "#8fdc4a"
    for sx in (-1, 1):
        k.box((1.25, 1.3, 2.0), (sx * 0.85, 0, 1.1), g, bevel=0.3, rough=0.9)
        k.box((1.6, 2.0, 0.7), (sx * 0.85, 0.3, 0.35), sand, bevel=0.25, rough=0.95)
    k.sphere(2.05, (0, 0, 3.9), g, scale=(1.05, 0.85, 1.1), rough=0.95)
    k.sphere(1.6, (0, 0.62, 3.6), g2, scale=(0.95, 0.75, 1.0), rough=0.95)
    k.box((3.3, 2.6, 2.3), (0, 0.35, 6.2), g, bevel=0.55, rough=0.95)
    k.box((2.7, 0.3, 0.85), (0, 1.62, 5.55), "#1c0f14", bevel=0.12)
    for i in range(5):
        k.cyl(0.22, 0.45, (-1.05 + i * 0.52, 1.8, 5.8), "#fffbe8", r2=0.02, rot=(180, 0, 0), sides=4, bevel=0)
    for i in range(4):
        k.cyl(0.2, 0.4, (-0.8 + i * 0.53, 1.8, 5.3), "#fffbe8", r2=0.02, sides=4, bevel=0)
    for sx in (-1, 1):
        k.sphere(0.62, (sx * 0.78, 1.55, 6.75), "#ffffff", rough=0.25, emit=0.25)
        for (a, b) in ((0.2, 0.42), (-0.35, 0.3), (0.38, -0.2), (-0.1, -0.45)):
            k.sphere(0.07, (sx * 0.78 + a, 2.0, 6.75 + b), "#cfd6e2", rough=0.5)
        k.sphere(0.26, (sx * 0.66, 2.05, 6.7), "#ef2020" if mad else "#111111", emit=2.0 if mad else 0, rough=0.2)
        k.box((1.4, 0.35, 0.32), (sx * 0.8, 1.85, 7.42), "#27521b", rot=(0, sx * 24, 0), bevel=0.1)
    for i in range(13):                                                     # grass hair
        x = -1.5 + i * 0.25
        k.cyl(0.17, 1.0 + 0.45 * ((i * 7) % 3), (x, 0.2 + 0.5 * ((i % 3) - 1), 7.75), lime if i % 2 else g2, r2=0.01,
              rot=(8 * ((i % 3) - 1), x * 14, 0), sides=5, bevel=0, rough=0.9)
    for sx, nm in ((-1, "L"), (1, "R")):
        piv = bpy.data.objects.new("bogey_arm_" + nm, None)
        bpy.context.scene.collection.objects.link(piv)
        piv.parent = k.root
        piv.location = (sx * 2.0, 0.2, 5.1)
        parts = [k.box((1.0, 1.0, 2.4), (0, 0, -1.1), g, bevel=0.3, rough=0.95),
                 k.box((1.1, 1.1, 1.9), (0, 0.05, -2.9), g2, bevel=0.3, rough=0.95),
                 k.box((1.5, 1.2, 1.0), (0, 0.1, -4.1), sand, bevel=0.3, rough=0.95)]
        parts += [k.cyl(0.2, 0.8, (dx, 0.3, -4.9), "#fffbe8", r2=0.02, rot=(180, 0, 0), sides=5, bevel=0) for dx in (-0.45, 0.0, 0.45)]
        for o in parts:
            o.parent = piv
        piv.rotation_euler = (math.radians(105), 0, math.radians(sx * 8)) if pose == "reach" else \
            (math.radians(10), math.radians(-sx * 10), 0) if pose == "down" else (math.radians(20), math.radians(-sx * 140), 0)


def _dbl_head(k, x, tilt, goofy, mad, dizzy, talk, g="#1f7566", brow="#0f4238", at=(0.25, 5.2), mum=None):
    """One head of the Double Bogey on its own neck pivot. mum = dict(glasses, cry): the Triple Bogey (curlers, lipstick, lashes)."""
    piv = bpy.data.objects.new("dbl_neck", None)
    bpy.context.scene.collection.objects.link(piv)
    piv.parent = k.root
    piv.location = (x, at[0], at[1])
    piv.rotation_euler = (0, math.radians(tilt), 0)
    g2 = "#ff8c2b"
    P = [k.cyl(0.75, 1.2, (0, -0.1, 0.1), g, sides=14, rough=0.95),
         k.box((2.5, 2.3, 2.2), (0, 0.1, 1.55), g, bevel=0.5, rough=0.95)]
    mh = 1.25 if talk else 0.7
    P.append(k.box((2.0, 0.3, mh), (0, 1.2, 1.05 - (mh - 0.7) * 0.45), "#1c0f14", bevel=0.12))
    for i in range(4):
        P.append(k.cyl(0.19, 0.4, (-0.72 + i * 0.48, 1.36, 1.28), "#fffbe8", r2=0.02, rot=(180, 0, 0), sides=4, bevel=0))
    for i in range(3 if not goofy else 1):
        P.append(k.cyl(0.19, 0.38, (-0.48 + i * 0.48, 1.36, 0.88 - (mh - 0.7) * 0.9), "#fffbe8", r2=0.02, sides=4, bevel=0))
    if goofy:
        P.append(k.box((0.7, 0.55, 0.2), (0.25, 1.55, 0.72 - (mh - 0.7) * 0.8), "#ff6b81", rot=(-18, 0, 0), bevel=0.09))
    for sx in (-1, 1):
        r = 0.62 if (goofy and sx > 0) else 0.5
        P.append(k.sphere(r, (sx * 0.6, 1.1, 2.1), "#ffffff", rough=0.25, emit=0.25))
        for (a, b) in ((0.16, 0.3), (-0.26, 0.2), (0.28, -0.14), (-0.08, -0.34)):
            P.append(k.sphere(0.055, (sx * 0.6 + a, 1.12 + r * 0.78, 2.1 + b), "#cfd6e2", rough=0.5))
        if dizzy:
            for rr in (45, -45):
                P.append(k.box((0.75, 0.12, 0.17), (sx * 0.6, 1.16 + r, 2.1), "#111111", rot=(0, rr, 0), bevel=0.03))
        else:
            P.append(k.sphere(0.21, (sx * (0.42 if goofy else 0.5), 1.1 + r * 0.82, 2.05 + (0.12 * sx if goofy else 0)),
                              "#ffb300" if mad else "#111111", emit=1.6 if mad else 0, rough=0.2))
        if not dizzy:
            P.append(k.box((1.1, 0.32, 0.28), (sx * 0.62, 1.3, 2.68 + (0.12 if goofy else 0)), brow,
                           rot=(0, sx * ((24 if not goofy else -10) if not (mum and mum.get("cry")) else -24), 0), bevel=0.1))
    if mum is not None:
        _mum_bits(k, P, mum, mh, g)
    for i in range(9 if mum is None else 0):
        P.append(k.cyl(0.16, 0.9 + 0.4 * ((i * 7) % 3), (-1.05 + i * 0.26, 0.1 + 0.45 * ((i % 3) - 1), 2.9), g2 if i % 2 else "#ffb347",
                       r2=0.01, rot=(8 * ((i % 3) - 1), (-1.05 + i * 0.26) * 18, 0), sides=5, bevel=0, rough=0.9))
    for o in P:
        o.parent = piv


def _mum_bits(k, P, mum, mh, g):
    """Curlers, lipstick, lashes, earrings (and glasses, tears) on one of the Triple Bogey's heads."""
    lip = "#ff2f6d"
    P.append(k.box((2.2, 0.26, 0.24), (0, 1.3, 1.5), lip, bevel=0.1, rough=0.3))
    P.append(k.box((2.0, 0.26, 0.24), (0, 1.3, 0.62 - (mh - 0.7) * 0.95), lip, bevel=0.1, rough=0.3))
    P.append(k.sphere(1.25, (0, -0.2, 2.45), "#ff9ecb", scale=(1.08, 0.95, 0.62), rough=0.8))        # the hairdo
    for (x, y, z) in ((-0.95, 0.35, 2.75), (0, 0.45, 3.0), (0.95, 0.35, 2.75), (-0.55, -0.25, 3.2), (0.55, -0.25, 3.2)):
        P.append(k.cyl(0.33, 0.85, (x, y, z), "#ff5fa8", rot=(0, 90, 0), sides=14, rough=0.6))         # curlers
        P.append(k.cyl(0.16, 0.92, (x, y, z), "#ffe1ef", rot=(0, 90, 0), sides=10, rough=0.6))
    for sx in (-1, 1):
        for j in range(3):                                                                          # lashes
            P.append(k.box((0.09, 0.3, 0.34), (sx * (0.78 + j * 0.17), 1.42, 2.52 - j * 0.1), "#1a1020", rot=(0, sx * (18 + j * 20), 0), bevel=0.02))
        P.append(k.sphere(0.2, (sx * 1.36, 0.3, 0.95), "#ffd23f", rough=0.2))                         # earrings
        if mum.get("glasses"):
            P.append(k.torus(0.62, 0.08, (sx * 0.62, 1.62, 2.08), "#ffd23f", rot=(90, 0, 0), rough=0.25))
        if mum.get("cry"):
            P.append(k.box((0.34, 0.16, 1.5), (sx * 0.72, 1.5, 1.05), "#59c8ff", bevel=0.08, rough=0.1, emit=0.3))
            P.append(k.sphere(0.26, (sx * 0.74, 1.62, 0.3), "#8fdcff", rough=0.1, emit=0.3))
    if mum.get("glasses"):
        P.append(k.box((0.3, 0.1, 0.1), (0, 1.66, 2.1), "#ffd23f", bevel=0.03))


def _bag(k, parent=None, at=(0, 0, 0), s=1.0, open_=False, rot=(0, 0, 0)):
    """The Triple Bogey's giant handbag, hanging from the handle at `at` (its bottom 3.9*s lower)."""
    piv = bpy.data.objects.new("bag", None)
    bpy.context.scene.collection.objects.link(piv)
    piv.parent = parent or k.root
    piv.location, piv.scale, piv.rotation_euler = at, (s,) * 3, tuple(math.radians(a) for a in rot)
    c, d, gold = "#e11d48", "#9f1239", "#ffd23f"
    P = [k.box((3.6, 1.7, 2.5), (0, 0, -2.65), c, bevel=0.35, rough=0.35),
         k.box((3.75, 1.8, 0.35), (0, 0, -3.7), d, bevel=0.12, rough=0.4),
         k.torus(1.05, 0.13, (0, 0, -1.2), d, rot=(90, 0, 0), rough=0.4)]
    if open_:
        P += [k.box((3.3, 1.4, 0.1), (0, 0, -1.4), "#2a0a14", bevel=0.02, rough=0.9),
              k.box((3.6, 0.3, 1.5), (0, -1.05, -0.8), c, rot=(24, 0, 0), bevel=0.12, rough=0.35)]
    else:
        P += [k.box((3.7, 1.85, 0.8), (0, 0.02, -1.65), d, bevel=0.2, rough=0.35),
              k.sphere(0.34, (0, 1.0, -1.95), gold, rough=0.2)]
    for sx in (-1, 1):
        P.append(k.sphere(0.2, (sx * 1.35, 0.9, -2.9), gold, rough=0.2))
    for o in P:
        o.parent = piv


def handbag(k):
    _bag(k, at=(0, 0, 3.9))


def handbag_open(k):
    _bag(k, at=(0, 0, 3.9), open_=True)


def triplebogey(k, pose="down", mad=False, talk="", cry=False, bag=True, sit=False):
    """The Bogeyman's and the Double Bogey's mum: three heads (first = screen-left), six fists, one handbag. ~10 tall."""
    g, belly, dress, sand = "#6b4aa8", "#8f6fce", "#ff7ab8", "#e6c985"
    dz = -1.5 if sit else 0.0
    for sx in (-1, 1):
        if sit:
            k.box((1.6, 2.6, 1.4), (sx * 1.5, 1.9, 0.75), g, bevel=0.3, rough=0.9)
            k.box((1.9, 0.8, 1.9), (sx * 1.5, 3.4, 0.98), "#c2185b", bevel=0.25, rough=0.5)
        else:
            k.box((1.6, 1.5, 2.0), (sx * 1.4, 0, 1.1), g, bevel=0.3, rough=0.9)
            k.box((1.9, 2.3, 0.75), (sx * 1.4, 0.3, 0.38), "#c2185b", bevel=0.25, rough=0.5)
    k.cyl(3.5, 2.6, (0, 0, 2.75 + dz), dress, r2=2.3, sides=26, rough=0.8).scale = (1, 0.78, 1)
    k.sphere(2.4, (0, 0, 4.5 + dz), dress, scale=(1.4, 0.82, 0.85), rough=0.85)
    for (x, z) in ((-2.0, 2.6), (-0.7, 2.1), (0.8, 2.7), (2.1, 2.2), (-1.4, 3.7), (0.1, 3.5), (1.5, 3.8)):    # polka dots
        y = 0.78 * math.sqrt(max(0.1, (3.5 - (z - 1.45) / 2.6 * 1.2) ** 2 - x * x))
        k.sphere(0.34, (x, y, z + dz), "#fff2f8", scale=(1, 0.35, 1), rough=0.8)
    for i in range(13):                                                                          # pearls
        a = math.pi * (i / 12)
        k.sphere(0.24, (2.5 * math.cos(a), 1.72 + 0.35 * math.sin(a), 5.75 - 0.75 * math.sin(a) + dz), "#ffffff", rough=0.15)
    for j, x in enumerate((2.75, 0.0, -2.75)):
        _dbl_head(k, x, (-14, 0, 14)[j], j == 2, mad and not cry, False, talk == ("first", "second", "third")[j], g=g, brow="#3a2168",
                  at=(0.25 + (0.35 if j == 1 else 0), 5.9 + (0.75 if j == 1 else 0) + dz), mum=dict(glasses=j == 1, cry=cry))
    for sx in (-1, 1):
        for n, z in enumerate((5.6, 4.6, 3.6)):
            piv = bpy.data.objects.new("mum_arm", None)
            bpy.context.scene.collection.objects.link(piv)
            piv.parent = k.root
            piv.location = (sx * (2.9 + (0.25 if n == 1 else 0.1)), 0.2, z + dz)
            for o in (k.box((0.85, 0.85, 1.9), (0, 0, -0.85), g, bevel=0.28, rough=0.95),
                      k.box((0.95, 0.95, 1.5), (0, 0.05, -2.3), belly, bevel=0.28, rough=0.95),
                      k.box((1.3, 1.2, 1.15), (0, 0.1, -3.35), sand, bevel=0.35, rough=0.95)):
                o.parent = piv
            swing = bag and sx > 0 and n == 1 and pose in ("swing", "swung")
            if swing:
                piv.rotation_euler = (math.radians(20 if pose == "swing" else 95), math.radians(-150 if pose == "swing" else 0), math.radians(0 if pose == "swing" else -20))
            elif pose == "up":
                piv.rotation_euler = (math.radians(12), math.radians(-sx * (150, 105, 62)[n]), 0)
            elif pose in ("reach", "hug"):
                piv.rotation_euler = (math.radians((104, 86, 66)[n]), 0, math.radians(sx * ((12, 24, 30)[n] if pose == "reach" else (46, 40, 36)[n])))
            elif bag and sx > 0 and n == 1:                  # arm out, the bag hangs off the fist
                piv.rotation_euler = (0, math.radians(-100), 0)
            else:
                piv.rotation_euler = (math.radians(10), math.radians(-sx * (66, 42, 16)[n]), 0)
            if bag and sx > 0 and n == 1:
                _bag(k, piv, (0, 0.1, -3.2), 0.95, rot=(0, 100 if pose == "down" else 0, 0))


def doublebogey(k, pose="down", mad=False, talk="", ko=False, bonk=False):
    """The Bogeyman's big brother: one body, two heads (the boss and the goofy one), four fists. ~9 tall at scale 1."""
    g, belly, sand = "#1f7566", "#2f9d86", "#e6c985"
    for sx in (-1, 1):
        k.box((1.6, 1.5, 2.0), (sx * 1.2, 0, 1.1), g, bevel=0.3, rough=0.9)
        k.box((2.0, 2.3, 0.75), (sx * 1.2, 0.3, 0.38), sand, bevel=0.25, rough=0.95)
    k.sphere(2.3, (0, 0, 3.7), g, scale=(1.32, 0.85, 1.0), rough=0.95)
    k.sphere(1.8, (0, 0.65, 3.4), belly, scale=(1.2, 0.75, 0.95), rough=0.95)
    tilt = 27 if (bonk or ko) else -9
    for x, goofy in ((1.55, False), (-1.55, True)):       # +x = screen-left: the boss
        _dbl_head(k, x, (-tilt if x > 0 else tilt), goofy, mad, bonk or ko, talk == ("goofy" if goofy else "boss"))
    for sx in (-1, 1):
        for z, low in ((4.9, False), (3.5, True)):
            piv = bpy.data.objects.new("dbl_arm", None)
            bpy.context.scene.collection.objects.link(piv)
            piv.parent = k.root
            piv.location = (sx * (2.6 if low else 2.5), 0.2, z)
            parts = [k.box((0.9, 0.9, 2.0), (0, 0, -0.9), g, bevel=0.28, rough=0.95),
                     k.box((1.0, 1.0, 1.6), (0, 0.05, -2.4), belly, bevel=0.28, rough=0.95),
                     k.box((1.35, 1.25, 1.2), (0, 0.1, -3.5), sand, bevel=0.35, rough=0.95)]
            for o in parts:
                o.parent = piv
            up = {"down": (18, 62), "reach": (100, 70), "up": (150, 75), "hips": (30, 40)}.get(pose, (18, 62))
            if pose == "up":
                piv.rotation_euler = (math.radians(12), math.radians(-sx * (142 if not low else 80)), 0)
            elif pose == "reach":
                piv.rotation_euler = (math.radians(102 if not low else 74), 0, math.radians(sx * (14 if not low else 26)))
            else:
                piv.rotation_euler = (math.radians(10), math.radians(-sx * (up[1] if not low else up[0])), 0)
    if ko:                                                # flat on his back
        piv = bpy.data.objects.new("dbl_ko", None)
        bpy.context.scene.collection.objects.link(piv)
        for o in list(k.root.children):
            o.parent = piv
        piv.parent = k.root
        piv.location = (0, 0.5, 1.15)
        piv.rotation_euler = (math.radians(80), 0, 0)


# ------------------------------------------------------------------ episode 4: ducks, the chick, the condor

def _duck_head(k, x, z, color, cap=None, glasses=False, lashes=False, y=0.75, bill="#ff8f1f"):
    from creatures import _eyes
    k.sphere(0.88, (x, y, z), color, rough=0.55)
    k.box((0.95, 0.95, 0.17), (x, y + 1.12, z - 0.12), bill, rot=(-6, 0, 0), bevel=0.08)       # flat bill, two halves
    k.box((0.8, 0.8, 0.14), (x, y + 1.0, z - 0.34), _shade(bill, 0.85), rot=(6, 0, 0), bevel=0.06)
    for sx in (-1, 1):
        k.sphere(0.29, (x + sx * 0.4, y + 0.66, z + 0.24), "#ffffff", scale=(1, 0.55, 1.15), rough=0.3)
        k.sphere(0.15, (x + sx * 0.36, y + 0.82, z + 0.22), "#111111", scale=(1, 0.5, 1.1), rough=0.2)
        if lashes:
            k.box((0.5, 0.12, 0.1), (x + sx * 0.45, y + 0.72, z + 0.62), "#111111", rot=(0, -sx * 18, 0), bevel=0.03)
        if glasses:
            for i in range(10):
                a = i * math.pi / 5
                k.box((0.31, 0.09, 0.09), (x + sx * 0.4 + 0.4 * math.cos(a), y + 0.9, z + 0.24 + 0.4 * math.sin(a)), "#facc15", rot=(0, -math.degrees(a) + 90, 0), bevel=0.02)
    if cap:
        k.sphere(0.86, (x, y - 0.03, z + 0.36), cap, scale=(1.04, 1.04, 0.72), rough=0.5)
        k.box((1.1, 0.75, 0.12), (x, y + 0.86, z + 0.62), _shade(cap, 0.85), rot=(-8, 0, 0), bevel=0.05)


def duck(k, color="#ffd92e", cap=None, triple=False):
    """A round rubber-duck kind of duck, ~3.6 tall at scale 1. triple = the Triple Bogey: three heads, pearls, polka dots."""
    if triple:
        color = "#8a63d2"
    w = 1.5 if triple else 1.0
    k.sphere(1.3, (0, -0.1, 1.45), "#ff7ab8" if triple else color, scale=(w, 1.22, 0.86), rough=0.55)
    k.sphere(0.95, (0, 0.55, 1.4), "#ff9ccb" if triple else _shade(color, 1.2), scale=(w, 0.95, 0.85), rough=0.6)
    k.box((0.8, 1.0, 0.3), (0, -1.55, 2.0), color, rot=(38, 0, 0), bevel=0.12)                    # tail up
    k.box((0.5, 0.8, 0.26), (0, -1.5, 2.3), color, rot=(55, 0, 0), bevel=0.1)
    for sx in (-1, 1):
        k.sphere(0.82, (sx * 1.2 * w, -0.25, 1.5), _shade(color, 0.88), scale=(0.28, 1.15, 0.68), rough=0.6)
        k.box((0.2, 0.2, 0.55), (sx * 0.45 * w, 0.0, 0.3), "#ff8f1f", bevel=0.04)
        k.box((0.75, 0.95, 0.13), (sx * 0.47 * w, 0.3, 0.07), "#ff8f1f", bevel=0.05)               # webbed feet
    if triple:
        for (x, z) in ((-1.2, 1.2), (0.0, 0.95), (1.2, 1.2), (-0.6, 1.7), (0.65, 1.7)):
            k.sphere(0.2, (x, 1.33 - 0.12 * abs(x), z), "#fff2f8", scale=(1, 0.4, 1), rough=0.8)
        for x, z, g in ((1.55, 2.95, False), (0.0, 3.4, True), (-1.55, 2.95, False)):
            k.cyl(0.42, 1.2, (x * 0.8, 0.5, z - 0.8), color, sides=14, bevel=0.05)
            _duck_head(k, x, z, color, glasses=g, lashes=True)
            for i in (-1, 0, 1):
                k.cyl(0.17, 0.5, (x + i * 0.42, 0.7, z + 0.85 - 0.1 * abs(i)), "#ff5fa8", rot=(0, 90, 0), sides=10, bevel=0.03)
            for i in range(7):
                a = math.pi * i / 6
                k.sphere(0.11, (x * 0.9 + 0.55 * math.cos(a), 0.85 + 0.35 * math.sin(a), z - 0.85), "#ffffff", rough=0.15)
    else:
        _duck_head(k, 0, 2.85, color, cap)


def chick(k, open_=False, shell=False, mad=False, full=False, wings=True):
    """What was in the egg: a round teal fluff ball with huge yellow eyes and pink ears. ~4.8 tall at scale 1; giant at 4-6."""
    c, c2, belly = "#35b9a8", "#2a9385", "#bff2e6"
    k.sphere(1.65 if not full else 1.95, (0, 0, 1.85), c, scale=(1.0, 0.98, 0.98), rough=0.85)
    k.sphere(1.3 if not full else 1.6, (0, 0.55, 1.7), belly, scale=(0.95, 0.9, 0.95), rough=0.85)
    k.sphere(1.28, (0, 0.35, 3.75), c, scale=(1.06, 1.0, 0.95), rough=0.85)
    for (x, r, L) in ((-0.34, -26, 0.8), (0.0, 0, 1.1), (0.34, 26, 0.8)):                         # tuft
        k.cyl(0.2, L, (x, 0.2, 5.1 + (0.1 if x == 0 else 0)), c2, r2=0.02, rot=(0, r, 0), sides=8, bevel=0, rough=0.85)
    for sx in (-1, 1):
        k.sphere(0.5, (sx * 0.56, 1.3, 4.0), "#ffd23f", scale=(1, 0.45, 1.1), emit=0.25, rough=0.25)   # the eyes from the egg
        k.sphere(0.27, (sx * 0.52, 1.5, 3.98), "#111111", scale=(1, 0.4, 1.15), rough=0.2)
        k.sphere(0.09, (sx * 0.44, 1.6, 4.14), "#ffffff", rough=0.2)
        k.sphere(0.46, (sx * 1.3, 0.3, 3.85), c2, scale=(0.42, 1.0, 1.15), rough=0.85)               # ear: a fluffy rim and a pink cup
        k.sphere(0.33, (sx * 1.44, 0.34, 3.85), "#ff9db5", scale=(0.35, 1.0, 1.15), rough=0.6)
        k.sphere(0.15, (sx * 1.53, 0.36, 3.82), "#b8405f", scale=(0.3, 1.0, 1.15), rough=0.6)
        if mad:
            k.box((0.95, 0.16, 0.2), (sx * 0.58, 1.5, 4.55), c2, rot=(0, sx * 20, 0), bevel=0.05)
        k.box((0.26, 0.26, 0.6), (sx * 0.65, 0.15, 0.35), "#ff9f1c", bevel=0.06)
        for d in (-24, 0, 24):
            k.box((0.22, 0.85, 0.18), (sx * 0.65 + d * 0.012, 0.6, 0.1), "#ff9f1c", rot=(0, 0, -d), bevel=0.05)
    if open_:                                             # beak wide open
        k.cyl(0.5, 1.1, (0, 1.75, 3.72), "#ff9f1c", r2=0.05, rot=(-62, 0, 0), sides=14, bevel=0)
        k.cyl(0.46, 0.95, (0, 1.65, 2.92), "#f08a10", r2=0.05, rot=(-122, 0, 0), sides=14, bevel=0)
        k.sphere(0.46, (0, 1.42, 3.28), "#8f1d2c", scale=(1, 0.7, 1.0), rough=0.6)
        k.sphere(0.24, (0, 1.75, 3.1), "#ff6b81", scale=(1, 1.1, 0.5), rough=0.5)
    else:
        k.cyl(0.42, 1.0, (0, 1.95, 3.45), "#ff9f1c", r2=0.03, rot=(-96, 0, 0), sides=14, bevel=0)
    if shell:                                             # the top of the egg still on its head
        k.sphere(1.05, (0, 0.2, 4.85), "#fff6e0", scale=(1, 1, 0.62), rough=0.35)
        for i in range(10):
            a = i * math.pi / 5
            k.box((0.42, 0.12, 0.42), (0.98 * math.cos(a), 0.2 + 0.98 * math.sin(a), 4.72), "#fff6e0", rot=(0, 45, math.degrees(a) + 90), bevel=0)
        k.sphere(0.2, (0.4, 1.0, 5.15), "#37b6a5", scale=(1, 0.5, 1), rough=0.4)
    if wings:
        _feather_wings(k, 1.35, 0.0, 2.3, 1.7, 1.5, c2, layers=2)


def condor(k, open_=False, cry=False, kid=False, hug=False, nice=False):
    """The owner of the really, really big nest: black wings, a white ruff, a bald pink head. ~5.5 tall, wings 15 wide at scale 1.
    kid = Chip after his hole in one on a par five: his cap, his glasses, his blue shirt."""
    from creatures import _eyes
    body, wing, skin = ("#2f63e0", "#1f3f9a", "#f2b8a0") if kid else ("#20242e", "#20242e", "#ef9a9f")
    k.sphere(1.5, (0, 0, 1.9), body, scale=(1.0, 1.1, 1.05), rough=0.8)
    if kid:                                               # the khaki shorts
        k.sphere(1.42, (0, 0.02, 1.35), "#d8b47a", scale=(1.02, 1.1, 0.75), rough=0.8)
    for i in range(12):
        a = i * math.pi / 6
        k.sphere(0.5, (0.95 * math.cos(a), 0.35 + 0.8 * math.sin(a), 3.2), "#f4f4f4", rough=0.95)
    k.cyl(0.55, 1.1, (0, 0.55, 3.7), _shade(skin, 0.95), sides=14, bevel=0.1, rough=0.7)
    k.sphere(0.95, (0, 0.8, 4.6), skin, scale=(0.95, 1.1, 0.92), rough=0.6)
    if kid:
        k.sphere(0.98, (0, 0.72, 4.98), "#ffffff", scale=(1.06, 1.12, 0.72), rough=0.5)
        k.box((1.35, 0.95, 0.12), (0, 1.75, 5.2), "#e23b3b", rot=(-6, 0, 0), bevel=0.05)
        for (x, y, q) in ((-0.95, 0.5, 0.36), (0.95, 0.5, 0.36), (-0.8, 0.0, 0.4), (0.8, 0.0, 0.4), (0, -0.2, 0.42)):   # curls
            k.sphere(q, (x, y, 4.5), "#4a2f22", rough=0.8)
    else:
        k.box((0.3, 0.9, 0.7), (0, 1.0, 5.45), "#c7424f", bevel=0.12)
    _eyes(k, 0.45, 1.65, 4.75, r=0.34)
    if kid:
        for sx in (-1, 1):
            k.torus(0.43, 0.055, (sx * 0.47, 1.9, 4.75), "#1b1b1f", rot=(90, 0, 0), rough=0.3)
        k.box((0.16, 0.08, 0.08), (0, 1.95, 4.78), "#1b1b1f", bevel=0.02)
    else:
        t = -24 if not (cry or nice) else 22             # brows: angry, or soft
        for sx in (-1, 1):
            k.box((0.85, 0.24, 0.24), (sx * 0.46, 1.75, 5.12 + (0.08 if cry or nice else 0)), "#7d1f2b", rot=(0, sx * t, 0), bevel=0.06)
    if open_:
        k.cyl(0.42, 1.25, (0, 2.15, 4.5), "#f2d6a0", r2=0.12, rot=(-72, 0, 0), sides=12, bevel=0)
        k.box((0.3, 0.32, 0.55), (0, 2.66, 4.5), "#e0bd7c", bevel=0.08)
        k.cyl(0.36, 1.0, (0, 2.0, 3.82), "#e0bd7c", r2=0.1, rot=(-122, 0, 0), sides=12, bevel=0)
        k.sphere(0.4, (0, 1.75, 4.15), "#8f1d2c", scale=(1, 0.8, 1), rough=0.6)
        k.sphere(0.2, (0, 2.08, 3.98), "#ff6b81", scale=(1, 1.3, 0.5), rough=0.5)
    else:
        k.cyl(0.42, 1.2, (0, 2.2, 4.35), "#f2d6a0", r2=0.12, rot=(-96, 0, 0), sides=12, bevel=0)
        k.box((0.3, 0.32, 0.6), (0, 2.72, 4.05), "#e0bd7c", bevel=0.08)
    if cry:
        for sx in (-1, 1):
            k.box((0.24, 0.12, 1.1), (sx * 0.58, 1.82, 3.95), "#59c8ff", rot=(8, 0, 0), bevel=0.06, rough=0.1, emit=0.3)
            k.sphere(0.2, (sx * 0.6, 1.95, 3.35), "#8fdcff", rough=0.1, emit=0.3)
    for sx in (-1, 1):
        k.box((0.3, 0.3, 0.8), (sx * 0.6, 0.1, 0.4), "#8d8d95", bevel=0.05)
        for d in (-22, 0, 22):
            k.box((0.2, 0.9, 0.16), (sx * 0.6 + d * 0.012, 0.5, 0.08), "#8d8d95", rot=(0, 0, -d), bevel=0.04)
    if hug:                                               # both wings wrapped round whoever stands in front (y ~2.4)
        for sx in (-1, 1):
            for j in range(4):
                k.box((0.34, 3.0 - 0.25 * j, 0.62), (sx * 1.85, 1.35, 2.75 - 0.56 * j), _shade(wing, 1.0 + 0.35 * (j % 2)), rot=(0, 0, sx * 12), bevel=0.12)
                k.box((1.75 - 0.12 * j, 0.32, 0.6), (sx * 1.0, 2.95 - 0.1 * j, 2.65 - 0.56 * j), _shade(wing, 1.35 - 0.35 * (j % 2)), rot=(0, sx * 10, sx * 16), bevel=0.12)
    else:
        _feather_wings(k, 1.1, 0.0, 2.7, 6.6, 2.8, wing, layers=4)


def shoe(k):                                              # an old red sneaker, ~1.9 long, toe toward -x
    k.box((1.9, 0.8, 0.24), (0, 0, 0.12), "#ffffff", bevel=0.08)
    k.box((1.7, 0.72, 0.42), (0, 0, 0.42), "#ef4444", bevel=0.15)
    k.box((0.85, 0.7, 0.75), (0.42, 0, 0.85), "#ef4444", bevel=0.15)
    k.box((0.6, 0.46, 0.1), (0.42, 0, 1.22), "#3a1014", bevel=0.03)
    for i in range(3):
        k.box((0.12, 0.76, 0.08), (-0.02 - i * 0.24, 0, 0.72 - i * 0.05), "#ffffff", bevel=0.02)


def chick_wing(k):                                        # the giant chick's open wing seen as a hand: the top is z = 0
    c, c2 = "#35b9a8", "#2a9385"
    k.box((7.0, 5.4, 1.3), (0, 0, -0.66), c, bevel=0.5, rough=0.85)
    for i, y in enumerate((-1.9, -0.65, 0.65, 1.9)):
        k.box((3.2, 1.15, 0.9), (4.4 - 0.25 * abs(y), y, -0.45), c2 if i % 2 else c, rot=(0, -16, 0), bevel=0.35, rough=0.85)
    k.box((5.0, 3.6, 1.6), (-5.2, 0, -1.3), c2, rot=(0, -14, 0), bevel=0.55, rough=0.85)


def big_shadow(k):                                        # the chick's shadow on the grass: flat, bird shaped
    for (x, y, a, b) in ((0, 0, 4.2, 3.0), (0, 2.5, 2.6, 1.9), (-3.6, 0.2, 2.0, 1.0), (3.6, 0.2, 2.0, 1.0)):
        k.cyl(1.0, 0.03, (x, y, 0.03), "#2f6b1c", sides=36, bevel=0, rough=1.0).scale = (a, b, 1)
    k.cyl(0.7, 0.03, (0, 4.8, 0.03), "#2f6b1c", sides=3, bevel=0, rough=1.0)


def cloud(k):                                             # a chunky white cloud, ~8 wide, centre at the origin
    for (x, y, z, r) in ((0, 0, 0, 1.9), (-2.1, 0.2, -0.35, 1.45), (2.2, 0.1, -0.3, 1.5), (-0.9, 0.5, 0.75, 1.4), (1.1, -0.3, 0.8, 1.35), (3.5, 0, -0.7, 0.9), (-3.4, 0, -0.7, 0.95)):
        k.sphere(r, (x, y, z), "#ffffff", scale=(1.1, 0.9, 0.85), rough=1.0, emit=0.25)


def egg_shell(k):                                         # the bottom half of the egg, broken open
    k.cyl(1.05, 1.5, (0, 0, 0.8), "#fff6e0", r2=1.5, sides=22, bevel=0.0, rough=0.35)
    k.cyl(1.36, 0.06, (0, 0, 1.55), "#d9c9a2", sides=22, bevel=0.0, rough=0.6)
    for i in range(12):
        a = i * math.pi / 6
        k.box((0.56, 0.12, 0.56), (1.44 * math.cos(a), 1.44 * math.sin(a), 1.55), "#fff6e0", rot=(0, 45, math.degrees(a) + 90), bevel=0)
    for (x, z) in ((-0.6, 1.1), (0.55, 0.8), (0.1, 1.25)):
        k.sphere(0.2, (x, math.sqrt(max(0.2, (1.05 + 0.3 * z) ** 2 - x * x)), z), "#37b6a5", scale=(1, 0.4, 1), rough=0.4)


def ball_pile(k):                                         # a heap of used golf balls
    import random
    rng = random.Random(4)
    for z, n, R in ((0.36, 22, 2.3), (0.95, 13, 1.5), (1.5, 6, 0.8), (2.0, 1, 0.0)):
        for i in range(n):
            a = i * 2.399
            rr = R * math.sqrt((i + 0.5) / n)
            k.sphere(0.38, (rr * math.cos(a), rr * math.sin(a) * 0.8, z + rng.uniform(-0.05, 0.05)), ("#ffffff", "#f1f3f6")[i % 2], rough=0.35)


# ------------------------------------------------------------------ episode 5: what the condor takes, the mulligan

def _label(k, body, loc, size, color):
    o = K.text(body, loc, size, color)
    o.parent = k.root
    return o


def _clod(k, w, d):                                       # torn-out ground under a stolen building: grass on top at z = 1.6
    k.box((w, d, 0.5), (0, 0, 1.35), "#6cc936", bevel=0.15, rough=0.95)
    for i, (f, z) in enumerate(((0.9, 0.85), (0.7, 0.4), (0.45, 0.05))):
        k.box((w * f, d * f, 0.6), (0, 0, z), ("#7a4a2c", "#6a3e2a", "#5b3522")[i], bevel=0.18, rough=0.95)


def school_mini(k):                                       # the whole school, pulled out of the ground: 12 wide, ~9 tall
    _clod(k, 12.4, 7.2)
    brick, trim = "#b5533f", "#f2ead9"
    k.box((11.0, 5.6, 5.0), (0, -0.2, 4.1), brick, bevel=0.06, rough=0.9)
    k.box((11.5, 6.0, 0.5), (0, -0.2, 6.75), trim, bevel=0.08)
    k.box((4.0, 6.2, 1.6), (0, -0.1, 7.6), brick, bevel=0.06, rough=0.9)
    k.box((4.4, 6.5, 0.4), (0, -0.1, 8.5), trim, bevel=0.08)
    k.box((8.6, 0.25, 1.25), (0, 2.75, 5.75), "#2f4fd0", bevel=0.06)
    _label(k, "SCHOOL", (0, 2.95, 5.75), 1.05, "#ffffff")
    k.box((2.4, 0.3, 2.9), (0, 2.65, 3.05), "#6b3f22", bevel=0.05)
    k.box((0.1, 0.36, 2.9), (0, 2.68, 3.05), "#2b1a12", bevel=0)
    for x in (-4.1, -2.4, 2.4, 4.1):
        k.box((1.25, 0.25, 1.6), (x, 2.62, 3.7), trim, bevel=0.04)
        k.box((1.0, 0.3, 1.35), (x, 2.66, 3.7), "#9ad8ff", bevel=0.02, rough=0.15)
    k.cyl(0.75, 0.2, (0, 3.2, 7.65), "#ffffff", rot=(90, 0, 0), bevel=0.03)                     # the clock
    k.box((0.1, 0.1, 0.55), (0, 3.34, 7.85), "#111111", bevel=0)
    k.box((0.42, 0.1, 0.1), (-0.2, 3.34, 7.65), "#111111", bevel=0)


def pizza_shop(k):                                        # 9 wide, ~10 tall with the giant slice on the roof
    _clod(k, 10.0, 7.0)
    wall, red = "#fff1d6", "#c81e1e"
    k.box((8.6, 5.4, 4.6), (0, -0.2, 3.9), wall, bevel=0.06, rough=0.85)
    k.box((9.2, 6.0, 0.6), (0, -0.2, 6.45), red, bevel=0.1)
    k.box((4.4, 0.3, 2.2), (1.5, 2.45, 3.9), "#3b2a1c", bevel=0.05)
    k.box((4.0, 0.34, 1.8), (1.5, 2.46, 3.9), "#ffd98a", bevel=0.02, emit=0.5)
    k.box((1.9, 0.3, 3.2), (-2.6, 2.5, 3.2), "#7c4a24", bevel=0.05)
    k.box((1.2, 0.34, 1.0), (-2.6, 2.52, 3.9), "#9ad8ff", bevel=0.02, rough=0.15)
    for i in range(9):                                    # striped awning
        k.box((0.98, 1.9, 0.22), (-3.92 + i * 0.98, 3.3, 5.55), red if i % 2 == 0 else "#ffffff", rot=(-24, 0, 0), bevel=0.03)
    k.box((6.6, 0.35, 1.7), (0, 2.6, 7.6), red, bevel=0.1)
    _label(k, "PIZZA", (0, 2.86, 7.6), 1.45, "#ffffff")
    c = k.cyl(1.75, 0.45, (0, 1.6, 9.7), "#ffcf4d", rot=(90, 0, 0), sides=3, bevel=0.06)           # the slice, tip down
    c.rotation_euler = (math.radians(90), math.radians(180), 0)
    k.box((3.2, 0.6, 0.5), (0, 1.6, 10.7), "#d08a3c", bevel=0.18)
    for (x, z) in ((-0.6, 10.15), (0.55, 10.05), (0.0, 9.35)):
        k.cyl(0.3, 0.6, (x, 1.6, z), "#c0392b", rot=(90, 0, 0), sides=16, bevel=0.04)


def mulligan(k):                                          # the golden do-over card, held like a scorecard
    k.box((1.9, 0.07, 1.3), (0, 0, 0.65), "#ffc928", bevel=0.05, rough=0.22, emit=0.25)
    k.box((1.72, 0.09, 1.12), (0, 0, 0.65), "#fff3c4", bevel=0.03, rough=0.4, emit=0.15)
    _label(k, "MULLIGAN", (0, 0.06, 0.86), 0.29, "#b45309")
    _label(k, "1 DO-OVER", (0, 0.06, 0.43), 0.24, "#1f7a3d")


def mohawk(k):                                            # the Mayor's haircut: sits on top of a head
    k.box((0.5, 1.7, 0.4), (0, 0, 0.1), "#ff3fa4", bevel=0.1, rough=0.7)
    for i in range(6):
        k.cyl(0.3, 1.3 - 0.1 * abs(i - 2.5), (0, -0.85 + i * 0.34, 0.85), ("#ff3fa4", "#39e07a", "#ffd23f")[i % 3], r2=0.02, rot=(-(i - 2.5) * 11, 0, 0), sides=6, bevel=0)


def feather_arms(k):                                      # Chip mid-change: a row of blue feathers along each arm held out sideways
    for sx in (-1, 1):
        for i in range(6):
            k.box((0.42, 0.14, 1.25 - 0.08 * i), (sx * (1.35 + i * 0.38), 0.15, 2.6 + 0.02 * i), ("#2f63e0", "#4d7cf0", "#1f3f9a")[i % 3], rot=(0, sx * -8, 0), bevel=0.06, rough=0.7)


def big_wings(k):                                         # the wings that pop out of his back (z 0 = the ground)
    for sx in (-1, 1):
        for j in range(5):
            L = 5.6 - 0.7 * j
            k.box((L, 0.24, 0.85), (sx * (0.9 + L / 2 * 0.92), -0.75 - 0.05 * j, 5.5 - 0.72 * j + 0.2 * L), _shade("#2f63e0", 1.0 - 0.12 * j), rot=(0, sx * -24, 0), bevel=0.1, rough=0.7)


def nose_beak(k):                                         # the really big beak: sits on a face, the base at the origin, pointing +y
    k.cyl(0.62, 2.3, (0, 1.1, 0.1), "#f2d6a0", r2=0.2, rot=(-94, 0, 0), sides=14, bevel=0, emit=0.22)
    k.box((0.42, 0.45, 0.95), (0, 2.15, -0.28), "#e0bd7c", bevel=0.12)


def peak(rng):
    """The top of the mountain at the end of hole eighteen: the green is z = 0, the town lies 60 studs below. Cup spot at CUP18."""
    S.plane("valley", -1500, -1500, 1500, 1500, -60.0, _turf("rough", "#4fae2c", 0.62))
    R = Batch("mesa")
    rock = [mat("mesa%d" % i, c, 0.95) for i, c in enumerate(("#a8714a", "#94603c", "#b98058"))]
    for i in range(6):
        R.cone((0, -6, -10.0 * (i + 1) - 0.1), 30.0 + 4.5 * (i + 1), 27.0 + 4.5 * i, 10.0, rock[i % 3], 18)
    R.build()
    _blob("peak_rough", 0, -6, 27, 21, 0.0, _turf("collar", "#6cc936"), wob=0.05, seed=2.0)
    _blob("peak_green", 1, -2, 19, 9.0, 0.03, _turf("green", "#93e64a", 0.84), wob=0.05, seed=1.0)
    D = Batch("peak_rocks")
    for (x, y, q) in ((-19, -13, 2.6), (-22, -8, 1.7), (20, -14, 2.8), (23, -7, 1.6), (12, -21, 2.2), (-9, -22, 2.4)):
        D.cone((x, y, -0.2), q * 1.2, q * 0.45, q * 1.5, rock[int(q * 10) % 3], 7)
    D.build()
    M = Batch("valley_houses")
    cols = ("#ffd9a8", "#bfe3ff", "#ffc9d6", "#d8f3c4", "#fff0b8")
    rf = ("#3b6fb6", "#c4503f", "#5a8f3a", "#7a5aa0")
    for n in range(26):
        x, y = -150 + (n * 67) % 300, -90 - (n * 41) % 170
        M.box((x, y, -56), (12, 10, 8), mat("th%d" % (n % 5), cols[n % 5], 0.8))
        for i in range(4):
            M.box((x, y, -51.6 + i * 1.1), (13.4 - i * 3.0, 11.4 - i * 2.4, 1.1), mat("thr%d" % (n % 4), rf[n % 4], 0.8))
    for n in range(90):
        x, y = rng.uniform(-220, 220), rng.uniform(-300, -62)
        M.cone((x, y, -60), 4.6, 0.4, rng.uniform(9, 14), mat("pine", "#2f6b48", 0.85), 7)
    M.build()
    w = mat("cloud_set", "#ffffff", 1.0)
    for (x, y, z) in ((-52, -70, -14), (48, -84, -8), (-14, -120, -20), (90, -130, -4), (-100, -140, -2)):
        for _ in range(6):
            q = rng.uniform(3.0, 6.0)
            S._link(_ball("cl", x + rng.uniform(-9, 9), y + rng.uniform(-3, 3), z + rng.uniform(-2, 2.5), q, w))


def lot(rng):
    """A street in town with an empty lawn behind it: buildings come and go at (0, -12). Path y -3..3, houses far behind."""
    S.plane("rough", -900, -900, 900, 900, 0.0, _turf("rough", "#4fae2c", 0.62))
    S.plane("lawn", -60, -26, 60, -4, 0.012, _turf("fw1", "#74cf38"))
    path = S._noise_mat("club_path", "#e6d6b8", "#efe2c6", scale=30.0, rough=0.9, speck="#b9a888", bump=0.1)
    S.plane("walk", -200, -4, 200, 5, 0.03, path)
    M = Batch("lot_houses")
    cols = ("#ffd9a8", "#bfe3ff", "#ffc9d6", "#d8f3c4", "#fff0b8")
    rf = ("#3b6fb6", "#c4503f", "#5a8f3a", "#7a5aa0")
    for n, x in enumerate(range(-90, 91, 20)):
        y = -44 - 5 * (n % 2)
        M.box((x, y, 4), (13, 10, 8), mat("th%d" % (n % 5), cols[n % 5], 0.8))
        M.box((x, y + 5.1, 2.2), (2.4, 0.4, 4.4), mat("lot_door", "#7c4a24", 0.7))
        for sx in (-4, 4):
            M.box((x + sx, y + 5.1, 4.6), (2.4, 0.4, 2.2), mat("lot_win", "#9ad8ff", 0.2))
        for i in range(5):
            M.box((x, y, 8.4 + i * 0.95), (14.6 - i * 2.9, 11.8 - i * 2.3, 1.0), mat("thr%d" % (n % 4), rf[n % 4], 0.8))
    M.build()
    _flowers(rng, [(-17, -6.5, 9), (17, -6.5, 9), (-34, -6.5, 7), (34, -6.5, 7)])
    _trees(rng, lambda x, y: -56 < y < 14)


def sky(rng):
    """High above the clouds: the town is a green blur 90 studs below. People stand on the prop chick_wing (its top = z 0)."""
    S.plane("town_far", -1500, -1500, 1500, 1500, -90.0, _turf("rough", "#4fae2c", 0.62))
    T = Batch("tiny_town")
    for i in range(70):
        a, r = rng.uniform(0, 6.283), rng.uniform(20, 170)
        T.cone((r * math.cos(a), r * math.sin(a), -90), 4, 0.5, 9, mat("pine", "#2f6b48", 0.85), 6)
    T.build()
    w = mat("cloud_set", "#ffffff", 1.0)
    for i in range(46):                                   # a broken carpet of clouds below
        a, r = i * 2.399, 16 + 2.6 * i
        x, y = r * math.cos(a), r * math.sin(a) - 12
        if y > 14:
            continue
        for _ in range(6):
            q = rng.uniform(2.2, 5.0)
            S._link(_ball("cl", x + rng.uniform(-6, 6), y + rng.uniform(-3, 3), -15 + rng.uniform(-3, 2), q, w))


def _ball(name, x, y, z, r, m):
    import bmesh
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=2, radius=r)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    for f in me.polygons:
        f.use_smooth = True
    me.materials.append(m)
    o = bpy.data.objects.new(name, me)
    o.location, o.scale = (x, y, z), (1.25, 1.0, 0.72)
    return o


def creature(k, style, arg):
    o = [a for a in arg.split(":") if a]
    if style == "duck":
        c = [a for a in o if a.startswith("#")]
        return duck(k, "#35b9a8" if "teal" in o else "#ffd92e", c[0] if c else None, "triple" in o)
    if style == "chick":
        return chick(k, "open" in o, "shell" in o, "mad" in o, "full" in o, "nowing" not in o)
    if style == "condor":
        return condor(k, "open" in o, "cry" in o, "kid" in o, "hug" in o, "nice" in o)
    if style == "eagle":
        bird(k, "#7a4a26", cap="#ffffff", eagle=True)
    elif style == "albatross":                             # Penny
        bird(k, "#f4f7fb", wing="#3b4656", visor=next((a for a in o if a.startswith("#")), "#ffe14d"))
    elif style == "doublebogey":
        doublebogey(k, next((a for a in o if a in ("down", "reach", "up")), "down"), "mad" in o,
                    next((a for a in o if a in ("boss", "goofy")), ""), "ko" in o, "bonk" in o)
    elif style == "triplebogey":
        triplebogey(k, next((a for a in o if a in ("down", "reach", "up", "hug", "swing", "swung")), "down"), "mad" in o,
                    next((a for a in o if a in ("first", "second", "third")), ""), "cry" in o, "nobag" not in o, "sit" in o)
    elif style == "bird":
        c = [a for a in o if a.startswith("#")]
        bird(k, c[0] if c else "#facc15", c[1] if len(c) > 1 else None, "stache" in o)
    else:
        bogeyman(k, next((a for a in o if a in ("down", "reach", "up")), "down"), "mad" in o)


PROPS = dict(golf_ball=golf_ball, golf_tee_peg=golf_tee_peg, golf_club=golf_club, golf_putter=golf_putter, golf_club_wrong=golf_club_wrong, golf_rake=golf_rake,
             golf_flag=golf_flag, golf_cart=golf_cart, frog=frog, scorecard=scorecard, sand_pile=sand_pile, fish=fish,
             big_pencil=big_pencil, bus=bus, splash=splash, handbag=handbag, handbag_open=handbag_open, bucket_sand=bucket_sand,
             big_nest=big_nest, big_egg=big_egg, big_egg_cracked=lambda k: big_egg(k, True), sandwich=sandwich, mayor_hat=mayor_hat,
             windmill_sails=windmill_sails, shoe=shoe, chick_wing=chick_wing, big_shadow=big_shadow, cloud=cloud, egg_shell=egg_shell, ball_pile=ball_pile,
             school_mini=school_mini, pizza_shop=pizza_shop, mulligan=mulligan, mohawk=mohawk, feather_arms=feather_arms, big_wings=big_wings, nose_beak=nose_beak)
