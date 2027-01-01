"""Check of the "Flight Home" parts: one still per frame. PART=court|outer|exam|change|things|gate
    PART=court python bounce/run.py bounce/scenes/flighttest.py --fps 24 --sheet-only --out <folder>
"""
import os, sys
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(B, "core"), os.path.join(B, "moves"), os.path.join(B, "camera"), os.path.join(B, "scenes")]
import anim, shots as C  # noqa
from boxtest import lib, box, row  # noqa

PART = os.environ.get("PART", "court")
F = 1 / 24
SET = dict(court="big_court", outer="outer_court", exam="exam_hall", change="change_room", things="outer_court", gate="outer_court")


def build():
    S = anim.Scene("flighttest_" + PART, duration=3 * F, set_name=SET[PART])
    if PART == "court":
        q = row(S, ["emma", "emma_cut", "emma_band", "medal_ace", "rival"])
        lib(S, "rule_screen", (0, -9, 0))
        shots = ((q, "wide", "chest", 0), (q[:3], "medium", "chest", 0), (q[3:], "medium", "chest", 0))
    elif PART == "outer":
        q = row(S, ["emma"])
        lib(S, "big_plane", (0, -40, 30))
        shots = ((box(0, -1, 0, 16, 5, 9), 0.6, "ground", 0), (box(0, -20, 0, 26, 5, 40), 0.7, "ground", 0), (q, "close", "chest", 0))
    elif PART == "exam":
        q = row(S, ["emma_exam"])
        lib(S, "exam_desk", (0, 4, 0))
        shots = ((box(0, 0, 0, 14, 5, 13), 0.6, "chest", 0), (q, "medium", "chest", 0), (box(0, 3, 0, 6, 5, 5), 0.6, "chest", 25))
    elif PART == "change":
        q = row(S, ["emma"])
        lib(S, "kit_bag", (4, 0, 0)); lib(S, "ear_case", (-3, 1, 0)); lib(S, "earphones", (-6, 1, 0))
        shots = ((box(0, 0, 0, 14, 5, 11), 0.6, "chest", 0), (box(4, 0, 0, 6, 2, 3), 0.6, "chest", 0), (box(-4.5, 1, 0, 6, 2, 3), 0.6, "chest", 0))
    elif PART == "gate":
        lib(S, "entry_gate", (0, -6, 0)); lib(S, "gate_door", (-4.9, -6, 0)); lib(S, "gate_door", (4.9, -6, 0), 180); lib(S, "tick", (3.6, -4.8, 9.6))
        shots = ((box(0, -6, 0, 15, 3, 13), 0.6, "chest", 0),) * 2
    else:
        lib(S, "suitcase", (4, 0, 0)); lib(S, "flight_ticket", (-2, 0, 1)); lib(S, "score_53", (30, 0, 0)); lib(S, "sets_screen", (60, 0, 0))
        shots = ((box(1, 0, 0, 11, 2, 7), 0.6, "chest", 0), (box(30, 0, 6, 11, 2, 8), 0.6, "chest", 0), (box(60, 0, 6, 11, 2, 8), 0.6, "chest", 0))
    for k, (on, sz, h, az) in enumerate(shots):
        C.shot(S, k * F, on, size=sz, height=h, az=az, move="hold")
    return S
