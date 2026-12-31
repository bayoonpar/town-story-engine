"""Basketball kit for the series "Travelling".

Sets: hoop_town (a street with a basketball court, hoop at (0, -15), rim 10 high, houses behind), moon (grey craters, the Earth in
the sky, stars, and a giant old hoop far away at (24, -70)).
Props: basketball and dad_ball (radius 0.75, origin = the centre), shot_clock, shot_clock_off, shot_clock_zero (a giant clock on posts, 21 wide,
26 high, stands at y -30), moon_footprint (15 long, along y, toe toward the camera), giant_legs (two huge basketball shoes with legs, 54 high).
"""
import math
import random

import bmesh
import bpy

import golf_kit as G
import sets as S
import sets_school as K
from sets import Batch, mat

ORANGE, SEAM = "#f27a1a", "#3a1a08"


def _lib():
    return __import__("proplib")


def _big_ball(name, loc, r, m, scale=(1, 1, 1), shadow=False):
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=64, v_segments=32, radius=r)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    for f in me.polygons:
        f.use_smooth = True
    me.materials.append(m)
    o = S._link(bpy.data.objects.new(name, me))
    o.location, o.scale = loc, scale
    o.visible_shadow = shadow
    return o


def _write(k, body, loc, size, color, emit=0.0):
    t = K.text(body, (0, 0, 0), size, color, emit=emit)
    t.parent = k.root
    t.location = loc
    return t


# ------------------------------------------------------------------ props

def basketball(k, r=0.75, writing=None):
    k.sphere(r, (0, 0, 0), ORANGE, rough=0.55)
    t = r * 0.045
    k.torus(r * 0.985, t, (0, 0, 0), SEAM, seg=36, ring=6)
    if not writing:
        k.torus(r * 0.985, t, (0, 0, 0), SEAM, rot=(90, 0, 0), seg=36, ring=6)
    for sx in (-1, 1):
        k.torus(r * 0.80, t, (sx * r * 0.58, 0, 0), SEAM, rot=(0, 90, 0), seg=30, ring=6)


def dad_ball(k):
    import mini_kit2
    basketball(k, writing="DAD")
    mini_kit2._wrapped(k, "DAD", 0.62, 0.3, "#ffffff", r=0.75)


def _clock(k, text, col, on=True):
    for sx in (-1, 1):
        k.cyl(0.55, 18, (sx * 7.5, -0.4, 9), "#374151", sides=16)
        k.cyl(1.2, 0.8, (sx * 7.5, -0.4, 0.4), "#1f2937", sides=16)
    k.box((22, 1.6, 10.4), (0, 0, 22.0), "#ffc928", bevel=0.35)
    k.box((20.6, 1.7, 9.0), (0, 0.08, 22.0), "#0b0b12", bevel=0.2)
    _write(k, text, (0, 1.02, 22.0), 7.4, col, emit=2.2 if on else 0.0)
    for i in range(11):                                                       # bulbs round the frame
        for z in (17.15, 26.85):
            k.sphere(0.36, (-10 + 2 * i, 0.9, z), "#fff3b0" if on else "#6b7280", emit=2.4 if on else 0.0)


def shot_clock(k):
    _clock(k, "24:00", "#ff2b2b")


def shot_clock_off(k):
    _clock(k, "--:--", "#3f1218", on=False)


def shot_clock_zero(k):
    _clock(k, "00:00", "#ff2b2b")


def _sole(k, dz, col, grow=0.0, rough=1.0):
    for i, (y, rx, ry) in enumerate(((3.4, 2.9, 3.6), (0.4, 2.3, 4.2), (-4.2, 2.3, 2.9))):
        c = k.cyl(1.0, 0.03, (0, y, dz + 0.004 * i), col, sides=44, bevel=0, rough=rough)
        c.scale = (rx + grow, ry + grow, 1)


def moon_footprint(k):
    """Pressed into the dust: a pale rim, a dark floor, tread bars."""
    _sole(k, 0.03, "#c9ccd8", 0.55)
    _sole(k, 0.06, "#4a4d5e")
    for i in range(7):
        y = 5.9 - i * 1.0
        w = 2 * 2.7 * math.sqrt(max(0.05, 1 - ((y - 3.0) / 4.3) ** 2))
        k.box((w * 0.86, 0.42, 0.06), (0, y, 0.09), "#7f8397", bevel=0, rough=1.0)
    for i in range(4):
        y = -2.6 - i * 1.0
        w = 2 * 2.2 * math.sqrt(max(0.05, 1 - ((y + 4.2) / 2.9) ** 2))
        k.box((w * 0.84, 0.42, 0.06), (0, y, 0.09), "#7f8397", bevel=0, rough=1.0)
    rng = random.Random(4)
    for i in range(34):                                                       # clods pushed up round the edge
        a = 2 * math.pi * i / 34
        k.sphere(rng.uniform(0.22, 0.5), (3.35 * math.cos(a), 7.6 * math.sin(a) - 0.1, 0.08), "#b9bccb", scale=(1, 1, 0.6), rough=1.0)


