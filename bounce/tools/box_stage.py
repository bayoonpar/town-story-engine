"""Staging helpers for the boxing series "Out Cold" (examples/boxing1 ... boxing5/make_plan.py). Screen left = +x, the camera is at +y.
Sets box_ring, box_kitchen (render/box_kit.py), town_lot, bedroom; characters tools/box_cast.py. Everything of hoops_stage2 is here too."""
import math

import hoops_stage2 as H2
from hoops_stage2 import *  # noqa: F401,F403
from hoops_stage2 import B as B_, H, fly, open_clip, put, stride, touch  # noqa: F401
from hoops_stage2 import finish as _finish

RING, LOT, KITCHEN, ROOM = "box_ring", "town_lot", "box_kitchen", "bedroom"
RED, GOLD, WHITE, ICE, BLACK = "#ff1f2e", "#facc15", "#ffffff", "#7fe3ff", "#8b6bff"
H.CAST.update(milo="milo_lace", boxer="milo_box", jax="jax_box", mom="mom", kai="kai", lunchlady="lunchlady", ben="ben", zoe="zoe", mayor0="mayor_nohat",
              s_milo="milo_shadow", s_jax="jax_shadow", s_mayor="mayor_shadow", s_mom="mom_shadow", s_grandma="grandma_shadow", s_teacher="teacher_shadow",
              s_mailman="fogg_shadow", s_mia="mia_shadow", s_kai="kai_shadow", s_baker="lunchlady_shadow", giant="jax_shadow")
H.SIZE.update(milo=0.9, boxer=0.9, jax=0.95, mom=1.08, kai=0.85, mia=0.85, lunchlady=1.05, mayor0=1.1, s_milo=0.9, s_jax=0.95, s_mayor=1.1, s_mom=1.08,
              s_grandma=0.95, s_teacher=1.05, s_mailman=1.05, s_mia=0.85, s_kai=0.85, s_baker=1.05, giant=3.6)
SIZE = H.SIZE

HIPS = "hips"
GUARD = {"arms.swing": [108, 108], "arms.raise": [-20, -20], "torso.pitch": 6}
JAB = {"rarm.swing": 96, "rarm.raise": -4, "larm.swing": 70, "larm.raise": -20, "torso.twist": 12, "torso.pitch": 8}
JAB_L = {"larm.swing": 96, "larm.raise": -4, "rarm.swing": 70, "rarm.raise": -20, "torso.twist": -12, "torso.pitch": 8}
DUCK = {"torso.pitch": 40, "head.nod": -34, "arms.swing": [90, 90], "arms.raise": [-16, -16]}
FLAIL = ({"larm.swing": 170, "rarm.swing": 60, "arms.raise": [30, 30], "torso.pitch": 14, "torso.roll": 8}, {"larm.swing": 60, "rarm.swing": 170, "arms.raise": [30, 30], "torso.pitch": -8, "torso.roll": -8})
LAUGH = ({"torso.pitch": -16, "head.nod": -14, "arms.swing": [30, 30]}, {"torso.pitch": 12, "head.nod": 6, "arms.swing": [44, 44]})
PULLING = {"arms.swing": [88, 88], "arms.raise": [-10, -10], "torso.pitch": -20}
CRY = "hands_on_face"
TIRED = ({"torso.pitch": 24, "arms.swing": [18, 18], "head.nod": 10}, {"torso.pitch": 14, "arms.swing": [10, 10], "head.nod": -4})
YELL = {"arms.swing": [132, 132], "arms.twist": [30, 30], "head.nod": -8, "torso.pitch": -4}


def B(text, set_=LOT, **kw):
    return B_(text, set_, **kw)


def pose(b, who, t, p, face=None):
    return b.do(who, "pose", t, pose=p, keep=True, **({"face": face} if face else {}))


def cycle(b, who, poses, t0=0.0, t1=None, step=0.36, face=None):
    t, i, t1 = t0, 0, b.end - 0.05 if t1 is None else t1
    while t < t1:
        pose(b, who, t, poses[i % len(poses)], face)
        t, i = t + step, i + 1
    return b


def down(b, who, x, y, yaw=0, face="worried", t=-0.9):
    """Sits on the floor (= is down) from the first picture on, or from t."""
    if who not in b.d["place"]:
        put(b, who, x, y, yaw, face)
    b.d["do"].append(dict(who=who, do="sit", at=t, on="floor", face=face))
    return b


def count(b, items, z=8.2, x=0.0, y=-1.0, size=1.5, color=GOLD, end=None):
    """The count, one big number at a time: [("8", t), ...]."""
    for i, (n, t) in enumerate(items):
        e = items[i + 1][1] - 0.02 if i + 1 < len(items) else end
        b.sign(n, (x, y, z), t, e, size, RED if n in ("9", "10") else color).sfx("wood_knock", t, 0.9)
    return b


