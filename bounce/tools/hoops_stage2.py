"""More staging helpers for "Travelling", episodes 2 to 5 (examples/travel2 ... travel5/make_plan.py). Everything of hoops_stage is here too."""
import math

import hoops_stage as H
from hoops_stage import *  # noqa: F401,F403
from hoops_stage import B as B_, bounce, held, open_clip, poof, put, stride  # noqa: F401
from hoops_stage import finish as _finish

BIG_S = 3.4                                               # Stretch: 18 studs high
H.SIZE.update(stretch=BIG_S, kidstretch=0.86, dad2=1.12, mayor2=1.1, baker=1.05)
H.CAST.update(stretch="stretch", kidstretch="stretch", dad2="zeke_dad", mayor2="mayor", baker="lunchlady")
SIZE = H.SIZE
CATCH = {"arms.swing": [92, 92], "arms.raise": [8, 8], "larm.twist": 30, "rarm.twist": -40}
SHH = {"rarm.swing": 122, "rarm.raise": -26, "head.nod": 6}
UP = {"arms.swing": [168, 168], "arms.raise": [-18, -18]}
FLOAT = {"arms.swing": [70, 70], "arms.raise": [44, 44], "legs.swing": [18, -14], "legs.raise": [14, 14]}
FAKE = {"steps": "counted by the numbers on screen"}


def B(text, set_=H.MOON, **kw):
    return B_(text, set_, no_pit=True, **kw)


def box(x, y, z, w, d, h):
    return (x, y, z, w, d, h)


def ball_drop(b, x, y, t, r=0.75, to=(1.5, 4.0), T=0.4, h0=26.0, h=3.0, lib="basketball", loud=0.9, end=None, name=None, base=0.0, dust=0.8):
    """A ball falls out of the sky on (x, y), hits at t and bounces away."""
    k, end = r / 0.75, (b.end if end is None else end) + 0.1
    P = []
    n = 8
    t0 = max(0.0, t - T)
    for i in range(n + 1):
        q = t0 + (t - t0) * i / n
        u = 1 - (t - q) / T
        P.append([q, x, y, 0, base + r + h0 * (1 - u * u * 0.35 - u * 0.65), 90 * u, k])
    if to is not None:
        for i in range(1, 11):
            u = i / 10
            P.append([t + 0.55 * u, x + to[0] * u, y + to[1] * u, 0, base * (1 - u) + r + 4 * h * u * (1 - u), -200 * u, k])
        for i in range(1, 9):
            u = i / 8
            P.append([t + 0.55 + 0.42 * u, x + to[0] * (1 + 0.6 * u), y + to[1] * (1 + 0.6 * u), 0, r + 4 * h * 0.4 * u * (1 - u), -200 - 160 * u, k])
    P = [[round(p[0], 3)] + [round(v, 3) for v in p[1:]] for p in P]
    Q = [p for i, p in enumerate(P) if i == len(P) - 1 or P[i + 1][0] > p[0]]
    b.prop(lib, (x, y, Q[0][4]), name=name or "rain%d" % len(b.d.get("props", [])), scale=round(k, 3), path=[q for q in Q if q[0] <= end] or Q[:1])
    return b.fx("dust", t, x, y, base + 0.2, dust).sfx("hit_soft", t, loud).sfx("thud", t, 0.6 * loud)


def fly(b, lib, pts, name=None, scale=1.0, spin=400, **kw):
    """A thing flies through pts [(t, x, y, z), ...] in arcs that you give yourself."""
    P = [[round(t, 3), x, y, 0, z, round(spin * (t - pts[0][0]), 1), scale] for (t, x, y, z) in pts]
    if P[-1][0] < b.end + 0.1:
        P.append([round(b.end + 0.1, 3)] + P[-1][1:])
    return b.prop(lib, (pts[0][1], pts[0][2], pts[0][3]), name=name or lib, scale=scale, path=P, **kw)


def ride(b, a, to, t0, t1, yaw=30, step=0.26, per=0.5, dribble=True, dad="dad", face="joy", kid="scream", loud=0.6, lift=30, off=1.05, sink=-3.6):
    """Zeke on Dad's shoulders while Dad walks from a to `to`, bouncing his ball."""
    put(b, dad, *a, yaw, face)
    tr = stride(b, dad, to, t0, t1, step, lift)
    if dribble:
        bounce(b, dad, per=per, track=tr, loud=loud, lib="dad_ball", side=-1)
    dx, dy = math.sin(math.radians(yaw)) * off, -math.cos(math.radians(yaw)) * off
    b.d["place"]["zeke"] = [a[0] + dx, a[1] + dy, yaw, sink]
    b.do("zeke", "pose", 0, pose={"legs.swing": [52, 52], "legs.raise": [40, 40], "arms.swing": [168, 168] if kid == "joy" else [120, 120], "arms.raise": [-45, -45] if kid == "joy" else [10, 10]}, face=kid, keep=True)
    b.do("zeke", "glide", t0, to=[to[0] + dx, to[1] + dy], dur=round(t1 - t0, 3))
    b.d.setdefault("contacts", []).append(["zeke", dad, -1, "end"])
    return tr


def touch(b, *pairs, t0=-1, t1="end"):
    for x, y in pairs:
        b.d.setdefault("contacts", []).append([x, y, t0, t1])
    return b


def numbers(b, items, z=8.6, x0=3.0, dx=-2.4, y=0.0, size=0.95):
    for i, (txt, t) in enumerate(items):
        b.sign(txt, (x0 + dx * i, y, z), t, size=size, color=H.GOLD if txt != "10" else H.RED).sfx("ui_pop", t, 0.8)
    return b


def giant(b, x=0, y=-9, yaw=0, face="smug", **kw):
    return put(b, "stretch", x, y, yaw, face)


def roller(b, p, q, r=5.0, t0=0.0, t1=None, lib="dad_ball", turn=-60, name="dad_ball", **kw):
    """A giant ball rolls from p (x, y) to q between t0 and t1."""
    t1 = b.end + 0.1 if t1 is None else t1
    k, P = r / 0.75, []
    for i in range(21):
        u = i / 20
        P.append([round(t0 + (t1 - t0) * u, 3), round(p[0] + (q[0] - p[0]) * u, 3), round(p[1] + (q[1] - p[1]) * u, 3), 0, round(r + 0.05 * r * abs(math.sin(9 * u)), 3), round(turn * u, 1), round(k, 3)])
    if P[-1][0] < b.end:
        P.append([round(b.end + 0.1, 3)] + P[-1][1:])
    return b.prop(lib, (p[0], p[1], r), name=name, scale=round(k, 3), path=P, **kw)


def moon_up(b, x=-16, y=-110, z=42):
    return b.prop("big_moon", (x, y, z), name="moon")


def floaters(b, *who, t0=0.0, dz=1.6, face="scream"):
    """(name, x, y, start height): they drift up, arms and legs out."""
    for i, (n, x, y, z) in enumerate(who):
        b.d["place"][n] = [x, y, 0, -z]
        b.do(n, "pose", 0, pose=FLOAT, face=face, keep=True).do(n, "sink", t0, to=-(z + dz), dur=round(b.end - t0, 2))
        k, t = i, 0.0
        while t < b.end:
            s_ = 1 if k % 2 else -1
            b.do(n, "pose", t, pose={"legs.swing": [20 * s_, -20 * s_], "torso.roll": 9 * s_, "larm.swing": 90 + 40 * s_, "rarm.swing": 90 - 40 * s_}, keep=True)
            k, t = k + 1, t + 0.42
    return b


def finish(**kw):
    _finish(**kw)
