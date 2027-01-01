"""One Dart kit check: PART=hall|arch|score|home|shops
    PART=hall python bounce/run.py bounce/scenes/littlertest.py --fps 24 --sheet-only --out <folder>
"""
import os, sys
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(B, "core"), os.path.join(B, "moves"), os.path.join(B, "camera"), os.path.join(B, "scenes")]
import anim, shots as C  # noqa
from boxtest import lib, box, row  # noqa

PART, F = os.environ.get("PART", "hall"), 1 / 24
SET = dict(hall="dart_hall", arch="dart_hall", score="dart_hall", home="lei_lounge", shops="town_lot")


def build():
    S = anim.Scene("littlertest_" + PART, duration=4 * F, set_name=SET[PART])
    if PART == "hall":
        lib(S, "dart_wall", (-9, -3, 0), -62); lib(S, "dart", (2, 3, 5.5), -82, 2.0)
        q = [S.actor("luke", avatar="luke", x=4.5, y=-2, yaw=50)]
        shots = ((box(-1.5, -2, 0, 20, 8, 15), 0.62, "chest", 0), (box(-9, -3, 2.5, 7, 3, 7), 0.6, "chest", -62), (q, "medium", "chest", 0), (box(2, 3, 4, 5, 3, 4), 0.6, "chest", 0))
    elif PART == "arch":
        lib(S, "dart_arch", (0, -9, 0)); lib(S, "fans_180", (9, 0, 0)); lib(S, "flames", (-6, -5, 0)); lib(S, "luke_board", (-16, -7, 3.4))
        q = [S.actor("luke", avatar="luke", x=0, y=-2, yaw=0)]
        shots = ((box(0, -6, 0, 16, 8, 16), 0.62, "chest", 0), (q, "close", "chest", 0), (box(9, 0, 0, 13, 5, 8), 0.6, "chest", 0), (box(-16, -7, 0, 14, 2, 16), 0.65, "ground", 0))
    elif PART == "score":
        for i, n in enumerate(("score_42", "score_47", "score_73")):
            lib(S, n, (12 - 12 * i, -6, 0))
        q = row(S, ["luke", "dart_rival", "dart_vet", "dart_pro", "racket_girl"], gap=3)
        shots = ((box(0, -6, 0, 34, 2, 12), 0.6, "chest", 0), (q[:3], "medium", "chest", 0), (q[2:], "medium", "chest", 0), (box(12, -6, 0, 10, 2, 12), 0.6, "ground", 0))
    elif PART == "home":
        lib(S, "toy_stand", (-3.4, 0, 0), -50); lib(S, "home_board", (-9, 2, 0), -55); lib(S, "toy_board", (6, 2, 0.6)); lib(S, "kebab_big", (2, 5, 0)); lib(S, "home_suitcase", (9.5, 1, 0))
        q = [S.actor("luke_baby", avatar="luke_baby", x=2, y=0.5, yaw=40), S.actor("luke_six", avatar="luke_six", x=-5, y=5, yaw=0)]
        shots = ((box(-0.5, 0, 0, 10, 4, 7), 0.62, "chest", 0), (box(-9, 2, 1, 6, 3, 7), 0.6, "chest", -55), (box(6, 2, 0, 9, 3, 6), 0.6, "chest", 0), (box(2, 5, 0, 3, 3, 4.4), 0.6, "chest", 0))
    else:
        lib(S, "pound_shop", (0, -8, 0)); lib(S, "kebab_shop", (22, -8, 0)); lib(S, "home_ticket", (-14, 0, 5))
        q = row(S, ["luke_baby"], y=1)
        shots = ((box(0, -7, 0, 17, 5, 12), 0.62, "chest", 0), (box(22, -7, 0, 17, 5, 12), 0.62, "chest", 0), (box(-14, 0, 3, 9, 2, 4.4), 0.6, "chest", 0), (q, "medium", "chest", 0))
    for k, (on, sz, h, az) in enumerate(shots):
        C.shot(S, k * F, on, size=sz, height=h, az=az, move="hold", world_az=True)
    return S