def giant_legs(k):
    red, white, skin = "#e11d2e", "#ffffff", "#f0b98d"
    for sx in (-1, 1):
        x = sx * 3.3
        k.box((4.0, 8.6, 1.1), (x, 0.7, 0.55), white, bevel=0.45, rough=0.5)              # sole
        k.sphere(2.0, (x, 3.4, 1.5), white, scale=(0.98, 0.95, 0.85), rough=0.45)         # toe cap
        k.box((3.7, 6.2, 2.6), (x, -0.6, 2.2), red, bevel=0.8, rough=0.45)
        k.box((3.5, 3.6, 4.6), (x, -1.7, 3.9), red, bevel=0.8, rough=0.45)
        for i in range(4):                                                                  # laces
            k.cyl(0.17, 2.3, (x, 2.35 - i * 0.62, 3.2 + i * 0.62), white, rot=(0, 90, 0), sides=8, bevel=0)
        k.cyl(0.95, 0.12, (x + sx * 1.78, -1.7, 4.6), white, rot=(0, 90, 0), sides=24, bevel=0)
        k.cyl(1.5, 6.4, (x, -1.7, 8.6), white, sides=28, rough=0.9)                        # sock with stripes
        for z in (10.1, 10.9):
            k.cyl(1.54, 0.4, (x, -1.7, z), red, sides=28, bevel=0, rough=0.9)
        k.cyl(1.42, 44, (x, -1.7, 32.5), skin, sides=28, rough=0.7)


# ------------------------------------------------------------------ sets

def hoop(k, x, y, s=1.0, board="#ffffff", ring="#ff4d2e", net=True):
    """Post, backboard and rim (rim 10 * s high), facing +y."""
    k.cyl(0.32 * s, 11.5 * s, (x, y - 2.0 * s, 5.75 * s), "#334155", sides=14)
    k.box((0.3 * s, 2.2 * s, 0.3 * s), (x, y - 1.0 * s, 11.0 * s), "#334155")
    k.box((7.0 * s, 0.3 * s, 4.6 * s), (x, y, 11.8 * s), board, bevel=0.06)
    for (w, h, dx, dz) in ((2.7, 0.24, 0, 0.0), (2.7, 0.24, 0, 1.9), (0.24, 2.1, -1.24, 0.95), (0.24, 2.1, 1.24, 0.95)):
        k.box((w * s, 0.06 * s, h * s), (x + dx * s, y + 0.19 * s, (10.6 + dz) * s), "#e11d2e", bevel=0)
    k.box((1.0 * s, 0.7 * s, 0.35 * s), (x, y + 0.4 * s, 10.0 * s), ring)
    k.torus(1.25 * s, 0.13 * s, (x, y + 1.9 * s, 10.0 * s), ring, seg=32)
    if net:
        for i in range(12):
            a = 2 * math.pi * i / 12
            k.cyl(0.05 * s, 1.75 * s, (x + 1.02 * s * math.cos(a), y + 1.9 * s + 1.02 * s * math.sin(a), 9.1 * s), "#ffffff",
                  rot=(14 * math.sin(a), -14 * math.cos(a), 0), sides=6, bevel=0)
        k.torus(0.82 * s, 0.05 * s, (x, y + 1.9 * s, 8.25 * s), "#ffffff", seg=20, ring=6)


def hoop_town(rng):
    """The town where everybody bounces: a street that is a court, a hoop at every house."""
    G.lot(rng)
    B = Batch("ht_court")
    S.plane("ht_edge", -30, -20, 30, 70, 0.045, mat("ht_blue", "#2f6df0", 0.75))
    S.plane("ht_floor", -26, -18, 26, 70, 0.055, S._noise_mat("ht_floor", "#ee8a45", "#e47c36", scale=20.0, rough=0.8, bump=0.05))
    S.plane("ht_key", -6, -18, 6, -3, 0.062, mat("ht_key", "#2f6df0", 0.75))
    w = mat("ht_line", "#ffffff", 0.7)
    for (x, y, a, b) in ((0, -18, 52, 0.35), (-26, 26, 0.35, 88), (26, 26, 0.35, 88), (-6, -10.5, 0.3, 15), (6, -10.5, 0.3, 15), (0, -3, 12, 0.3)):
        B.box((x, y, 0.07), (a, b, 0.02), w)
    for i in range(24):                                                       # the free throw circle
        a = math.pi * i / 23
        B.box((5.0 * math.cos(a), -3 + 5.0 * math.sin(a), 0.07), (0.75, 0.3, 0.02), w, math.degrees(a) + 90)
    B.build()
    k = _lib().Kit("ht_hoops")
    hoop(k, 0, -17, 1.0)
    cols = ("#ffe14d", "#ff9db5", "#8fdcff", "#a3e635")
    for i, x in enumerate((-50, -30, 30, 50)):
        hoop(k, x, -37 - 5 * (i % 2), 1.0, board=cols[i], net=False)
    for x in (-22.5, 22.5):                                                   # benches
        k.box((6.5, 1.5, 0.35), (x, -20.5, 1.7), "#facc15", bevel=0.08)
        for sx in (-1, 1):
            k.box((0.4, 1.3, 1.6), (x + sx * 2.6, -20.5, 0.8), "#334155")


