"""Staging helpers for the "And this really happened" stories (examples/true1/make_plan.py ...). Screen left = +x, the camera is at +y.
Set race_road and the hungry bed: render/true_kit.py; people: tools/true_cast.py. Everything of hoops_stage2 is here too."""
import math

import hoops_stage2 as H2
from hoops_stage2 import *  # noqa: F401,F403
from hoops_stage2 import B as B_, H, fly, open_clip, put, touch  # noqa: F401
from hoops_stage2 import finish as _finish

ROAD, POOL = "race_road", "swim_pool"
DAY, NIGHT, SUNRISE = "day", "poolnight", "dusk"
RED, GOLD, WHITE, BLUE = "#ff2d3d", "#facc15", "#ffffff", "#38bdf8"
H.CAST.update(champ="champ", farmer="farmer", r1="danny", r2="gwen", r3="tansy", swimmer="jax_swim")
H.SIZE.update(champ=0.95, farmer=1.0, r1=0.95, r2=0.95, r3=0.95, swimmer=0.9)
SIZE = H.SIZE
SHUFFLE = {"arms.swing": [34, 34], "arms.raise": [4, 4], "torso.pitch": 5}
WIN = {"arms.swing": [172, 172], "arms.raise": [-22, -22], "torso.pitch": -5}
STRETCH = {"arms.swing": [176, 176], "arms.raise": [-10, -10], "torso.pitch": -10, "head.nod": -10}
FLUNG = {"arms.swing": [150, 150], "arms.raise": [-34, -34], "legs.swing": [26, -20], "legs.raise": [22, 22]}
THINK = {"rarm.swing": 150, "rarm.raise": -20, "head.tilt": 10}
LOOKOUT = {"rarm.swing": 146, "rarm.raise": -34, "torso.pitch": 6}
CATCH = {"arms.swing": [96, 96], "arms.raise": [4, 4]}
TIRED = {"torso.pitch": 30, "arms.swing": [30, 30], "head.nod": -8}


def B(text, set_=ROAD, look=DAY, **kw):
    b = B_(text, set_, **(dict(look=look) if look else {}), **kw)
    if set_ == ROAD and look == NIGHT:
        b.prop("big_moon", (-26, -150, 52), name="moon", scale=0.95)
    return b


def pose(b, who, t, p, face=None):
    return b.do(who, "pose", t, pose=p, keep=True, **({"face": face} if face else {}))


def _lerp(keys, t, j):
    for a, c in zip(keys, keys[1:]):
        if a[0] <= t <= c[0]:
            u = (t - a[0]) / max(1e-6, c[0] - a[0])
            return a[j] + (c[j] - a[j]) * u
    return keys[0][j] if t < keys[0][0] else keys[-1][j]


def bed(b, at, lid=6.0, eyes="bed_eyes", id="bed", tremble=(), breathe=False, chew=(), s=1.0, yaw=0):
    """The hungry bed. at = (x, y) or keys [(t, x, y, z), ...]; lid = degrees or keys [(t, degrees), ...] (0 shut, 65 wide open);
    eyes = a prop or [(t, prop), ...]; tremble / chew = [(t0, t1), ...]; breathe = it sleeps."""
    at = [(0.0, at[0], at[1], 0.0)] if not isinstance(at[0], (tuple, list)) else [tuple(k) + ((0.0,) if len(k) == 3 else ()) for k in at]
    lid = [(0.0, lid)] if isinstance(lid, (int, float)) else lid
    eyes = [(0.0, eyes)] if isinstance(eyes, str) else eyes
    lo, li, ey = [], [], []
    n = int((b.end + 0.1) * 24) + 1
    ph = 0.7 * at[0][1]
    for i in range(n + 1):
        t = i / 24
        x, y, z, d = _lerp(at, t, 1), _lerp(at, t, 2), _lerp(at, t, 3), _lerp(lid, t, 1)
        w = yaw
        k = s
        if breathe:
            d += 3.0 * math.sin(2.2 * t + ph)
            k = s * (1 + 0.02 * math.sin(2.2 * t + ph))
        for (a, c) in tremble:
            if a <= t <= c:
                q = 1 if i % 2 else -1
                x, w, d = x + 0.13 * q, w + 2.2 * q, d + 5 * (i % 3)
        for (a, c) in chew:
            if a <= t <= c:
                d += 5.5 * (1 + math.sin(2 * math.pi * 3.4 * (t - a) - math.pi / 2))
                z += 0.12 * abs(math.sin(2 * math.pi * 3.4 * (t - a)))
        r, a = math.radians(w), math.radians(d)

        def out(ly, lz):
            return [round(x - ly * k * math.sin(r), 3), round(y + ly * k * math.cos(r), 3), w, round(z + lz * k, 3)]
        T = round(t, 3)
        lo.append([T] + out(0, 0) + [0, k])
        li.append([T] + out(-3.9, 2.55) + [round(d, 2), k])
        ey.append([T] + out(-3.9 + 7 * math.cos(a) - 1.1 * math.sin(a), 2.55 + 7 * math.sin(a) + 1.1 * math.cos(a)) + [0, k])
    b.prop("bed_low", (lo[0][1], lo[0][2], lo[0][4]), name=id, path=lo)
    b.prop("bed_lid", (li[0][1], li[0][2], li[0][4]), name=id + "_lid", path=li)
    for j, (t, lib) in enumerate(eyes):
        kw = {"show": round(t, 3)} if t > 0 else {}
        if j + 1 < len(eyes):
            kw["hide"] = round(eyes[j + 1][0], 3)
        b.prop(lib, (ey[0][1], ey[0][2], ey[0][4]), name="%s_eyes%d" % (id, j), path=ey, **kw)
    return b


