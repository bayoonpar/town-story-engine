"""Check of the "Napkin" parts: one still per frame. PART=cup|ground|cafe|ocean|auction|things
    PART=cup python bounce/run.py bounce/scenes/napkintest.py --fps 24 --sheet-only --out <folder>
"""
import os, sys
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(B, "core"), os.path.join(B, "moves"), os.path.join(B, "camera"), os.path.join(B, "scenes")]
import anim, shots as C  # noqa
from boxtest import lib, box, row  # noqa

PART = os.environ.get("PART", "cup")
F = 1 / 24
SET = dict(cup="cup_stadium", ground="trial_ground", cafe="cafe", ocean="ocean", auction="auction_room", things="trial_ground")


def build():
    S = anim.Scene("napkintest_" + PART, duration=3 * F, set_name=SET[PART])
    if PART == "cup":
        q = row(S, ["ten_sky", "ten_club", "sky_9", "sky_11", "final_yel"])
        lib(S, "goal_net", (40, 3, 0), 180); lib(S, "goal_net", (-36, 0, 0), -90)
        shots = ((q[:3], "medium", "chest", 0), (box(40, 0, 0, 13, 5, 10), 0.6, "chest", 0), (box(-33, 0, 0, 10, 5, 9), 0.6, "chest", 0))
    elif PART == "ground":
        q = row(S, ["tiny_kid", "kid_orange", "boss_nap"])
        lib(S, "height_chart", (12, 0, 0)); lib(S, "world_cup", (17, 0, 0))
        shots = ((q, "medium", "chest", 0), (box(0, -10, 0, 20, 5, 20), 0.7, "chest", 0), (box(14, 0, 0, 9, 2, 8), 0.6, "chest", 0))
    elif PART == "cafe":
        q = row(S, ["boss_nap"])
        lib(S, "cafe_table", (0, 2.6, 0))
        shots = ((box(0, 0, 0, 12, 5, 11), 0.6, "chest", 0), (q, "close", "chest", 0), (box(0, 3, 0, 6, 5, 5), 0.6, "high", 0))
    elif PART == "ocean":
        lib(S, "big_plane", (0, -30, 14)); q = row(S, ["tiny_day"])
        shots = ((box(0, -30, 8, 26, 5, 20), 0.7, "high", 0), (box(0, -30, 8, 26, 5, 20), 0.7, "chest", 0), (q, "close", "chest", 0))
    elif PART == "auction":
        lib(S, "napkin_frame", (0, -6, 0.7)); lib(S, "gavel", (5, 0, 0)); lib(S, "gold_ball", (-5, 0, 0)); q = row(S, ["final_wht"])
        shots = ((box(0, -6, 0, 12, 5, 13), 0.7, "chest", 0), (box(5, 0, 0, 6, 2, 3), 0.6, "chest", 0), (box(-5, 0, 0, 4, 2, 5), 0.6, "chest", 0))
    else:
        for i, n in enumerate(("napkin_blank", "napkin_deal", "napkin_signed")):
            lib(S, n, (7 - i * 7, 0, 0))
        for i, n in enumerate(("med_bottle", "stop_watch", "big_pen")):
            lib(S, n, (45 - i * 5, 0, 0))
        lib(S, "rule_small", (-30, 0, 0)); lib(S, "calendar_dec", (-42, 0, 0))
        shots = ((box(0, 0, 0, 20, 2, 7), 0.7, "chest", 0), (box(40, 0, 0, 14, 2, 6), 0.7, "chest", 0), (box(-36, 0, 0, 22, 2, 14), 0.75, "chest", 0))
    for k, (on, sz, h, az) in enumerate(shots):
        C.shot(S, k * F, on, size=sz, height=h, az=az, move="hold")
    return S