def moon(rng):
    dust = S._noise_mat("mn_dust", "#a9acbd", "#9497aa", scale=16.0, rough=1.0, speck="#7c7f93", bump=0.25)
    S.plane("mn_floor", -900, -900, 900, 900, 0.0, dust)
    k = _lib().Kit("mn_craters")
    for (x, y, r) in ((-15, -13, 4.6), (13, -17, 5.6), (-4, -30, 8.5), (30, -28, 8), (-34, -34, 11), (18, 5, 2.6), (-19, 3, 3.2), (52, -52, 14), (-66, -62, 17)):
        k.cyl(r, 0.04, (x, y, 0.03), "#6c6f84", sides=44, bevel=0, rough=1.0)
        k.cyl(r * 0.72, 0.04, (x, y, 0.05), "#5b5e73", sides=40, bevel=0, rough=1.0)
        t = k.torus(r, 0.13 * r + 0.15, (x, y, 0.0), "#bfc2d2", seg=44, rough=1.0)
        t.scale = (1, 1, 0.75)
    for i in range(40):
        a, q = rng.uniform(0, 6.283), rng.uniform(9, 60)
        x, y = q * math.cos(a), q * math.sin(a) - 14
        if y < 6 and not (abs(x) < 9 and y > -9):
            s_ = rng.uniform(0.25, 1.1)
            k.sphere(s_, (x, y, s_ * 0.25), "#8b8ea2", scale=(1.2, 1, 0.8), rough=1.0)
    hill = mat("mn_hill", "#8d90a4", 1.0)
    for (x, y, a, b, h) in ((-95, -150, 70, 26, 15), (70, -165, 85, 28, 19), (-10, -200, 90, 25, 13), (170, -130, 60, 30, 24), (-180, -120, 60, 30, 22)):
        _big_ball("mn_hill", (x, y, -2), 1.0, hill, (a, b, h))
    # the Earth, with its lit side toward us
    E = (-34, -300, 88)
    sea = mat("mn_sea", "#2f7ff5", 0.5, 0.75)
    _big_ball("earth", E, 40, sea)
    _big_ball("earth_air", (E[0], E[1] - 6, E[2]), 42.6, S.emit_mat("mn_air", "#7cc4ff", 0.9))
    lands = ((0.05, 0.55, 15, 9, 20), (-0.45, 0.18, 13, 15, -25), (-0.28, -0.42, 9, 14, 12), (0.45, 0.05, 12, 17, 10), (0.62, -0.42, 9, 6, -20), (0.1, -0.78, 15, 5, 0), (-0.75, 0.5, 7, 9, 30))
    green, white = mat("mn_land", "#46c25a", 0.7, 0.6), S.emit_mat("mn_cloud", "#ffffff", 1.0)
    def patch(u, v, a, b, rot, m, lift):  # noqa: E306
        d = math.sqrt(max(0.02, 1 - u * u - v * v))
        o = _big_ball("patch", (E[0] + 40 * u * lift, E[1] + 40 * d * lift, E[2] + 40 * v * lift), 1.0, m, (a, 1.2, b))
        yaw, pit = math.atan2(-u, d), math.asin(max(-1, min(1, v)))
        o.rotation_mode = "ZXY"
        o.rotation_euler = (pit, math.radians(rot), yaw)
    for q in lands:
        patch(*q, green, 0.985)
    for (u, v, a, b, r) in ((-0.1, 0.3, 14, 2.4, 12), (0.4, 0.62, 11, 2.2, -14), (-0.55, -0.12, 12, 2.4, 8), (0.25, -0.25, 15, 2.6, 10), (-0.1, -0.62, 12, 2.2, -8)):
        patch(u, v, a, b, r, white, 1.02)
    star = S.emit_mat("mn_star", "#ffffff", 2.5)
    st = Batch("mn_stars")
    for i in range(150):
        x, z = rng.uniform(-260, 260), rng.uniform(26, 300)
        q = rng.choice((0.45, 0.6, 0.9))
        if math.hypot(x - E[0] * 1.2, z - E[2] * 1.2) > 52:
            st.box((x, -360, z), (q, q, q), star, 0)
    st.build(shadows=False)
    h = _lib().Kit("mn_hoop")                                                 # somebody very big plays here
    hoop(h, 0, 0, 5.0, board="#d7dae6", ring="#b8492f", net=False)
    h.root.location = (42, -150, -2)
    h.root.rotation_euler = (math.radians(-5), math.radians(7), 0)


PROPS = {f.__name__: f for f in (basketball, dad_ball, shot_clock, shot_clock_off, shot_clock_zero, moon_footprint, giant_legs)}