def legs(b, lib, x, y, t0=0.0, t1=None, kick=True, z=3.05, s=0.92, step=0.12):
    """Two legs stick out of a bed at (x, y); kick = they fight."""
    t1 = b.end + 0.1 if t1 is None else t1
    for q in (-1, 1):
        P, t, i = [], t0, 0 if q > 0 else 1
        while t < t1 + step:
            d = (26 if i % 2 else -8) if kick else 6 + 3 * math.sin(2.2 * t + q)
            P.append([round(t, 3), x + 0.85 * q, y + 3.1, q * (6 + (6 if i % 2 and kick else 0)), z, d, s])
            t, i = t + (step if kick else 0.25), i + 1
        kw = {} if t0 <= 0 else {"show": round(t0, 3)}
        if t1 < b.end:
            kw["hide"] = round(t1, 3)
        b.prop(lib, (x + 0.85 * q, y + 3.1, z), name="%s_%s%d%d" % (lib, "l" if q > 0 else "r", int(x * 10), int(-y * 10)), path=P, **kw)
    return b


def in_bed(b, who, x, y, face, up=2.3, fwd=0.6):
    b.d["place"][who] = [x, y + fwd, 0, -up]
    return b.do(who, "face", 0, face=face)


def chomp(b, t, x, y, loud=1.0):
    return b.fx("impact", t, x, y + 5.2, 3.2).fx("dust", t, x + 3.6, y + 2.0, 0.3, 0.45).fx("dust", t, x - 3.6, y + 2.0, 0.3, 0.45).sfx("gulp", t, loud).sfx("thud", t, 0.9 * loud).sfx("punch", t, 0.6 * loud)


def spit(b, who, t, a, to, face="scream", land="dizzy", h=7.0, T=0.5, sit=True):
    """The bed fires somebody out: from a (x, y) in the mouth to `to` on the road."""
    b.d["place"][who] = [a[0], a[1], 0, -2.5]
    b.do(who, "hide", 0).do(who, "show", max(0.0, t - 0.02)) if t > 0.05 else None
    pose(b, who, max(0.0, t - 0.02), FLUNG, face)
    b.do(who, "glide", t, to=list(to), dur=T).do(who, "sink", t, to=-h, dur=round(T * 0.45, 3)).do(who, "sink", t + T * 0.5, to=0.0, dur=round(T * 0.5, 3))
    if sit:
        b.d["do"].append(dict(who=who, do="sit", at=round(t + T, 3), on="floor", face=land))
    return b.sfx("boing", t, 1.0).sfx("whoosh", t, 1.0).sfx("bodyfall", t + T, 0.9).fx("dust", t + T, to[0] + 1.5, to[1] - 2.0, 0.2, 0.45).fx("dust", t + T, to[0] - 1.5, to[1] - 2.0, 0.2, 0.45)


