"""Lasse Viren kit check: one still per frame. PART=people|track|finland|city|jump
    PART=people python bounce/run.py bounce/scenes/munichtest.py --fps 24 --sheet-only --out <folder>
"""
import os, sys
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(B, "core"), os.path.join(B, "moves"), os.path.join(B, "camera"), os.path.join(B, "render")]
import anim, shots as C  # noqa

PART = os.environ.get("PART", "people")
F = 1 / 24
SETS = dict(people="baseplate", track="munich_track", finland="finland_snow", city="montreal_road", jump="munich_track")


def lib(S, prop, pos, yaw=0, sc=1.0):
    S.props.append(dict(kind="lib", prop=prop, name=prop, pos=pos, yaw=yaw, scale=sc, path=[(0.0, pos[0], pos[1], yaw, pos[2], 0.0, sc)]))


def box(x, y, z, w, d, h):
    return dict(pos=(x, y, z), size=(w, d, h))


def row(S, names, x0, y=0.0, gap=3.4):
    for i, n in enumerate(names):
        S.actor(n, avatar=n, x=x0 - i * gap, y=y, yaw=0)


def build():
    p = PART.split("_")
    shots = [(box(0, 0, 0, 9, 3, 9), 0.55, "chest", 0), (box(0, -20, 0, 38, 10, 30), 0.6, "chest", 0)]
    if p[0] == "people":
        shots = [(box(x, 0, 0, 15, 3, 6), 0.42, "chest", 0) for x in (0, 40, 80)] + [(box(120, 0, 0, 15, 3, 14), 0.62, "chest", 0)]
    S = anim.Scene("munichtest_" + PART, duration=len(shots) * F, set_name=SETS[p[0]])
    if len(p) > 1:
        S.look = "poolnight"
    if p[0] == "people":
        row(S, ["fall_runner", "lasse_police", "munich_champ"], 3.4)
        row(S, ["munich_run1", "munich_run2", "munich_run3", "flop_jumper"], 45.1)
        lib(S, "record_27", (80, 0, 0)), lib(S, "lasse_board", (120, 0, 0))
    else:
        S.actor("lasse", avatar="lasse_police" if p[0] == "finland" else "fall_runner", x=0, y=3 if p[0] == "jump" else 0, yaw=0)
        if p[0] == "track":
            lib(S, "munich_sign", (0, -103.5, 24), 0, 0.9)
        if p[0] == "jump":
            lib(S, "jump_bar", (0, 0, 0))
    for k, (on, sz, h, az) in enumerate(shots):
        C.shot(S, k * F, on, size=sz, height=h, az=az, move="hold")
    return S
