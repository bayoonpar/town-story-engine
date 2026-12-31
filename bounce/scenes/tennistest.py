"""Tennis check: one still per frame. PART=court|white|night|first|hill|cast|homes|small|big
    PART=court python bounce/run.py bounce/scenes/tennistest.py --fps 24 --res 270x480 --sheet-only --quality preview --out <folder>
"""
import os, sys
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(B, "core"), os.path.join(B, "moves"), os.path.join(B, "camera")]
import anim, shots as C, act as A, propinfo  # noqa

PART = os.environ.get("PART", "court")
F = 1 / 24
SETS = dict(court="tennis_court", white="tennis_white", night="tennis_moon", first="tennis_first", hill="tennis_hill", cast="tennis_court", homes="tennis_home",
            small="tennis_court", big="tennis_home")


def lib(S, prop, pos, yaw=0, sc=1.0):
    S.props.append(dict(kind="lib", prop=prop, name=prop, pos=pos, yaw=yaw, scale=sc, size=propinfo.size(prop)))


def shots(S, *boxes):
    for i, (x, y, z, w, h) in enumerate(boxes):
        C.shot(S, i * F, dict(pos=(x, y, z), size=(w, 2, h)), size=min(0.8, 0.56 * h / w), height="chest", az=0, move="hold")


def build():
    S = anim.Scene("tennistest_" + PART, duration=4 * F, set_name=SETS[PART])
    if PART == "cast":
        for i, n in enumerate(("specs", "specs_glasses", "double", "jax", "specs_kid", "jax_kid", "postman_bare", "specs_bath")):
            a = S.actor(n, avatar=n, x=-12.25 + 3.5 * i, y=0, yaw=0)
            a.held = [[("racket", "racket_jax")[n == "jax"], 0.0, 9.0]] if i in (1, 3) else []
            if i in (1, 3):
                A.pose(a, 0.0, {"rarm.swing": 100})
        shots(S, (-8.7, 0, 0, 8, 7), (-1.7, 0, 0, 8, 7), (5.3, 0, 0, 8, 7), (12.2, 0, 0, 5, 7))
    elif PART == "homes":
        lib(S, "house_walls", (0, 0, 0)); lib(S, "house_roof", (0, 0, 0)); lib(S, "bathtub", (0, 0, 0))
        lib(S, "house_mini", (24, -2, 0)); lib(S, "bakery", (44, 0, 0)); lib(S, "ice_van", (62, 0, 0))
        shots(S, (0, 0, 0, 15, 15), (24, 0, 0, 16, 16), (44, 0, 0, 11, 12), (62, 0, 0, 11, 13))
    elif PART == "big":
        for i, p in enumerate(("house_window", "house_door", "rule_book", "rule_page")):
            lib(S, p, (i * 22, 0, 0))
        lib(S, "door_slab", (20.1, 0.1, 0), 40)
        shots(S, (0, 0, 0, 12, 13), (22, 0, 0, 12, 13), (44, 0, 0, 9, 7), (66, 0, 0, 10, 10))
    elif PART == "small":
        for i, (p, z) in enumerate((("tennis_ball", 0.5), ("ace_ball", 1.5), ("tennis_basketball", 1), ("racket", 0.3), ("bread", 0), ("broccoli", 0), ("cloth", 0), ("moustache", 1),
                                    ("glasses", 0), ("coin_jar", 0), ("paint_bucket", 0), ("name_list", 0), ("big_cake", 0), ("cake_boom", 1), ("cream", 0), ("out_puff", 0), ("sun_big", 3))):
            lib(S, p, (i * 4.0 if i < 12 else 40 + (i - 11) * 9, 0, z))
        shots(S, (6, 0, 0, 16, 5), (22, 0, 0, 16, 5), (38, 0, 0, 16, 5), (67, 0, 0, 46, 9))
    else:
        b = S.actor("specs", avatar="specs", x=1.8, y=0.0, yaw=0)
        r = S.actor("jax", avatar="jax", x=-2.0, y=-0.5, yaw=0)
        r.held = [["racket_jax", 0.0, 9.0]]
        A.pose(r, 0.0, {"rarm.swing": 130})
        C.shot(S, 0, [b, r], size="medium", height="chest", az=0, move="hold")
        C.shot(S, 1 * F, dict(pos=(0, -8, 0), size=(16, 4, 14)), size=0.5, height="high", az=0, move="hold")
        C.shot(S, 2 * F, dict(pos=(4, -14, 0), size=(14, 2, 10)), size=0.4, height="chest", az=0, move="hold")
        C.shot(S, 3 * F, [b, r], size="wide", height="chest", az=35, move="hold")
    return S
