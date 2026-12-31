"""True stories kit check: one still per frame. PART=bed|people|things
    PART=bed python bounce/run.py bounce/scenes/truetest.py --fps 24 --sheet-only --out <folder>
"""
import math, os, sys
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(B, "core"), os.path.join(B, "moves"), os.path.join(B, "camera")]
import anim, shots as C  # noqa

PART = os.environ.get("PART", "bed")
F = 1 / 24


def lib(S, prop, pos, yaw=0, sc=1.0, pitch=0.0):
    S.props.append(dict(kind="lib", prop=prop, name=prop, pos=pos, yaw=yaw, scale=sc, path=[(0.0, pos[0], pos[1], yaw, pos[2], pitch, sc)]))


def bed(S, x, y, pitch, eyes="bed_eyes"):
    lib(S, "bed_low", (x, y, 0))
    lib(S, "bed_lid", (x, y - 3.9, 2.55), pitch=pitch)
    a = math.radians(pitch)
    lib(S, eyes, (x, y - 3.9 + 7.0 * math.cos(a) - 1.1 * math.sin(a), 2.55 + 7.0 * math.sin(a) + 1.1 * math.cos(a)))


def box(x, y, z, w, d, h):
    return dict(pos=(x, y, z), size=(w, d, h))


def row(S, names, y=0.0, gap=3.6):
    for i, n in enumerate(names):
        S.actor(n + str(i), avatar=n, x=(len(names) / 2 - 0.5 - i) * gap, y=y, yaw=180 if i > 1 else 0)


def build():
    S = anim.Scene("truetest_" + PART, duration=3 * F, set_name="race_road")
    if PART == "bed":
        bed(S, 4.2, -4, 62), bed(S, -4.2, -4, 6, "bed_eyes_sleep")
        lib(S, "leg_red", (-4.9, 0.2, 2.9)); lib(S, "leg_red", (-3.5, 0.2, 2.9))
        S.actor("champ", avatar="champ", x=4.2, y=-2.6, yaw=0).face(0.0, "scream")
        shots = ((box(0, -4, 0, 16, 9, 12), 0.62, "ground", 0), (box(4.2, -3, 0, 7, 7, 10), 0.6, "chest", 0), (box(-4.2, -3, 0, 7, 7, 6), 0.6, "chest", 20))
    elif PART == "people":
        row(S, ["champ", "farmer", "champ", "farmer"])
        shots = ((box(0, 0, 0, 14, 3, 6), 0.6, "chest", 0), (box(1.8, 0, 2.5, 3, 3, 3), 0.6, "chest", 0), (box(5.4, 0, 2.5, 3, 3, 3), 0.6, "chest", 0))
    else:
        lib(S, "race_finish", (0, -14, 0)); lib(S, "tape", (0, -13, 3)); lib(S, "alarm_clock", (4.5, 0, 0)); lib(S, "potato_sack", (1.2, 0, 0)); lib(S, "money_bag", (-2.0, 0, 0)); lib(S, "night_table", (-5, 0, 0)); lib(S, "straw_hat", (-5, 0, 2.7))
        lib(S, "true_board", (0, 30, 0))
        shots = ((box(0, 0, 0, 13, 3, 5), 0.6, "chest", 0), (box(0, -14, 0, 19, 3, 13), 0.62, "ground", 0), (box(0, 30, 0, 14, 2, 12), 0.6, "chest", 0))
    for k, (on, sz, h, az) in enumerate(shots):
        C.shot(S, k * F, on, size=sz, height=h, az=az, move="hold")
    return S
