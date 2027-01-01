"""Staging helpers for the true story of Tiger Woods (examples/tiger1 to tiger4). Everything of real_stage is here too.
Screen left = +x, the camera is at +y. A golfer with yaw 0 looks at us; the ball lies 2.3 studs in front of them and flies to screen right (-x).
Places and things: render/tiger_kit.py. People: tools/tiger_cast.py."""
import math

import plan_writer
from football_staging import finish as _finish
from real_stage import *  # noqa: F401,F403
from real_stage import B, CHEER, HIPS, T, UPS, ball, bounce, cheer, cycle, early, only, pop, pose, put, still, words_at  # noqa: F401

GREEN, TEE, SEA, LINKS, WATER, STUDIO, AWARDS, CLINIC, QUIET = ("tw_green", "tw_tee", "tw_sea", "tw_links", "tw_water", "tw_studio", "tw_awards", "tw_clinic", "tw_quiet")
RED, GOLD, WHT, LIME, BLUE = "#ff2b3d", "#facc15", "#f8fafc", "#3ee06a", "#38bdf8"


def _both(sw, rt, lt, **k):
    return dict({"rarm.swing": sw, "larm.swing": sw, "rarm.twist": rt, "larm.twist": lt, "rarm.raise": 0, "larm.raise": 0}, **{a.replace("_", "."): v for a, v in k.items()})


ADDR = _both(40, 24, 34, torso_pitch=13, head_nod=2, torso_twist=0, torso_roll=0)
TOP_ = _both(135, -56, 68, torso_pitch=10, head_nod=0, torso_twist=-46, torso_roll=-4)
THRU_ = _both(145, 70, -50, torso_pitch=6, head_nod=2, torso_twist=50, torso_roll=5)
FIN_ = _both(176, 24, -30, rarm_raise=-16, larm_raise=-10, torso_pitch=-2, head_nod=-4, torso_twist=16, torso_roll=3, head_turn=-8)
BACK_P = _both(66, 2, 44, torso_pitch=12, head_nod=6, torso_twist=-12)
THRU_P = _both(70, 38, 12, torso_pitch=10, head_nod=4, torso_twist=14, head_turn=14)
FIST = {"rarm.swing": 150, "rarm.raise": -14, "larm.swing": 24, "larm.twist": 20, "legs.swing": [0, 0], "torso.pitch": -4, "torso.twist": 0, "torso.roll": 0, "head.nod": -4, "rarm.twist": 0, "larm.raise": 8}
ROAR = {"arms.swing": [168, 168], "arms.raise": [-32, -32], "arms.twist": [0, 0], "torso.pitch": -7, "torso.twist": 0, "torso.roll": 0, "head.nod": -12}
LIFT = {"arms.swing": [164, 164], "arms.raise": [-12, -12], "arms.twist": [0, 0], "torso.pitch": -3, "torso.twist": 0, "head.nod": -4}
REST = {"arms.swing": [0, 0], "arms.raise": [6, 6], "arms.twist": [0, 0], "torso.pitch": 0, "torso.twist": 0, "torso.roll": 0, "head.nod": 0, "head.turn": 0}
DOWN = {"arms.swing": [4, 4], "arms.raise": [5, 5], "arms.twist": [0, 0], "torso.pitch": 8, "head.nod": 24, "torso.twist": 0}
LIMP = ({"lleg.swing": 16, "rleg.swing": -24, "torso.roll": 9, "torso.pitch": 9, "larm.swing": 12, "rarm.swing": -18}, {"lleg.swing": -8, "rleg.swing": 26, "torso.roll": -2, "torso.pitch": 12, "larm.swing": -10, "rarm.swing": 20})
KNEE = {"lleg.swing": 88, "rleg.swing": -8, "torso.pitch": 20, "arms.swing": [46, 40], "arms.raise": [-8, 4], "head.nod": 14}


CLAP = ({"arms.swing": [84, 84], "arms.raise": [10, 10]}, {"arms.swing": [84, 84], "arms.raise": [-22, -22]})


