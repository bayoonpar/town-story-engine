"""Mini Golf Town check: one still per frame. PART=people|croc|nine|mouth|town|props|shrink
    PART=croc python bounce/run.py bounce/scenes/minitest.py --fps 24 --sheet-only --out <folder>
"""
import os, sys
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(B, "core"), os.path.join(B, "moves"), os.path.join(B, "camera")]
import anim, shots as C, act as A  # noqa

PART = os.environ.get("PART", "people")
F = 1 / 24


def croc(S, k, n, style, at=(0.0, -16.0, 0.0), sc=1.3):
    vis = [[0.0, k == 0]] + ([[k * F, True]] if k else []) + [[(k + n) * F, False]]
    S.props.append(dict(kind="turkey", pos=(at[0], at[1], 0.0), yaw=at[2], scale=sc, style=style, vis=vis,
                        path=[(0.0, at[0], at[1], at[2], 0.0, 0.0), (9.0, at[0], at[1], at[2], 0.0, 0.0)]))


def lib(S, prop, pos, yaw=0, sc=1.0):
    S.props.append(dict(kind="lib", prop=prop, name=prop, pos=pos, yaw=yaw, scale=sc))


def build():
    S = anim.Scene("minitest_" + PART, duration=4 * F, set_name=dict(mouth="croc_mouth", town="tiny_town").get(PART, "mini_nine"))
    o = S.actor("ollie", avatar="ollie", x=2.2, y=2.0, yaw=-8)
    o.size = 0.72
    if PART == "people":
        r = S.actor("ruby", avatar="ruby", x=-0.9, y=1.0, yaw=8)
        w = S.actor("king_putt", avatar="king_putt", x=-4.6, y=0.5, yaw=10)
        A.pose(o, 0.0, "neutral", face="happy")
        S.duration = 3 * F
        C.shot(S, 0, [o, r, w], size="group", height="chest", az=0, move="hold")
        C.shot(S, 1 * F, o, size="close", height="chest", az=-20, move="hold")
        C.shot(S, 2 * F, w, size="medium", height="chest", az=25, move="hold")
    elif PART == "croc":
        box = dict(pos=(0.0, -14.0, 0.0), size=(11.0, 12.0, 11.0))
        styles = ("croc:open", "croc:shut:mad", "croc:wide:laugh:notooth", "croc:half:sneeze")
        for k, st in enumerate(styles):
            croc(S, k, 1, st)
            C.shot(S, k * F, box, size="medium", height="chest", az=(0, 30, -25, 0)[k], move="hold")
    elif PART == "nine":
        croc(S, 0, 4, "croc:open")
        r = S.actor("ruby", avatar="ruby", x=-2.4, y=0.5, yaw=10)
        C.shot(S, 0, [o, r], size="wide", height="chest", az=0, move="hold")
        C.shot(S, 1 * F, [o, r], size="medium", height="ground", az=0, move="hold")
        C.shot(S, 2 * F, [o, r], size="wide", height="high", az=35, move="hold")
        C.shot(S, 3 * F, [o, r], size="wide", height="chest", az=-60, move="hold")
    elif PART == "mouth":
        o.size = 1.0
        o.ch["root.y"].default, o.ch["root.x"].default = -2.0, 0.5
        lib(S, "mouth_teeth", (0, -27.5, 11.0))
        lib(S, "croc_tooth", (5.2, -4.0, 0.0), 20)
        C.shot(S, 0, o, size="wide", height="chest", az=0, move="hold")
        C.shot(S, 1 * F, o, size="medium", height="ground", az=15, move="hold")
        C.shot(S, 2 * F, o, size="wide", height="high", az=-150, move="hold")
        C.shot(S, 3 * F, o, size="wide", height="chest", az=70, move="hold")
    elif PART == "town":
        o.size = 1.0
        w = S.actor("king_putt", avatar="king_putt", x=-3.2, y=0.0, yaw=10)
        C.shot(S, 0, [o, w], size="wide", height="chest", az=0, move="hold")
        C.shot(S, 1 * F, [o, w], size=0.14, height="chest", az=0, move="hold")
        C.shot(S, 2 * F, [o, w], size="wide", height="chest", az=40, move="hold")
        C.shot(S, 3 * F, [o, w], size="wide", height="high", az=-35, move="hold")
    elif PART == "shrink":                                     # Ruby shrinks past her little brother: 1.0 -> 0.35
        r = S.actor("ruby", avatar="ruby", x=-1.2, y=1.5, yaw=6)
        A.pose(r, 0.0, "neutral", face="shock")
        croc(S, 0, 8, "croc:half:laugh")
        S.duration = 8 * F
        r.size_to(2 * F, 0.65, 0.12)
        r.size_to(5 * F, 0.35, 0.12)
        C.shot(S, 0, dict(pos=(0.6, 1.5, 0.0), size=(6.0, 2.0, 5.4)), size="medium", height="chest", az=0, move="hold")
    elif PART == "props":
        t = S.actor("teacher", avatar="teacher", x=-4.0, y=0.0, yaw=0)
        t.size = 0.36
        A.pose(t, 0.0, "neutral", face="shock")
        lib(S, "lunchbox", (-4.0, 0.0, 0.0))
        lib(S, "cupcake", (1.0, -2.0, 0.0))
        lib(S, "croc_tooth", (5.5, -1.0, 0.0))
        S.duration = 2 * F
        C.shot(S, 0, dict(pos=(0.5, -0.5, 0.0), size=(13.0, 4.0, 6.0)), size="medium", height="chest", az=0, move="hold")
        C.shot(S, 1 * F, dict(pos=(-4.0, 0.0, 0.0), size=(4.6, 3.0, 4.0)), size="medium", height="high", az=0, move="hold")
    return S
