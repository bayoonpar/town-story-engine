"""Leicester kit check: one still per picture. PART=pitch|snow|lounge|rink|town
    PART=pitch python bounce/run.py bounce/scenes/leicestertest.py --fps 24 --sheet-only --out <folder>
"""
import os, sys
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(B, "core"), os.path.join(B, "moves"), os.path.join(B, "camera"), os.path.join(B, "scenes")]
import anim, shots as C  # noqa
from boxtest import lib, box, row  # noqa

PART, F = os.environ.get("PART", "pitch"), 1 / 24
SET = dict(pitch="lei_pitch", snow="lei_snow", lounge="lei_lounge", rink="lei_rink", town="town_lot")


def build():
    S = anim.Scene("leicestertest_" + PART, duration=4 * F, set_name=SET[PART])
    if PART == "pitch":
        lib(S, "giant_leg", (3, 0, 0)); lib(S, "odds_board", (0, -14, 0)); lib(S, "team_shoe", (-6, 2, 0)); lib(S, "trophy", (-3, 3, 0)); lib(S, "big_pizza", (6, 5, 2.5), 0, 1.0, 60)
        q = row(S, ["benny", "pia", "bo"], y=4, gap=2.4)
        shots = ((box(0, -8, 0, 17, 14, 13), 0.62, "chest", 0), (box(-6, 2, 0, 8, 4, 4), 0.6, "chest", 0), (q, "medium", "chest", 0), (box(3, 0, 0, 7, 4, 8), 0.6, "ground", 0))
    elif PART == "snow":
        lib(S, "league_low", (3.5, -6, 0)); lib(S, "league_top", (-7, -6, 0)); lib(S, "xmas_tree", (10, -8, 0)); lib(S, "snowfall", (0, 0, 0)); q = row(S, ["bo"], y=1)
        shots = ((box(0, -6, 0, 14, 4, 12), 0.6, "chest", 0), (box(3.5, -6, 0, 10, 4, 12), 0.6, "chest", 0), (box(10, -8, 0, 7, 6, 9), 0.6, "chest", 0), (q, "close", "chest", 0))
    elif PART == "lounge":
        lib(S, "tv_20", (-9.6, -0.6, 0), -60)
        q = [S.actor("danny", avatar="danny", x=4, y=-1, yaw=0), S.actor("benny", avatar="benny", x=0, y=0, yaw=0)]
        shots = ((box(-1, -4, 0, 17, 9, 11), 0.62, "chest", 0), (box(-9.6, -0.6, 1.5, 9, 3, 6), 0.6, "chest", -60), (box(-9.6, -0.6, 1.5, 9, 3, 6), 0.6, "chest", 60), (q, "medium", "chest", 0))
    elif PART == "rink":
        q = row(S, ["skate_last", "skate_1", "skate_2", "skate_3", "skate_4"], gap=3)
        q[0].channel if False else None
        lib(S, "gold_medal", (-9, -6, 0)); lib(S, "reveal_board", (12, -9, 0))
        shots = ((q, "wide", "chest", 0), (q[0], "medium", "chest", 0), (box(-9, -5, 0, 9, 5, 9), 0.6, "chest", 0), (box(12, -9, 0, 14, 2, 13), 0.6, "chest", 0))
    else:
        lib(S, "team_house", (0, -14, 0)); lib(S, "team_house_roof", (0, -14, 7.4)); q = row(S, ["mia", "kai"], y=2)
        shots = ((box(0, -12, 0, 23, 14, 16), 0.62, "chest", 0), (box(0, -12, 0, 23, 14, 9), 0.6, "high", 25), (box(0, -12, 0, 30, 14, 34), 0.7, "ground", 0), (q, "wide", "chest", 0))
    for k, (on, sz, h, az) in enumerate(shots):
        C.shot(S, k * F, on, size=sz, height=h, az=az, move="hold", world_az=True)
    return S