def clap(b, *names, t0=0.0, face="happy"):
    for i, n in enumerate(names):
        cycle(b, n, CLAP if i % 2 else CLAP[::-1], t0 + 0.03 * i, None, 0.17, face)
    return b


def spot(who_x, who_y, yaw=0.0, s=1.0):
    """Where the ball lies in front of a golfer."""
    a = math.radians(yaw)
    return (who_x - math.sin(a) * 2.3 * s, who_y + math.cos(a) * 2.3 * s)


def swing(b, who, t, face="smug", putter=False, s=1.0, loud=1.0, start=True, fx=True, ready=False):
    """A golf swing with the hit at t, also right at the start of a scene (the verb golf_swing needs a second before the hit).
    ready: the first picture shows them over the ball, face to us (for the opening)."""
    b.do(who, "hold", 0, item="golf_putter" if putter else "golf_club", arm="down")
    back, thru = (BACK_P, THRU_P) if putter else (TOP_, THRU_)
    if start:
        if ready:
            early(b, who, dict(ADDR, **{"head.nod": -8}), face)
            pose(b, who, 0.04, back, face)
        elif t < 0.75:
            early(b, who, back, face)
        else:
            early(b, who, ADDR, face)
            pose(b, who, t - 0.55, back, face)
    pose(b, who, max(0.02, t - 0.07), ADDR)
    pose(b, who, t + 0.03, thru)
    if not putter:
        if b.end > t + 0.5:
            pose(b, who, t + 0.24, FIN_, face)                                  # hands high, so we see the face again
        b.sfx("whoosh", max(0.0, t - 0.12), 0.7)
        if fx:
            b.fx("impact", t, *_ball_at(b, who, s), 0.4)
    return b.sfx("wood_knock", t, 0.55 if putter else loud)


def _ball_at(b, who, s=1.0):
    x, y, yaw = b.d["place"][who][:3]
    return spot(x, y, yaw, s)


def drive(b, who, t, end, fly=0.55, h=3.0, face="smug", s=1.0, scale=1.0, name="ball", ready=False):
    """Full swing: the ball waits on a tee, then flies to end (x, y, z) and is gone."""
    swing(b, who, t, face, s=s, ready=ready)
    x, y = _ball_at(b, who, s)
    legs = [(0.0, t, (x, y, 0.35 * s), (x, y, 0.35 * s), 0)] if t > 0.04 else []
    ball(b, *legs, (t, t + fly, (x, y, 0.35 * s), end, h), lib="golf_ball", r=0.36, scale=scale, hide=t + fly, name=name, spin=900)
    return b.prop("tall_tee", (x, y, 0), name="tee", scale=s)


def roll(b, legs, t, cup, scale=1.0, hide=True, name="ball", loud=1.0, r=0.36):
    """A ball that rolls along legs and drops into the hole at t (the hole is at cup (x, y))."""
    x, y = cup
    legs = list(legs) + [(t, t + 0.09, (*cup, 0.0), (x - 0.1, y, -0.9 * scale), 0)]
    ball(b, *legs, lib="golf_ball", r=r, scale=scale, name=name, spin=700, **({"hide": t + 0.09} if hide else {}))
    return b.sfx("plug_pop", t + 0.02, 0.9 * loud).sfx("crowd_cheer", t + 0.05, loud)


