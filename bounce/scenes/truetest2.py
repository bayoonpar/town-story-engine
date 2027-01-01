"""Eric Moussambani kit check: one still per frame. PART=people|olympic|hotel
    PART=people python bounce/run.py bounce/scenes/truetest2.py --fps 24 --sheet-only --out <folder>
"""
import os, sys
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(B, "core"), os.path.join(B, "moves"), os.path.join(B, "camera"), os.path.join(B, "render")]
import anim, shots as C  # noqa

PART = os.environ.get("PART", "people")
F = 1 / 24


def lib(S, prop, pos, yaw=0, sc=1.0, pitch=0.0):
    S.props.append(dict(kind="lib", prop=prop, name=prop, pos=pos, yaw=yaw, scale=sc, path=[(0.0, pos[0], pos[1], yaw, pos[2], pitch, sc)]))


def box(x, y, z, w, d, h):
    return dict(pos=(x, y, z), size=(w, d, h))


def row(S, names, x0, y=0.0, gap=3.4):
    for i, n in enumerate(names):
        S.actor(n, avatar=n, x=x0 - i * gap, y=y, yaw=0)


def build():
    shots = {"people": ((box(0, 0, 0, 15, 3, 6), 0.4, "chest", 0), (box(0, 14, 0, 15, 3, 6), 0.4, "chest", 0), (box(0, 28, 0, 15, 3, 6), 0.4, "chest", 0)),
             "olympic": ((box(0, 0, 0, 8, 3, 8), 0.5, "chest", 0), (box(0, -40, 0, 50, 90, 10), 0.6, "high", 0), (box(0, -105, 0, 16, 4, 12), 0.6, "chest", 0)),
             "hotel": ((box(0, -10, 0, 14, 12, 12), 0.6, "chest", 0), (box(0, 1, 0, 15, 2, 16), 0.62, "chest", 0), (box(0, -11, 0, 14, 12, 4), 0.6, "high", 0))}[PART]
    S = anim.Scene("truetest2_" + PART, duration=3 * F, set_name="true_olympic" if PART == "olympic" else "true_hotel")
    if PART == "people":
        row(S, ["eric", "eric_shorts", "eric_coach", "pool_coach"], 5.1)
        row(S, ["lane_red", "lane_blue", "bare_runner", "team_1"], 5.1, 14)
        lib(S, "swim_trunks", (5, 28, 0)), lib(S, "swim_goggles", (1.6, 28, 0)), lib(S, "run_shoes", (-2, 28, 0))
        row(S, ["team_2"], -5, 28)
    elif PART == "olympic":
        lib(S, "oly_water", (0, 0, -0.3)), lib(S, "sydney_sign", (0, -111.5, 6.4))
        S.actor("eric_shorts", avatar="eric_shorts", x=0, y=0, yaw=0)
    else:
        import true_kit2 as T
        lib(S, "hotel_water", (0, 0, -0.3)), lib(S, "africa_map", (0, 1, 0)), lib(S, "map_pin", (T.PIN[0], 1 + T.PIN[1], T.PIN[2]))
        S.props[-1]["path"] = S.props[-1]["path"]
        for p in S.props[1:]:
            p["path"] = [(0.0, 0, 60, 0, -40, 0, 1), (0.9 * F, 0, 60, 0, -40, 0, 1), (F, *p["pos"][:2], 0, p["pos"][2], 0, 1), (1.9 * F, *p["pos"][:2], 0, p["pos"][2], 0, 1), (2 * F, 0, 60, 0, -40, 0, 1)]
    for k, (on, sz, h, az) in enumerate(shots):
        C.shot(S, k * F, on, size=sz, height=h, az=az, move="hold")
    return S
