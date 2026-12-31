"""Mini Golf Town part 2 check: one still per frame. PART=ant|sand|green|props|gold|window
    PART=ant python bounce/run.py bounce/scenes/minitest2.py --fps 24 --sheet-only --out <folder>
"""
import os, sys
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(B, "core"), os.path.join(B, "moves"), os.path.join(B, "camera")]
import anim, shots as C, act as A  # noqa

PART = os.environ.get("PART", "ant")
F = 1 / 24


def lib(S, prop, pos, yaw=0, sc=1.0):
    S.props.append(dict(kind="lib", prop=prop, name=prop, pos=pos, yaw=yaw, scale=sc))


def ant(S, k, n, style, at=(0.0, -6.0, 0.0), sc=1.0):
    vis = [[0.0, k == 0]] + ([[k * F, True]] if k else []) + [[(k + n) * F, False]]
    S.props.append(dict(kind="turkey", pos=(at[0], at[1], 0.0), yaw=at[2], scale=sc, style=style, vis=vis,
                        path=[(0.0, at[0], at[1], at[2], 0.0, 0.0), (9.0, at[0], at[1], at[2], 0.0, 0.0)]))


def box(x, y, z, w, d, h):
    return dict(pos=(x, y, z), size=(w, d, h))


def build():
    st = dict(green="king_green", gold="king_green", window="bedroom", props="tiny_town").get(PART, "bunker_desert")
    S = anim.Scene("minitest2_" + PART, duration=4 * F, set_name=st)
    if PART == "ant":
        o = S.actor("ollie", avatar="ollie", x=4.4, y=-1.0, yaw=-8)
        for k, (s, az, y) in enumerate((("ant", 0, 0), ("ant:open:mad", 30, 0), ("ant:happy:watch:leg", 0, 0), ("ant:watch", -70, 0))):
            ant(S, k, 1, s, (0, -6, y))
            C.shot(S, k * F, box(0.6, -4, 0, 9, 8, 8), size="medium", height="chest", az=az, move="hold")
    elif PART == "sand":
        o, r = S.actor("ollie", avatar="ollie", x=1.6, y=0, yaw=0), S.actor("ruby", avatar="ruby", x=-2.4, y=-1, yaw=0)
        lib(S, "sand_swirl", (-2.4, -1, 0))
        for k, (sz, h, az) in enumerate((("medium", "chest", 0), ("wide", "chest", 0), ("wide", "high", 30), ("wide", "ground", -35))):
            C.shot(S, k * F, [o, r], size=sz, height=h, az=az, move="hold")
    elif PART in ("green", "gold"):
        g = PART == "gold"
        o, w = S.actor("a", avatar="dad_gold" if g else "ollie", x=2.5, y=0, yaw=-8), S.actor("b", avatar="king_tiny" if g else "king_putt", x=-2.6, y=-1, yaw=8)
        w.size = 0.55 if g else 1.4
        m = S.actor("c", avatar="mom_gold" if g else "baker_bald", x=-6, y=0, yaw=0)
        r = S.actor("d", avatar="ruby_gold" if g else "teacher", x=6, y=0, yaw=0)
        for k, (sz, h, az) in enumerate((("medium", "chest", 0), ("wide", "ground", 0), ("wide", "high", 30), ("medium", "chest", -50))):
            C.shot(S, k * F, [o, w] if not g else [o, w, m, r], size=sz, height=h, az=az, move="hold")
    elif PART == "props":
        o = S.actor("ollie", avatar="ollie", x=0, y=1, yaw=0)
        lib(S, "ball_mom", (-5.5, -1, 2.5)); lib(S, "ball_note", (5.5, -1, 2.5)); lib(S, "ruler", (0, -3, 1.2), 90); lib(S, "big_crown", (0, -3, 1.6))
        for i, (p, x) in enumerate((("cupcake_flat", 24), ("lunchbox_flat", 30), ("tee_board", 36), ("big_cookie", 41), ("matchbox_bed", 48))):
            lib(S, p, (x, 0, 0), 30 if p == "tee_board" else 0)
        for p, x in (("pencil_leg", -24), ("pencil_legs", -30), ("dad_watch", -34), ("chef_hat", -38)):
            lib(S, p, (x, 0, 0))
        C.shot(S, 0, box(0, 0, 0, 17, 4, 6), size=0.25, height="chest", az=0, move="hold")
        C.shot(S, F, box(30, 0, 0, 17, 4, 6), size=0.25, height="chest", az=0, move="hold")
        C.shot(S, 2 * F, box(44, 0, 0, 13, 4, 6), size=0.25, height="chest", az=0, move="hold")
        C.shot(S, 3 * F, box(-31, 0, 0, 19, 4, 6), size=0.25, height="chest", az=0, move="hold")
    elif PART == "window":
        S.look = "night_room" if False else None
        o = S.actor("ollie", avatar="ollie", x=0, y=-1, yaw=180)
        lib(S, "night_window", (0, -7.0, 1.6))
        S.duration = 2 * F
        C.shot(S, 0, box(0, -6, 1.6, 11, 2, 9), size="medium", height="chest", az=0, move="hold")
        C.shot(S, F, o, size="wide", height="chest", az=30, move="hold")
    return S