def putt(b, who, t0, t1, cup, face="smug", s=1.0, scale=1.0, bend=0.0, over=None, cup_s=1.0, start=True):
    """who putts at t0 (negative: the ball is rolling already), and it drops at t1. over: it misses, and stops at over (x, y) at time t1."""
    x, y = _ball_at(b, who, s)
    still(b, "hole_cup", cup[0], cup[1], 0, s=cup_s)
    if t0 >= 0:
        swing(b, who, t0, face, True, s, start=start)
    else:
        b.do(who, "hold", 0, item="golf_putter", arm="down")
        early(b, who, THRU_P, face)
    end = over or cup
    n, P = 12, []
    for i in range(n + 1):
        u = i / n
        e = 1 - (1 - u) ** 1.7                                              # a putt slows down
        P.append((t0 + (t1 - t0) * u, (x + (end[0] - x) * e, y + (end[1] - y) * e + bend * math.sin(math.pi * e), 0.0)))
    legs = [(0.0, t0, P[0][1], P[0][1], 0)] if t0 > 0.04 else []
    legs += [(p[0], q[0], p[1], q[1], 0) for p, q in zip(P, P[1:]) if q[0] > 0]
    if over:
        legs.append((t1, max(b.end, t1) + 0.1, (*end, 0.0), (*end, 0.0), 0))
        ball(b, *legs, lib="golf_ball", r=0.36, scale=scale, spin=700)
        return b.sfx("crowd_gasp", max(0.05, t1 - 0.3), 0.9)
    return roll(b, legs, t1, cup, scale)


def stride(b, who, to, t0=0.0, t1=None, face="smug", step=0.2, limp=False):
    """who walks to (x, y); limp: carefully, on a bad leg."""
    t1 = b.end + 0.1 if t1 is None else t1
    b.do(who, "glide", t0, to=list(to), dur=t1 - t0)
    w = ({"lleg.swing": 30, "rleg.swing": -30, "larm.swing": -22, "rarm.swing": 24, "torso.pitch": 3}, {"lleg.swing": -30, "rleg.swing": 30, "larm.swing": 24, "rarm.swing": -22, "torso.pitch": 3})
    poses = LIMP if limp else w
    early(b, who, poses[1], face)
    cycle(b, who, poses, t0 + 0.02, t1, step * (1.35 if limp else 1.0), face)
    t = t0 + 0.1
    while t < min(t1, b.end) - 0.05:
        b.sfx("step_grass", t, 0.5)
        t += step * (1.35 if limp else 1.0)
    return b


def prize(b, lib, who, t, s=0.8, z=None, show=None):
    """who lifts a cup over their head at t."""
    x, y = b.d["place"][who][:2]
    z = 5.5 if z is None else z
    pose(b, who, t, LIFT, "joy")
    e = round(b.end + 0.2, 3)
    P = [[0, x, y + 0.35, 0, 3.0, 0, s], [round(t, 3), x, y + 0.35, 0, 3.0, 0, s], [round(t + 0.13, 3), x, y + 0.35, 0, z + 0.45, 0, s * 1.06], [round(t + 0.28, 3), x, y + 0.35, 0, z, 0, s], [e, x, y + 0.35, 0, z, 0, s]]
    P = [p for i, p in enumerate(P) if not i or p[0] > P[i - 1][0]]
    b.prop(lib, (x, y + 0.35, 3.0), name=lib, scale=s, path=P, **({"show": round(show, 3)} if show else {}))
    return b.sfx("ding", t, 0.9).sfx("crowd_cheer", t, 1.0).fx("sparkle", t + 0.1, x, y + 1, z + 2)


def see(b, t, x, w, h, z=-1.6, y=0.0, size=0.7, height="chest", az=0, **kw):
    """A shot of everything between x - w/2 and x + w/2, from z up h studs. It comes closer more gently than usual, so the signs stay in the picture."""
    kw.setdefault("amount", 0.14)
    if "punch" in kw:
        kw.setdefault("punch_amount", 0.08)
    return b.shot(t, (x, y, z, w, 3, h), size, az, height, **kw)


def done(cast, extras=("zoe", "ben")):
    """Check the cast, open on "In this world" and write plan.json."""
    import json
    import os
    used = {n for bt in plan_writer.beats for n in bt["place"]}
    _finish({k: v for k, v in cast.items() if k in used}, extras)
    p = os.path.join(plan_writer.CLIP, "plan.json")
    d = json.load(open(p))
    json.dump(dict(opening="In this world", **d), open(p, "w"), indent=1)
