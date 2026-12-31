"""Basketball kit check: one still per frame. PART=town|moon|props
    PART=moon python bounce/run.py bounce/scenes/hoopstest.py --fps 24 --sheet-only --out <folder>
"""
import os, sys
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(B, "core"), os.path.join(B, "moves"), os.path.join(B, "camera")]
import anim, shots as C  # noqa

PART = os.environ.get("PART", "town")
F = 1 / 24


def lib(S, prop, pos, yaw=0, sc=1.0):
    S.props.append(dict(kind="lib", prop=prop, name=prop, pos=pos, yaw=yaw, scale=sc))


def box(x, y, z, w, d, h):
    return dict(pos=(x, y, z), size=(w, d, h))


def build():
    S = anim.Scene("hoopstest_" + PART, duration=3 * F, set_name="hoop_town" if PART == "town" else "moon")
    z, d = S.actor("zeke", avatar="zeke", x=2.4, y=0, yaw=-8), S.actor("dad", avatar="zeke_dad", x=-2.0, y=-0.6, yaw=8)
    if PART == "town":
        lib(S, "shot_clock", (0, -30, 0)); lib(S, "dad_ball", (0.4, 2.0, 0.75)); lib(S, "basketball", (5.0, 0.4, 0.75))
        shots = (([z, d], "medium", "chest", 0), (box(0, -14, 0, 26, 30, 29), 0.62, "ground", 0), ([z, d], "wide", "high", 30))
    elif PART == "moon":
        shots = (([z, d], "medium", "chest", 0), ([z, d], "wide", "ground", 0), ([z, d], 0.2, "chest", 20))
    else:
        lib(S, "moon_footprint", (0, 5, 0)); lib(S, "giant_legs", (0, -7, 0))
        shots = ((box(0, 0, 0, 13, 16, 12), 0.6, "high", 20), (box(0, -3, 0, 12, 8, 15), 0.62, "ground", 0), ([z, d], "close", "chest", 0))
    for k, (on, sz, h, az) in enumerate(shots):
        C.shot(S, k * F, on, size=sz, height=h, az=az, move="hold")
    return S