def go(b, who, a, to, t0=0.0, t1=None, step=0.15, lift=46, face="grin", dust=True, loud=0.4, yaw=0):
    """Runs toward us from a to `to` (steady, arms pumping)."""
    t1 = b.end + 0.05 if t1 is None else t1
    b.d["place"][who] = [a[0], a[1], yaw]
    b.do(who, "face", 0, face=face).do(who, "glide", t0, to=list(to), dur=round(t1 - t0, 3))
    k, t = 0, t0
    while t < t1 - 0.03:
        s = 1 if k % 2 else -1
        b.do(who, "pose", t, pose={"lleg.swing": lift * s, "rleg.swing": -lift * s, "larm.swing": -1.2 * lift * s, "rarm.swing": 1.2 * lift * s, "torso.pitch": 9}, keep=True)
        if 0 <= t < b.end - 0.05 and loud:
            b.sfx("step_concrete", t + step * 0.5, loud)
        if dust and k % 2 == 0:
            u = (t - t0) / (t1 - t0)
            b.fx("dust", t, a[0] + (to[0] - a[0]) * u, a[1] + (to[1] - a[1]) * u - 1.6, 0.2, 0.35)
        k, t = k + 1, t + step
    return b


def shuffle(b, who, a, to, t0=0.0, t1=None, step=0.21, face="happy", loud=0.55, dust=True, yaw=0):
    """The famous little steps: the feet hardly leave the road."""
    t1 = b.end + 0.05 if t1 is None else t1
    b.d["place"][who] = [a[0], a[1], yaw]
    pose(b, who, 0, SHUFFLE, face)
    b.do(who, "glide", t0, to=list(to), dur=round(t1 - t0, 3))
    k, t = 0, t0
    while t < t1 - 0.03:
        s = 1 if k % 2 else -1
        b.do(who, "pose", t, pose={"lleg.swing": 15 * s, "rleg.swing": -15 * s, "torso.roll": 3.5 * s, "head.tilt": -3 * s}, keep=True)
        if 0 <= t < b.end - 0.05:
            b.sfx("step_grass", t + step * 0.4, loud)
            if dust:
                u = (t - t0) / (t1 - t0)
                b.fx("dust", t, a[0] + (to[0] - a[0]) * u + 0.5 * s, a[1] + (to[1] - a[1]) * u - 0.9, 0.12, 0.2)
        k, t = k + 1, t + step
    return b


def snore(b, x, y, z=7.2, t0=0.0, s=0.8, step=1.0, id="z"):
    """Zs climb out of a bed."""
    t, i = t0, 0
    while t < b.end:
        e = min(b.end + 0.1, t + step)
        b.prop("zzz", (x, y, z), name="%s%d" % (id, i), show=round(t, 3), hide=round(e, 3),
               path=[[round(t, 3), x, y, 0, z - 0.4, 0, 0.2 * s], [round(t + 0.3 * step, 3), x - 0.2, y, 0, z + 0.2, 0, s], [round(e, 3), x - 0.8, y, 0, z + 1.6, 0, 1.12 * s]])
        t, i = t + step, i + 1
    return b


def ringing(b, x, y, z, t0=0.0, t1=None, s=1.0, hop=0.35, lib="alarm_clock", name="alarm clock", yaw=0, keys=None):
    """The alarm clock; between t0 and t1 it rings and jumps. keys [(t, x, y, z), ...] = it also travels."""
    t1 = b.end if t1 is None else t1
    P = []
    for i in range(int((b.end + 0.1) * 24) + 2):
        t, on = i / 24, t0 <= i / 24 <= t1
        px, py, pz = (_lerp(keys, t, j) for j in (1, 2, 3)) if keys else (x, y, z)
        P.append([round(t, 3), px + (0.1 * (1 if i % 2 else -1) if on else 0), py, yaw + (7 * (1 if i % 2 else -1) if on else 0), round(pz + (hop * abs(math.sin(t * 13)) if on else 0), 3), 0, s * (1.06 if on and i % 4 < 2 else 1.0)])
    b.prop(lib, (P[0][1], P[0][2], P[0][4]), name=name, path=P, scale=s)
    t = t0
    while t < t1 - 0.2:
        b.sfx("alarm_clock", t, 0.75)
        t += 0.9
    return b


def fans(b, y=-9.0, x=9.2, s=1.0):
    """People along both sides of the road, looking at the runners."""
    b.prop("fans", (x, y, 0), name="crowd1", yaw=62, scale=s).prop("fans2", (-x, y, 0), name="crowd2", yaw=-62, scale=s)
    return b


def confetti(b, t0, z=8.0, y=2.0, step=0.3):
    t = t0
    while t < b.end - 0.1:
        b.fx("confetti", t, 2.6, y, z).fx("confetti", t + 0.12, -2.6, y, z + 0.8)
        t += step
    return b


def finish(**kw):
    _finish(**kw)
