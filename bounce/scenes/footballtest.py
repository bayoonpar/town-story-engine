"""Football check: one still per frame. PART=pitch|empty|garden|lost|gate|white|props|props2
    PART=pitch python bounce/run.py bounce/scenes/footballtest.py --fps 24 --res 270x480 --sheet-only --quality preview --out <folder>
"""
import os, sys
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(B, "core"), os.path.join(B, "moves"), os.path.join(B, "camera")]
import anim, shots as C, act as A, propinfo  # noqa

PART = os.environ.get("PART", "pitch")
F = 1 / 24


def lib(S, prop, pos, yaw=0, sc=1.0):
    S.props.append(dict(kind="lib", prop=prop, name=prop, pos=pos, yaw=yaw, scale=sc, size=propinfo.size(prop)))


def cat(S, pos, style):
    S.props.append(dict(kind="turkey", pos=(pos[0], pos[1], 0.0), yaw=pos[2], scale=0.9, style=style, vis=[[0.0, True]],
                        path=[(0.0, pos[0], pos[1], pos[2], 0.0, 0.0), (9.0, pos[0], pos[1], pos[2], 0.0, 0.0)]))


def build():
    S = anim.Scene("footballtest_" + PART, duration=4 * F, set_name="foot_pitch" if PART == "props" else "foot_gate" if PART == "props2" else "foot_" + PART)
    b = S.actor("benny", avatar="benny", x=1.8, y=0.0, yaw=0)
    r = S.actor("ref", avatar="referee", x=-2.0, y=-0.5, yaw=0)
    A.pose(r, 0.0, {"rarm.swing": 168, "rarm.raise": -6}, face="smug")
    r.held = [["red_card", 0.0, 9.0]]
    if PART == "props2":
        for sx in (-1, 1):
            lib(S, "gate_leaf", (sx * 4.4, -22, 0), 0 if sx < 0 else 180)
        for p, x, y, z in (("gate_frame", 0, -22, 0), ("ball_dave", 6, 0, 0.8), ("ball_nan", 8.5, 0, 0.8), ("ball_nan_joy", 11, 0, 0.8), ("football", 13.5, 0, 0.8),
                           ("offside_chart", -10, -2, 0), ("paint_roller", -15.5, 0, 0), ("pit", -21, 0, 0), ("goal_net", 24, -4, 0), ("brick_wall", 38, -4, 0), ("chalk_line", 0, -12, 0)):
            lib(S, p, (x, y, z))
        C.shot(S, 0, dict(pos=(0, -22, 0), size=(14, 2, 14)), size=0.5, height="chest", az=0, move="hold")
        C.shot(S, 1 * F, dict(pos=(9.7, 0, 0), size=(9.5, 2, 2)), size=0.2, height="chest", az=0, move="hold")
        C.shot(S, 2 * F, dict(pos=(-15, 0, 0), size=(18, 2, 7)), size=0.25, height="chest", az=0, move="hold")
        C.shot(S, 3 * F, dict(pos=(30, -4, 0), size=(27, 2, 11)), size=0.25, height="chest", az=0, move="hold")
        return S
    if PART == "props":
        r.held = [["yellow_card", 0.0, 9.0]]
        b.held = [["gold_whistle", 0.0, 9.0]]
        A.pose(b, 0.0, {"rarm.swing": 88})
        lib(S, "giant_red_card", (0, -5, 0))
        for i, st in enumerate(("cat", "cat:mad", "cat:sing")):
            cat(S, (6.5 + i * 4, -1, 0), st)
        lib(S, "nan_scarf", (-8, 0, 0))
        lib(S, "ref_hat", (-13, 0, 0))
        lib(S, "red_puff", (-19, 0, 0))
        lib(S, "music_note", (-13, 0, 3))
        lib(S, "cobweb", (-8, 0, 2))
        C.shot(S, 0, [b, r], size="medium", height="chest", az=0, move="hold")
        C.shot(S, 1 * F, dict(pos=(10.5, -1, 0), size=(9, 2, 4)), size=0.3, height="chest", az=0, move="hold")
        C.shot(S, 2 * F, dict(pos=(-14, 0, 0), size=(17, 2, 5)), size=0.2, height="chest", az=0, move="hold")
        C.shot(S, 3 * F, b, size="close", height="chest", az=25, move="hold")
        return S
    C.shot(S, 0, [b, r], size="medium", height="chest", az=0, move="hold")
    C.shot(S, 1 * F, dict(pos=(0, -8, 0), size=(14, 4, 14)), size=0.5, height="ground", az=0, move="hold")
    if PART in ("pitch", "empty"):
        C.shot(S, 2 * F, dict(pos=(17, -23, 0), size=(9, 2, 6)), size=0.4, height="chest", az=0, move="hold")
    else:
        C.shot(S, 2 * F, dict(pos=(0, -10, 0), size=(26, 4, 20)), size=0.4, height="high", az=0, move="hold")
    C.shot(S, 3 * F, [b, r], size="wide", height="chest", az=35, move="hold")
    return S