def freeze(b, t, x, y, kind="ice_block", s=1.0, h=9.0, T=0.3, name="ice", loud=1.0, yaw=0, end=None):
    """A block of ice slams down out of the sky on somebody at t."""
    P = [[round(max(0.0, t - T + T * i / 6), 3), x, y, yaw, round(h * (1 - (i / 6) ** 2), 3), 0, s] for i in range(7)]
    P = [p for i, p in enumerate(P) if i == len(P) - 1 or P[i + 1][0] > p[0]]
    if t - T < 0:                                                             # the scene opens while it falls
        P[0][4] = round(h * (1 - (max(0.0, T - t) / T) ** 2), 3)
    P += [[round(t + 0.05, 3), x, y, yaw, 0, 0, s * 1.09], [round(t + 0.12, 3), x, y, yaw, 0.1, 0, s * 0.97], [round(t + 0.2, 3), x, y, yaw, 0, 0, s], [round(b.end + 0.2, 3), x, y, yaw, 0, 0, s]]
    P = [p for i, p in enumerate(P) if not i or p[0] > P[i - 1][0]]
    b.prop(kind, (x, y, P[0][4]), name=name, scale=s, yaw=yaw, path=P, show=round(max(0.0, t - T), 3), **({"hide": round(end, 3)} if end else {}))
    return b.fx("dust", t, x, y - 0.5, 0.3, 0.7 * s).fx("sparkle", t, x, y + 2, 4 * s).fx("impact", t, x, y + 1, 0.4).sfx("metal_heavy", t, loud).sfx("plate", t + 0.02, 0.8 * loud).sfx("thud", t, loud)


def frozen(b, x, y, kind="ice_block", s=1.0, name="ice", yaw=0, **kw):
    """The ice is already there."""
    return b.prop(kind, (x, y, 0), name=name, scale=s, yaw=yaw, **kw)


def crack(b, t, x, y, s=1.0, kind="ice_block", name="ice", yaw=0, shake=0.35):
    """The ice shakes, then flies apart at t."""
    P, i, q = [], 0, max(0.0, t - shake)
    while q < t:
        P.append([round(q, 3), x + (0.12 if i % 2 else -0.12) * s, y, yaw, 0, 0, s])
        q, i = q + 0.05, i + 1
    if not P or P[0][0] > 0:
        P = [[0.0, x, y, yaw, 0, 0, s]] + P
    b.prop(kind, (x, y, 0), name=name, scale=s, yaw=yaw, hide=round(t, 3), path=P)
    b.prop("ice_shards", (x, y, 0), name="shards", show=round(t, 3), hide=round(t + 0.6, 3), scale=s,
           path=[[round(t + a, 3), x, y, yaw + 30 * a, h, 0, k * s] for a, h, k in ((0, 0, 0.7), (0.1, 0.5, 1.15), (0.3, 0.6, 1.5), (0.6, -2.5, 1.7))])
    return b.fx("sparkle", t, x, y + 2, 3.5).fx("dust", t, x, y + 1, 0.4, 1.2).sfx("plate", t, 1.0).sfx("sparkle", t, 0.7)


def bell(b, x=7.6, y=-8.5, yaw=-14, hits=(), s=1.0, name="bell"):
    """The bell on its frame; it swings when it is hit."""
    P = [[0.0, x, y, yaw, 0, 0, s]]
    for t in hits:
        for i in range(10):
            P.append([round(t + 0.07 * i, 3), x, y, yaw + (7 if i % 2 else -7) * (1 - i / 10), 0, 0, round(s * (1.06 if i % 2 else 1.0), 3)])
        b.sfx("bell_ring", t, 1.0).fx("impact", t, x, y + 1.5, 4.6)
    P = [p for i, p in enumerate(P) if not i or p[0] > P[i - 1][0]]
    return b.prop("big_bell", (x, y, 0), name=name, scale=s, yaw=yaw, path=P)


def waves(b, x, y, s=1.15, yaw=0, step=0.26, t0=0.0, lib=("flat_jax", "flat_jax_wave")):
    """The flat, real Jax waves for help."""
    t, i = t0, 0
    while t < b.end:
        b.prop(lib[i % 2], (x, y, 0), name="jax flat %d" % i, scale=s, yaw=yaw, show=round(t, 3), hide=round(min(t + step, b.end + 0.2), 3))
        t, i = t + step, i + 1
    return b


def flatten(b, who, flat, t, x, y, s=1.0, yaw=0):
    """Somebody is knocked flat: the person goes, the flat one lands."""
    b.do(who, "hide", t)
    b.prop(flat, (x, y + 2.4, 0), name=flat, yaw=yaw, scale=s, show=round(t, 3), path=[[round(t, 3), x, y + 1.2, yaw, 0.2, -88, s], [round(t + 0.16, 3), x, y + 2.4, yaw, 0.05, 0, s], [round(b.end + 0.2, 3), x, y + 2.4, yaw, 0.0, 0, s]])
    return b.fx("dust", t + 0.16, x, y + 0.5, 0.2, 1.2).sfx("punch", t, 1.0).sfx("ui_drop", t + 0.14, 0.9)


def finish(**kw):
    _finish(**kw)
