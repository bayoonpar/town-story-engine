"""Golf kit: the course ("golf_green", "golf_tee", "golf_club" sets in render/setlib), golf props, birds, the Bogeyman.

Sets (actors around the origin, camera on +y):
  golf_green   the putting green: cup at (4, -1) with its flag, a big sand bunker behind (centre (-7, -15)), a pond.
  golf_tee     the tee box: tee markers, HOLE 3 sign, fairway stripes running to screen-right (-x), a big tree at (-20, -7).
  golf_club    the plaza in front of the clubhouse.
Creature styles (plan "turkeys"): "bird:<body colour>:<cap colour>[:stache]", "eagle", "bogeyman[:reach][:mad]".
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


def course(rng, lk, variant):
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
    elif variant in ("tee", "tee4"):
        for i in range(-3, 14):                                        # stripes run away to screen-right (-x)
            S.plane("stripe", -i * 9 - 9, -13, -i * 9, 7, 0.012, _turf("fw%d" % (i % 2), "#74cf38" if i % 2 else "#5fbd2e"))
        _blob("teebox", 0, 0, 9, 5.2, 0.03, _turf("green", "#93e64a", 0.84), wob=0.03)
        B = Batch("tee_markers")
        for y in (-3.4, 3.4):
            B.cone((-3.6, y * 1.3, 0), 0.36, 0.28, 0.45, mat("teemark", "#ef4444", 0.4), 12)
        T = Batch("hero_tree")
        K._round_tree(T, *((-20.0, -7.0) if variant == "tee" else (-9.0, -15.0)), 1.9, mat("tree_leaf", "#3fa548", 0.8), mat("tree_trunk", "#7a4a2c", 0.9), rng)
        T.build()
        sg = mat("sg_green", "#145c39", 0.5)                            # the hole sign, behind the tee
        for x in (4.6, 9.4):
            B.box((x, -7.0, 2.0), (0.4, 0.4, 4.0), mat("sg_post", "#8a5a34", 0.7))
        B.box((7.0, -7.0, 4.3), (6.4, 0.45, 3.7), mat("sg_wood", "#8a5a34", 0.7))
        B.box((7.0, -6.85, 4.3), (5.8, 0.4, 3.1), sg)
        B.build()
        K.text("HOLE 3" if variant == "tee" else "HOLE 4", (7.0, -6.55, 4.95), 1.35, "#ffffff")
        K.text("PAR 3" if variant == "tee" else "PAR 4", (7.0, -6.55, 3.55), 1.35, "#ffe14d")
        if variant == "tee":
            _bunker(-7, -19, 8, 4, 2.0)
        else:                                                           # hole 4: a water trap in the ball's way
            _pond(-22, -6, 6.5)
        _pond(20, -24, 7)
        clubhouse(-6, -80, 1.0)
        _flowers(rng, [(13.5, -7, 5)])
        keep = lambda x, y: (abs(x + 6) < 34 and y < -60) or math.hypot(x - 20, y + 24) < 15 or (x < 10 and -28 < y < 12) or abs(y) < 14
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
    if variant != "club":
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


PROPS = dict(golf_ball=golf_ball, golf_tee_peg=golf_tee_peg, golf_club=golf_club, golf_putter=golf_putter, golf_club_wrong=golf_club_wrong, golf_rake=golf_rake,
             golf_flag=golf_flag, golf_cart=golf_cart, frog=frog, scorecard=scorecard, sand_pile=sand_pile, fish=fish,
             big_pencil=big_pencil, bus=bus, splash=splash)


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


def _dbl_head(k, x, tilt, goofy, mad, dizzy, talk):
    """One head of the Double Bogey on its own neck pivot."""
    piv = bpy.data.objects.new("dbl_neck", None)
    bpy.context.scene.collection.objects.link(piv)
    piv.parent = k.root
    piv.location = (x, 0.25, 5.2)
    piv.rotation_euler = (0, math.radians(tilt), 0)
    g, g2 = "#1f7566", "#ff8c2b"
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
            P.append(k.box((1.1, 0.32, 0.28), (sx * 0.62, 1.3, 2.68 + (0.12 if goofy else 0)), "#0f4238",
                           rot=(0, sx * (24 if not goofy else -10), 0), bevel=0.1))
    for i in range(9):
        P.append(k.cyl(0.16, 0.9 + 0.4 * ((i * 7) % 3), (-1.05 + i * 0.26, 0.1 + 0.45 * ((i % 3) - 1), 2.9), g2 if i % 2 else "#ffb347",
                       r2=0.01, rot=(8 * ((i % 3) - 1), (-1.05 + i * 0.26) * 18, 0), sides=5, bevel=0, rough=0.9))
    for o in P:
        o.parent = piv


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


def creature(k, style, arg):
    o = [a for a in arg.split(":") if a]
    if style == "eagle":
        bird(k, "#7a4a26", cap="#ffffff", eagle=True)
    elif style == "albatross":                             # Penny
        bird(k, "#f4f7fb", wing="#3b4656", visor="#ffe14d")
    elif style == "doublebogey":
        doublebogey(k, next((a for a in o if a in ("down", "reach", "up")), "down"), "mad" in o,
                    next((a for a in o if a in ("boss", "goofy")), ""), "ko" in o, "bonk" in o)
    elif style == "bird":
        c = [a for a in o if a.startswith("#")]
        bird(k, c[0] if c else "#facc15", c[1] if len(c) > 1 else None, "stache" in o)
    else:
        bogeyman(k, next((a for a in o if a in ("down", "reach", "up")), "down"), "mad" in o)
