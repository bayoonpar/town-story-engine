"""Check of the 1913 golf parts: one still per frame. PART=cast|legs|boards|things
    PART=cast python bounce/run.py bounce/scenes/bagtest.py --fps 24 --sheet-only --out <folder>
"""
import os, sys
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(B, "core"), os.path.join(B, "moves"), os.path.join(B, "camera"), os.path.join(B, "scenes")]
import anim, shots as C  # noqa
from boxtest import lib, box, row  # noqa

PART = os.environ.get("PART", "cast")
F = 1 / 24


def build():
    S = anim.Scene("bagtest_" + PART, duration=3 * F, set_name="town_lot")
    if PART == "cast":
        q = row(S, ["harry", "ted", "francis", "eddie"])
        lib(S, "bag_back", (q[3].value("root.x", 0), 0, 0))
        shots = ((q, "wide", "chest", 0), (q[:2], "medium", "chest", 0), (q[2:], "medium", "chest", 0))
    elif PART == "legs":
        q = row(S, ["eddie"]); q[0].size = 0.5
        lib(S, "leg_harry", (3.6, -1, 0)); lib(S, "leg_ted", (-3.6, -1, 0)); lib(S, "bag_back", (0, 0, 0), 0, 0.5)
        shots = ((box(0, 0, 0, 9, 5, 9), 0.6, "ground", 0), (q[0], "medium", "chest", 0), (box(0, 0, 0, 14, 5, 24), 0.7, "ground", 0))
    elif PART == "boards":
        lib(S, "rule_board", (0, 0, 0)); lib(S, "score_board", (0, 200, 0)); lib(S, "low_board", (30, 0, 0))
        shots = ((box(0, 0, 0, 10, 2, 9), 0.6, "chest", 0), (box(0, 200, 0, 10, 2, 10), 0.6, "chest", 0), (box(30, 0, 0, 10, 2, 6), 0.5, "chest", 0))
    else:
        lib(S, "gold_cup", (5, 1, 0)); lib(S, "silver_cup", (1, 1, 0)); lib(S, "golf_bag", (-3, 1, 0)); lib(S, "green_slab", (0, -7, 0)); lib(S, "calendar_june", (30, 0, 0)); lib(S, "calendar_sept", (41, 0, 0))
        shots = ((box(1, 1, 0, 11, 2, 7), 0.6, "chest", 0), (box(0, -7, 0, 12, 6, 9), 0.6, "chest", 0), (box(35.5, 0, 0, 21, 2, 11), 0.6, "chest", 0))
    for k, (on, sz, h, az) in enumerate(shots):
        C.shot(S, k * F, on, size=sz, height=h, az=az, move="hold")
    return S
