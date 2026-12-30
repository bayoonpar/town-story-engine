"""Staging helpers for Mini Golf Town (examples/mini2 ... mini5/make_plan.py). Screen left = +x, screen right = -x, the camera is at +y."""
import math

import plan_writer
from plan_writer import B, open_clip, save  # noqa: F401

NINE, MOUTH, TOWN, SAND, GREEN_, ROOM = "mini_nine", "croc_mouth", "tiny_town", "bunker_desert", "king_green", "bedroom"
RED, GREEN, PINK, WHITE, GOLD = "#ef4444", "#22c55e", "#ff9db5", "#ffffff", "#facc15"
FINGER = {"rarm.swing": 168, "rarm.raise": -10, "head.tilt": 8}
OPEN_ARMS = {"arms.swing": [84, 84], "arms.raise": [34, 34]}
YELL = {"arms.swing": [132, 132], "arms.twist": [30, 30], "head.nod": -8, "torso.pitch": -4}
SEARCH = {"rarm.swing": 148, "rarm.twist": 34, "torso.pitch": 6}
PUSH = {"arms.swing": [92, 92], "torso.pitch": 16}
PULL = {"arms.swing": [84, 84], "torso.pitch": -18}
KING = 1.4
BIG = dict(ollie=1, ruby=1, king_putt=KING, king_red=KING, king_tiny=0.5)
CAST = {n: n for n in ("ollie", "ruby", "king_putt", "king_red", "king_tiny", "teacher", "mom", "dad", "dad_gold", "mom_gold", "ruby_gold", "max", "kit",
                       "dot", "ben", "mia", "kai", "earl", "jo", "gus")} | dict(baker="lunchlady", baker_bald="baker_bald", mailman="fogg")


def croc(b, style, id="cr", at=(0, -16, 0), s=1.3, **kw):
    return b.bird(id, "croc:" + style, at=list(at), scale=s, **kw)


def snap(b, first, then, t, quiet=False, **kw):
    croc(b, first, "c1", hide=round(t, 3), **kw)
    croc(b, then, "c2", show=round(t, 3), **kw)
    return b if quiet else b.fx("dust", t, 0, -6.4, 0.8)


def ant(b, style="", id="ant", at=(0, -6, 0), s=1.0, **kw):
    return b.bird(id, "ant" + (":" + style if style else ""), at=list(at), scale=s, **kw)


def ant_snap(b, first, then, t, at=(0, -6, 0), s=1.0, **kw):
    ant(b, first, "a1", at, s, hide=round(t, 3), **kw)
    return ant(b, then, "a2", at, s, show=round(t, 3), **kw)


def shake(t0, t1, a=0.5, step=0.09):
    n = max(2, int((t1 - t0) / step))
    return [[round(t0 + (t1 - t0) * i / n, 3), a if i % 2 else 0.0] for i in range(n + 1)]


def faces(b, **who):
    for n, f in who.items():
        b.do(n, "face", 0, face=f)
    return b


def put(b, who, x, y, yaw=0, face=None, z=None):
    b.d["place"][who] = [x, y, yaw] + ([-z] if z else [])
    if face:
        b.do(who, "face", 0, face=face)
    return b


def rain(b, x, y, t, r=2.4, to=(3.0, 6.0), T=0.42, lib="golf_ball", h0=34.0, h=4.0, end=None, name=None, base=0.0, loud=1.0, roll=True):
    """A giant golf ball falls on (x, y), hits at t, bounces to `to` (relative) and rolls on."""
    k = r / (0.36 if lib == "golf_ball" else 2.5)
    end = (end if end is not None else b.end) + 0.1
    P = []
    for i in range(9):
        u = i / 8
        P.append([t - T * (1 - u), x, y, 0, base + r + h0 * (1 - u * u * 0.35 - u * 0.65), 0, k])
    P[-1][4] = base + r * 0.86
    if to is not None:
        n = 10
        for i in range(1, n + 1):
            u = i / n
            P.append([t + 0.62 * u, x + to[0] * u, y + to[1] * u, 0, (base * (1 - u) + r) + 4 * h * u * (1 - u), -200 * u if roll else 0, k])
        P.append([t + 1.5, x + to[0] * 2.0, y + to[1] * 2.0, 0, r, -420 if roll else 0, k])
    P = [[round(max(0.0, p[0]), 3)] + [round(v, 3) for v in p[1:]] for p in P]
    Q = [p for i, p in enumerate(P) if i == len(P) - 1 or P[i + 1][0] > p[0]]                       # what happened before the cut
    if P[0][0] == 0.0 and t > 0:
        u = max(0.0, 1 - t / T)
        Q[0] = [0.0, x, y, 0, round(base + r + h0 * (1 - u * u * 0.35 - u * 0.65), 3), 0, k]
    b.prop(lib, (x, y, Q[0][4]), name=name or "ball%d" % len(b.d.get("props", [])), scale=round(k, 3), path=[q for q in Q if q[0] <= end])
    if t >= 0:
        b.fx("dust", t, x, y, base + 0.2, 1.1).fx("impact", t, x, y, base + 0.4).sfx("thud", t, loud).sfx("punch", t, 0.7 * loud)
    return b


