"""Boxing kit check: one still per frame. PART=ring|cast|shadows|flat|ice|things|kitchen
    PART=ring python bounce/run.py bounce/scenes/boxtest.py --fps 24 --sheet-only --out <folder>
"""
import os, sys
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(B, "core"), os.path.join(B, "moves"), os.path.join(B, "camera")]
import anim, shots as C  # noqa

PART = os.environ.get("PART", "ring")
F = 1 / 24


def lib(S, prop, pos, yaw=0, sc=1.0, pitch=0.0):
    S.props.append(dict(kind="lib", prop=prop, name=prop, pos=pos, yaw=yaw, scale=sc, path=[(0.0, pos[0], pos[1], yaw, pos[2], pitch, sc)]))


def box(x, y, z, w, d, h):
    return dict(pos=(x, y, z), size=(w, d, h))


def row(S, names, y=0.0, gap=3.6, face=None):
    out = []
    for i, n in enumerate(names):
        a = S.actor(n, avatar=n, x=(len(names) / 2 - 0.5 - i) * gap, y=y, yaw=0)
        if face:
            a.face(0.0, face[i % len(face)])
        out.append(a)
    return out


def build():
    S = anim.Scene("boxtest_" + PART, duration=3 * F, set_name="box_kitchen" if PART == "kitchen" else "town_lot" if PART in ("ice", "things") else "box_ring")
    if PART == "ring":
        q = row(S, ["milo_box", "jax_box"], gap=5)
        lib(S, "big_bell", (8.4, -9, 0), -12); lib(S, "ring_lamp", (0, 0, 0))
        shots = ((q, "medium", "chest", 0), (box(0, -6, 0, 24, 14, 24), 0.66, "ground", 0), (box(0, -3, 0, 16, 10, 8), 0.6, "high", 0))
    elif PART == "cast":
        q = row(S, ["milo_lace", "milo_box", "jax_box", "mayor_nohat"])
        shots = ((q, "wide", "chest", 0), (q[1], "close", "chest", 0), (box(q[0].value("root.x", 0), 1, 0, 3, 3, 3), 0.6, "chest", 0))
    elif PART == "shadows":
        q = row(S, ["milo_shadow", "jax_shadow", "mayor_shadow", "mom_shadow", "grandma_shadow"], face=("evil", "grin", "happy", "furious", "shock"))
        shots = ((q, "wide", "chest", 0), (q[:2], "medium", "chest", 0), (q[2:], "medium", "ground", 0))
    elif PART == "flat":
        lib(S, "flat_jax", (3.6, 2, 0)); lib(S, "flat_jax_up", (-3.6, 2, 0)); lib(S, "flat_mayor", (3.4, -5, 0)); lib(S, "flat_mom", (-3.4, -5, 0)); lib(S, "shade_milo_eyes", (0, -9, 0), 0, 1.0, -90)
        shots = ((box(0, 0, 0, 12, 7, 3), 0.6, "high", 0), (box(0, -5, 0, 13, 10, 8), 0.6, "chest", 0), (box(3.4, -8, 0, 6, 6, 1), 0.55, "high", 0))
    elif PART == "ice":
        lib(S, "ice_block", (4, 0, 0)); lib(S, "ice_long", (-4.4, 0, 0)); lib(S, "ice_shards", (0, -8, 0)); lib(S, "banana", (0, 3, 0))
        q = row(S, ["mom", "teacher"], gap=8)
        import sit as SI
        SI.sit(q[0], -0.9, seat=dict(h=0.0, box=False), scene=S, face="sad")
        import use as U
        U.lie(q[1], -2.0, -1.4, 0, 0, 90, face="sleep")
        shots = ((box(0, 0, 0, 14, 5, 6), 0.6, "chest", 0), (box(4, 0, 0, 6, 5, 5), 0.6, "ground", 0), (box(-4.4, 0, 0, 8, 5, 3), 0.6, "high", 0))
    elif PART == "things":
        lib(S, "shadow_hand", (0, -4, 3)); lib(S, "towel", (7, 0, 4)); lib(S, "clock_4", (-7, 0, 5)); lib(S, "bow", (7, 3, 1)); lib(S, "tiny_steps", (5, 4, 0)); lib(S, "bell_loose", (-7, 0, 0))
        q = row(S, ["milo_box"], y=-4); q[0].channel if False else None
        shots = ((box(0, 0, 0, 18, 8, 9), 0.6, "chest", 0), (box(0, -4, 0, 11, 10, 6), 0.6, "high", 0), (box(3, 3, 0, 10, 3, 3), 0.6, "high", 0))
    else:
        lib(S, "freezer_open", (3.4, -5.6, 0)); q = row(S, ["milo_lace"], y=0); lib(S, "tiny_steps", (3, 2, 0))
        shots = ((q, "medium", "chest", 0), (box(1.5, -4, 0, 13, 6, 12), 0.62, "ground", 0), (box(3.4, -5, 7, 6, 4, 4), 0.6, "chest", 0))
    for k, (on, sz, h, az) in enumerate(shots):
        C.shot(S, k * F, on, size=sz, height=h, az=az, move="hold")
    return S
