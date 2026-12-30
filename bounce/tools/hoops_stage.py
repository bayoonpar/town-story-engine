"""Staging helpers for the basketball series "Travelling" (examples/travel1/make_plan.py ...). Screen left = +x, the camera is at +y.
Sets hoop_town and moon, props in render/hoops_kit.py. Somebody with yaw 0 faces us; their right hand is at screen left (+x)."""
import math

import mini_stage
from mini_stage import *  # noqa: F401,F403
from mini_stage import B, faces, finish as _finish, open_clip, put, shake  # noqa: F401

TOWN, MOON = "hoop_town", "moon"
SIZE = dict(zeke=0.78, dad=1.12, grandma=0.95, teacher=1.05, mailman=1.05, gary=0.95, mia=0.8, kai=0.8, jax=0.85, zoe=0.8, ben=0.8, mayor=1.1)
CAST = dict(zeke="zeke", dad="zeke_dad", grandma="grandma", teacher="teacher", mailman="fogg", gary="gary", santa="santa", mia="mia", kai="kai", jax="jax",
            zoe="zoe", ben="ben", mayor="mayor")
HUG_BALL = {"arms.swing": [66, 66], "arms.raise": [-16, -16], "arms.twist": [24, 24]}
FALLING = {"arms.swing": [160, 160], "arms.raise": [-38, -38], "legs.swing": [24, -16], "legs.raise": [16, 16]}


def poof(b, t, x, y, z=2.5, big=1.0):
    return b.fx("dust", t, x, y, z, big).fx("dust", t, x, y + 0.8, z + 1.3, 0.7 * big).fx("sparkle", t, x, y + 1, z + 3).sfx("ui_pop", t, 1.0).sfx("whoosh", t, 0.7)


def _at(track, t):
    for a, c in zip(track, track[1:]):
        if a[0] <= t <= c[0]:
            u = (t - a[0]) / max(1e-6, c[0] - a[0])
            return a[1] + (c[1] - a[1]) * u, a[2] + (c[2] - a[2]) * u
    return (track[0][1:3] if t < track[0][0] else track[-1][1:3])


def _hand(x, y, yaw, h, side=1, fwd=1.5, out=0.95):
    a = math.radians(yaw)
    f, r = (-math.sin(a), math.cos(a)), (math.cos(a), math.sin(a))
    return x + h * (f[0] * fwd + r[0] * out * side), y + h * (f[1] * fwd + r[1] * out * side)


def bounce(b, who, t0=0.0, t1=None, per=0.5, side=1, phase=0.0, track=None, lib="basketball", loud=0.35, arm=True, at=None, yaw=None, top=2.7, stop=None):
    """`who` bounces a ball with the right (side 1) or left hand from t0 to t1. track [(t, x, y), ...]: while moving."""
    t1 = b.end + 0.1 if t1 is None else t1
    pl = b.d["place"][who]
    h = SIZE.get(who, 1.0)
    yaw = pl[2] if yaw is None else yaw
    tr = track or [(0.0, *(at or pl[:2])), (99.0, *(at or pl[:2]))]
    hi = top * h - 0.6
    P, t, n = [], t0, 12
    while t < t1 + 1e-6:
        u = ((t - t0) / per + phase) % 1.0
        x, y = _hand(*_at(tr, t), yaw, h, side)
        P.append([round(t, 3), round(x, 3), round(y, 3), yaw, round(0.75 + max(0.4, hi - 0.75) * abs(math.cos(math.pi * u)), 3), round(-300 * (t - t0), 1), 1.0])
        t += per / n
    k = math.ceil(phase)
    while t0 + (k + 0.5 - phase) * per < t1:
        q = t0 + (k + 0.5 - phase) * per
        if 0 <= q < b.end:
            b.sfx("hit_soft", q, loud)
        k += 1
    if arm:
        s, k = "rarm" if side > 0 else "larm", 0
        b.do(who, "pose", max(0.0, t0 - 0.05), pose={s + ".swing": 70, s + ".raise": 6}, keep=True)
        while t0 + (k + 1 - phase) * per < t1:
            q = t0 + (k + 1 - phase) * per
            if q >= t0:
                b.do(who, "pose", q, pose={s + ".swing": 44}, keep=True).do(who, "pose", q + per * 0.52, pose={s + ".swing": 74}, keep=True)
            k += 1
    if stop:
        P += stop
    return b.prop(lib, P[0][1:3] + [P[0][4]], name="%s_%s" % (lib, who) + ("" if side > 0 else "2"), path=P)


def held(b, who, t0=0.0, t1=None, track=None, lib="dad_ball", yaw=None, dz=0.0, name=None, **kw):
    """The ball in both arms, against the chest."""
    t1 = b.end + 0.1 if t1 is None else t1
    pl, h = b.d["place"][who], SIZE.get(who, 1.0)
    yaw = pl[2] if yaw is None else yaw
    tr = track or [(0.0, *pl[:2]), (99.0, *pl[:2])]
    P, t = [], t0
    while t < t1 + 0.04:
        x, y = _hand(*_at(tr, t), yaw, h, 0, fwd=1.45)
        P.append([round(t, 3), round(x, 3), round(y, 3), yaw, round(2.75 * h + dz, 3), 0, 1.0])
        t += 1 / 12
    b.do(who, "pose", t0, pose=HUG_BALL, keep=True)
    return b.prop(lib, P[0][1:3] + [P[0][4]], name=name or lib + "_held", path=P, **kw)


def stride(b, who, to, t0, t1, step=0.24, lift=30, arms=False, sound="step_concrete"):
    """Walks (or runs) from the start place to `to` in a straight line, at a steady pace. -> the track for bounce / held."""
    x, y = b.d["place"][who][:2]
    b.do(who, "glide", t0, to=list(to), dur=round(t1 - t0, 3))
    k, t = 0, t0
    while t < t1 - 0.03:
        s = 1 if k % 2 else -1
        p = {"lleg.swing": lift * s, "rleg.swing": -lift * s}
        if arms:
            p.update({"larm.swing": -lift * s, "rarm.swing": lift * s})
        b.do(who, "pose", t, pose=p, keep=True).sfx(sound, t + step * 0.6, 0.6)
        k, t = k + 1, t + step
    b.do(who, "pose", t1, pose={"legs.swing": [0, 0]}, keep=True)
    return [(t0, x, y), (t1, *to), (99.0, *to)]


def finish(**kw):
    mini_stage.BIG.clear()
    mini_stage.BIG.update(SIZE)
    _finish(cast=CAST, **kw)