def swap(b, a, c, t, pos, sa=1.0, sc=1.0, yaw=0, **kw):
    """Thing a becomes thing c at t."""
    b.prop(a, pos, name=a, scale=sa, yaw=yaw, hide=round(t, 3), **kw)
    return b.prop(c, pos, name=c, scale=sc, yaw=yaw, show=round(t, 3))


def dance(b, who, t0, t1, face="joy", step=0.3):
    k, t = 0, t0
    while t < t1:
        s_ = 1 if k % 2 else -1
        b.do(who, "pose", t, pose={"larm.swing": 150 if k % 2 else 35, "rarm.swing": 35 if k % 2 else 150, "arms.raise": [16, 16], "torso.roll": 9 * s_, "head.tilt": -9 * s_,
                                   "lleg.raise": 16 if k % 2 else 0, "rleg.raise": 0 if k % 2 else 16}, face=face, keep=True)
        k, t = k + 1, t + step
    return b


def stuck(b, who, x, y, yaw, depth, face, swirl=True):
    """Somebody in the quicksand: depth 1 = shins, 2 = the waist, 3.4 = the shoulders."""
    b.d["place"][who] = [x, y, yaw, depth]
    b.do(who, "face", 0, face=face)
    return b.prop("sand_swirl", (x, y, 0), name="swirl_" + who) if swirl else b


RIDE = {"legs.swing": [78, 78], "legs.raise": [26, 26], "arms.swing": [62, 62]}
SURF = {"arms.swing": [30, 30], "arms.raise": [38, 38], "torso.pitch": 6, "legs.raise": [14, 14]}


def _face_in():
    """Two people in one picture turn towards each other: yaw > 0 looks to screen right (-x), so somebody at +x needs yaw > 0.
    Anybody standing at the side with an outward yaw or outward looks is mirrored (walkers and golfers are left alone)."""
    for bt in plan_writer.beats:
        for n, pl in bt["place"].items():
            mine = [d for d in bt["do"] if d.get("who") == n]
            if abs(pl[0]) < 0.5 or any(d["do"] in ("walk", "run", "scurry", "golf_swing", "lie") for d in mine):
                continue
            sx, turns = 1 if pl[0] > 0 else -1, [d["turn"] for d in mine if d["do"] == "look" and d.get("turn")]
            if 0 < abs(pl[2]) <= 75 and pl[2] * sx < 0:
                pl[2] = -pl[2]
                for d in mine:
                    if d["do"] == "turn":
                        d["yaw"] = -d["yaw"]
            if turns and all(v * sx < 0 for v in turns):
                for d in mine:
                    if d["do"] == "look" and d.get("turn"):
                        d["turn"] = -d["turn"]


def finish(cast=None, extras=("buddy", "jo"), **kw):
    _face_in()
    for bt in plan_writer.beats:                              # a box must fit the tall frame's width too
        fr = {"prop:" + f["name"]: f["size"] for f in bt.get("frames", [])}
        for sh in bt["shots"]:
            if isinstance(sh["on"], str) and sh["on"] in fr and not isinstance(sh["size"], str):
                w, _d, h = fr[sh["on"]]
                sh["size"] = round(min(sh["size"], 0.56 * h / w), 3)
    used = {n for bt in plan_writer.beats for n in list(bt["place"]) + [d["who"] for d in bt["do"] if "who" in d]}
    save({k: v for k, v in (cast or CAST).items() if k in used}, list(extras), sizes=dict(BIG), belly=False, **kw)
