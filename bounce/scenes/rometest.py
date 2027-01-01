"""Abebe Bikila kit check: one still per frame. PART=people|road|road_night|arch|arch_night|street|palace|track
    PART=people python bounce/run.py bounce/scenes/rometest.py --fps 24 --sheet-only --out <folder>
"""
import os, sys
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(B, "core"), os.path.join(B, "moves"), os.path.join(B, "camera"), os.path.join(B, "render")]
import anim, shots as C  # noqa

PART = os.environ.get("PART", "people")
F = 1 / 24
SETS = dict(people="baseplate", road="rome_road", arch="rome_arch", street="rome_street", palace="emperor_palace", track="tokyo_track")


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
    S = anim.Scene("rometest_" + PART, duration=len(shots) * F, set_name=SETS[p[0]])
    if len(p) > 1:
        S.look = "poolnight"
    if p[0] == "people":
        row(S, ["abebe", "abebe_red", "abebe_64", "abebe_ill"], 5.1)
        row(S, ["abebe_guard", "palace_guard", "torch_soldier", "rome_rival"], 45.1)
        row(S, ["rome_run1", "rome_run2", "fall_runner"], 85.1)
        lib(S, "hospital_bed", (124, 0, 0)), lib(S, "rome_torch", (120, 0, 0)), lib(S, "sore_spots", (118.5, 0, 2)), lib(S, "rome_bench", (115, 0, 0))
        lib(S, "sore_spots", (75, 0, 2), 0, 2.0)
    else:
        S.actor("abebe", avatar="abebe", x=0, y=0, yaw=0)
    for k, (on, sz, h, az) in enumerate(shots):
        C.shot(S, k * F, on, size=sz, height=h, az=az, move="hold")
    return S
