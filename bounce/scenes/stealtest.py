"""Check of the "Steal" parts: one still per frame. PART=people|feet|balls
    PART=feet python bounce/run.py bounce/scenes/stealtest.py --fps 24 --sheet-only --out <folder>
"""
import os, sys
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(B, "core"), os.path.join(B, "moves"), os.path.join(B, "camera"), os.path.join(B, "scenes")]
import anim, shots as C  # noqa
from hoopstest import lib, box  # noqa

PART = os.environ.get("PART", "people")
F = 1 / 24


def build():
    S = anim.Scene("stealtest_" + PART, duration=3 * F, set_name="hoop_town")
    a, b, c = [S.actor(n, avatar=n, x=x, y=0, yaw=0) for n, x in (("zeke_new", 4.2), ("zeke_moon", 0), ("thief_zeke", -4.2))]
    if PART == "people":
        lib(S, "clock_0100", (0, -30, 0))
        shots = (([a, b, c], "medium", "chest", 0), (b, "close", "chest", 0), (box(0, -14, 0, 26, 30, 29), 0.62, "ground", 0))
    elif PART == "feet":
        shots = ((box(4.2, 0, -0.3, 3.4, 2, 2.4), 0.6, "chest", 0), (box(0, 0, -0.3, 3.4, 2, 2.4), 0.6, "chest", 0), (box(2.1, 0, -0.2, 7.4, 2, 3.0), 0.6, "chest", 0))
    else:
        for i, n in enumerate(("zeke_ball", "peel_ball", "peel_ball2")):
            lib(S, n, (4.2 - 4.2 * i, 3.0, 1.2), 0, 1.5)
        shots = tuple((box(4.2 - 4.2 * i, 3.0, 0, 3.4, 2, 2.6), 0.6, "chest", 0) for i in range(3))
    for k, (on, sz, h, az) in enumerate(shots):
        C.shot(S, k * F, on, size=sz, height=h, az=az, move="hold")
    return S
